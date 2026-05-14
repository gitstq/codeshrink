"""
Command-line interface for CodeShrink.

Provides a rich CLI experience with colorful output and detailed statistics.
"""

import sys
from pathlib import Path
from typing import Optional, List

import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.syntax import Syntax
from rich import print as rprint

from . import __version__
from .compressor import CodeCompressor, CompressionLevel
from .tokenizer import TokenCounter
from .languages import LanguageHandler


console = Console()


def print_banner():
    """Print the CodeShrink banner."""
    banner = """
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║   🗜️  CodeShrink - Intelligent Code Compression Tool     ║
    ║                                                           ║
    ║   Reduce token usage before sending code to LLMs         ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    console.print(banner, style="bold cyan")


def print_result_table(result, show_code: bool = False):
    """Print compression result in a formatted table."""
    table = Table(title="📊 Compression Results", show_header=True, header_style="bold magenta")
    
    table.add_column("Metric", style="cyan", width=25)
    table.add_column("Value", style="green", width=20)
    
    table.add_row("Original Tokens", f"{result.original_tokens:,}")
    table.add_row("Compressed Tokens", f"{result.compressed_tokens:,}")
    table.add_row("Tokens Saved", f"[bold green]{result.token_reduction:,}[/bold green]")
    table.add_row("Reduction %", f"[bold yellow]{result.reduction_percentage:.1f}%[/bold yellow]")
    table.add_row("Compression Ratio", f"{result.compression_ratio:.2f}x")
    table.add_row("Language", result.language)
    table.add_row("Compression Level", result.level.value)
    
    console.print(table)
    
    # Print removed elements
    if any(result.removed_elements.values()):
        elements_table = Table(title="🗑️ Removed Elements", show_header=True, header_style="bold red")
        elements_table.add_column("Element", style="cyan")
        elements_table.add_column("Count", style="yellow")
        
        for element, count in result.removed_elements.items():
            if count > 0:
                elements_table.add_row(element.replace("_", " ").title(), str(count))
        
        console.print(elements_table)
    
    # Show compressed code preview
    if show_code:
        console.print(Panel(
            Syntax(result.compressed_code, result.language, theme="monokai", line_numbers=True),
            title="📄 Compressed Code",
            border_style="blue"
        ))


@click.group(invoke_without_command=True)
@click.option('--version', '-v', is_flag=True, help='Show version information')
@click.pass_context
def main(ctx, version):
    """🗜️ CodeShrink - Intelligent Code Compression CLI Tool
    
    Reduce token usage before sending code to LLMs.
    """
    if version:
        console.print(f"[bold cyan]CodeShrink[/bold cyan] version {__version__}")
        return
    
    if ctx.invoked_subcommand is None:
        print_banner()
        console.print("\n💡 Use [bold]codeshrink --help[/bold] to see available commands.\n")


@main.command()
@click.argument('file', type=click.Path(exists=True))
@click.option('--level', '-l', type=click.Choice(['light', 'standard', 'aggressive', 'maximum']), 
              default='standard', help='Compression level')
@click.option('--output', '-o', type=click.Path(), help='Output file path')
@click.option('--show-code', '-s', is_flag=True, help='Show compressed code')
@click.option('--language', type=str, help='Override language detection')
def compress(file, level, output, show_code, language):
    """Compress a single code file.
    
    FILE: Path to the file to compress
    """
    filepath = Path(file)
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        task = progress.add_task(f"Compressing {filepath.name}...", total=None)
        
        compressor = CodeCompressor(level=CompressionLevel(level))
        result = compressor.compress_file(filepath, output)
        
        progress.remove_task(task)
    
    print_result_table(result, show_code)
    
    if output:
        console.print(f"\n✅ Compressed file saved to: [bold green]{output}[/bold green]")


@main.command()
@click.argument('directory', type=click.Path(exists=True, file_okay=False))
@click.option('--level', '-l', type=click.Choice(['light', 'standard', 'aggressive', 'maximum']),
              default='standard', help='Compression level')
@click.option('--output', '-o', type=click.Path(), help='Output directory')
@click.option('--extensions', '-e', multiple=True, help='File extensions to process')
@click.option('--recursive/--no-recursive', default=True, help='Process subdirectories')
def batch(directory, level, output, extensions, recursive):
    """Compress multiple files in a directory.
    
    DIRECTORY: Path to the directory to process
    """
    dirpath = Path(directory)
    ext_list = list(extensions) if extensions else None
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        task = progress.add_task(f"Processing {dirpath.name}...", total=None)
        
        compressor = CodeCompressor(level=CompressionLevel(level))
        results = compressor.compress_directory(
            dirpath, output, ext_list, recursive
        )
        
        progress.remove_task(task)
    
    if not results:
        console.print("[yellow]No files found to compress.[/yellow]")
        return
    
    # Summary table
    table = Table(title=f"📊 Batch Compression Results ({len(results)} files)", show_header=True)
    table.add_column("File", style="cyan")
    table.add_column("Original", style="yellow")
    table.add_column("Compressed", style="green")
    table.add_column("Saved", style="bold green")
    table.add_column("Reduction %", style="magenta")
    
    total_original = 0
    total_compressed = 0
    
    for result in results:
        total_original += result.original_tokens
        total_compressed += result.compressed_tokens
        
        table.add_row(
            Path(result.original_code[:50] + "..." if len(result.original_code) > 50 else result.original_code).name if hasattr(result, 'original_code') else "N/A",
            f"{result.original_tokens:,}",
            f"{result.compressed_tokens:,}",
            f"{result.token_reduction:,}",
            f"{result.reduction_percentage:.1f}%"
        )
    
    console.print(table)
    
    # Total summary
    total_saved = total_original - total_compressed
    total_percentage = (total_saved / total_original * 100) if total_original > 0 else 0
    
    console.print(Panel(
        f"[bold]Total Files:[/bold] {len(results)}\n"
        f"[bold]Total Original Tokens:[/bold] {total_original:,}\n"
        f"[bold]Total Compressed Tokens:[/bold] {total_compressed:,}\n"
        f"[bold]Total Tokens Saved:[/bold] [green]{total_saved:,}[/green]\n"
        f"[bold]Overall Reduction:[/bold] [yellow]{total_percentage:.1f}%[/yellow]",
        title="📈 Summary",
        border_style="green"
    ))


@main.command()
@click.argument('file', type=click.Path(exists=True))
@click.option('--encoding', '-e', default='cl100k_base', help='Tokenizer encoding')
def count(file, encoding):
    """Count tokens in a file.
    
    FILE: Path to the file to analyze
    """
    filepath = Path(file)
    counter = TokenCounter(encoding_name=encoding)
    
    text = filepath.read_text(encoding='utf-8')
    stats = counter.get_stats(text)
    
    table = Table(title=f"📊 Token Statistics: {filepath.name}")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="green")
    
    for key, value in stats.items():
        if isinstance(value, float):
            table.add_row(key.replace("_", " ").title(), f"{value:.2f}")
        else:
            table.add_row(key.replace("_", " ").title(), f"{value:,}")
    
    console.print(table)


@main.command()
def languages():
    """List supported programming languages."""
    langs = LanguageHandler.list_supported_languages()
    
    table = Table(title="🌐 Supported Languages")
    table.add_column("Language", style="cyan")
    table.add_column("Extensions", style="green")
    
    for lang in langs:
        extensions = LanguageHandler.get_extensions(lang)
        table.add_row(lang, ", ".join(extensions))
    
    console.print(table)


@main.command()
def encodings():
    """List available tokenizer encodings."""
    encs = TokenCounter.list_encodings()
    
    table = Table(title="🔢 Available Tokenizer Encodings")
    table.add_column("Encoding", style="cyan")
    table.add_column("Used By", style="green")
    
    for name, description in encs.items():
        table.add_row(name, description)
    
    console.print(table)


@main.command()
@click.argument('text', required=False)
@click.option('--level', '-l', type=click.Choice(['light', 'standard', 'aggressive', 'maximum']),
              default='standard', help='Compression level')
@click.option('--language', type=str, help='Language for processing')
def demo(text, level, language):
    """Run an interactive demo with sample code.
    
    TEXT: Optional text to compress (reads from stdin if not provided)
    """
    if text:
        code = text
    else:
        # Sample Python code for demo
        code = '''
"""
This is a sample Python module with docstrings and comments.
It demonstrates CodeShrink's compression capabilities.
"""

import os
import sys
from typing import List, Optional, Dict

# This is a configuration constant
MAX_ITEMS = 100

def calculate_sum(numbers: List[int]) -> int:
    """
    Calculate the sum of a list of numbers.
    
    Args:
        numbers: List of integers to sum
        
    Returns:
        The sum of all numbers
    """
    # Initialize the total
    total = 0
    
    # Iterate through each number
    for num in numbers:
        # Add to total
        total += num
    
    # Return the result
    return total


class DataProcessor:
    """A class for processing data."""
    
    def __init__(self, name: str):
        """Initialize the processor."""
        self.name = name
        self.data: Dict[str, any] = {}
    
    def process(self, items: List[str]) -> Optional[Dict]:
        """Process a list of items."""
        # Validate input
        if not items:
            return None
        
        # Process each item
        result = {}
        for i, item in enumerate(items):
            # Store processed item
            result[f"item_{i}"] = item.upper()
        
        return result


# Main execution
if __name__ == "__main__":
    processor = DataProcessor("demo")
    result = processor.process(["hello", "world"])
    print(result)
'''
    
    console.print(Panel(
        Syntax(code, "python", theme="monokai", line_numbers=True),
        title="📄 Original Code",
        border_style="blue"
    ))
    
    compressor = CodeCompressor(level=CompressionLevel(level))
    result = compressor.compress(code, language=language or "python")
    
    print_result_table(result, show_code=True)


if __name__ == '__main__':
    main()
