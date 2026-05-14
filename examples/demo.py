"""
Example Python file for CodeShrink demo.
This file contains various Python constructs to demonstrate compression.
"""

import os
import sys
from typing import List, Dict, Optional, Any
from dataclasses import dataclass
from enum import Enum


# Configuration constants
MAX_ITEMS = 100
DEFAULT_TIMEOUT = 30.0
APP_NAME = "CodeShrink Demo"


class Status(Enum):
    """Status enumeration for items."""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Item:
    """Data class representing an item."""
    id: int
    name: str
    status: Status = Status.PENDING
    metadata: Optional[Dict[str, Any]] = None


class ItemManager:
    """
    Manager class for handling items.
    
    This class provides CRUD operations for items and maintains
    an in-memory store for demonstration purposes.
    """
    
    def __init__(self, name: str = "default"):
        """
        Initialize the item manager.
        
        Args:
            name: Name of the manager instance
        """
        self.name = name
        self._items: Dict[int, Item] = {}
        self._counter = 0
    
    def create(self, name: str, **metadata) -> Item:
        """
        Create a new item.
        
        Args:
            name: Name of the item
            **metadata: Additional metadata for the item
            
        Returns:
            The created item
        """
        self._counter += 1
        item = Item(
            id=self._counter,
            name=name,
            status=Status.PENDING,
            metadata=metadata if metadata else None
        )
        self._items[item.id] = item
        return item
    
    def get(self, item_id: int) -> Optional[Item]:
        """
        Get an item by ID.
        
        Args:
            item_id: ID of the item to retrieve
            
        Returns:
            The item if found, None otherwise
        """
        return self._items.get(item_id)
    
    def update(self, item_id: int, **kwargs) -> Optional[Item]:
        """
        Update an item.
        
        Args:
            item_id: ID of the item to update
            **kwargs: Fields to update
            
        Returns:
            The updated item if found, None otherwise
        """
        item = self._items.get(item_id)
        if item:
            for key, value in kwargs.items():
                if hasattr(item, key):
                    setattr(item, key, value)
        return item
    
    def delete(self, item_id: int) -> bool:
        """
        Delete an item.
        
        Args:
            item_id: ID of the item to delete
            
        Returns:
            True if deleted, False if not found
        """
        if item_id in self._items:
            del self._items[item_id]
            return True
        return False
    
    def list_all(self) -> List[Item]:
        """
        List all items.
        
        Returns:
            List of all items
        """
        return list(self._items.values())
    
    def process(self, item_id: int) -> Optional[Item]:
        """
        Process an item (simulate async processing).
        
        Args:
            item_id: ID of the item to process
            
        Returns:
            The processed item if found, None otherwise
        """
        item = self.update(item_id, status=Status.PROCESSING)
        if item:
            # Simulate processing
            item.status = Status.COMPLETED
        return item


def main():
    """Main entry point for the demo."""
    # Create manager
    manager = ItemManager("demo")
    
    # Create some items
    item1 = manager.create("First Item", priority="high")
    item2 = manager.create("Second Item", priority="low")
    item3 = manager.create("Third Item")
    
    # Process items
    manager.process(item1.id)
    manager.process(item2.id)
    
    # List all items
    print(f"Items in {manager.name}:")
    for item in manager.list_all():
        print(f"  - {item.id}: {item.name} ({item.status.value})")


if __name__ == "__main__":
    main()
