# backend/orders.py
"""
Orders Module - Persistent Order Management

This module handles customer order data using Redis for persistence.
Data survives page refreshes, browser restarts, and deployment.
"""

from backend.memory import get_redis_client
import json
from typing import Dict


def get_orders(session_id: str) -> Dict[str, dict]:
    """
    Retrieve customer's orders from Redis.
    
    If no orders exist for the customer, default demo orders are created.
    All data is stored as JSON strings to maintain structure.
    
    Args:
        session_id (str): Unique customer/session identifier
        
    Returns:
        Dict[str, dict]: Dictionary of order_id -> order details
    """
    try:
        r = get_redis_client()
        key = f"orders:{session_id}"
        
        orders_data = r.hgetall(key)
        
        if not orders_data:
            # Initialize default demo orders (only once per customer)
            default_orders = {
                "ORD-456": {"status": "Shipped", "eta": "2 days", "details": "FedEx"},
                "ORD-789": {"status": "Processing", "eta": "5 days", "details": "Preparing"}
            }
            
            # Store each order as JSON string
            for order_id, details in default_orders.items():
                r.hset(key, order_id, json.dumps(details))
            
            return default_orders
        
        # Convert JSON strings back to Python dictionaries
        return {k: json.loads(v) for k, v in orders_data.items()}
        
    except Exception as e:
        # Graceful degradation - never crash the UI
        print(f"[ERROR] Redis error in get_orders: {e}")
        return {
            "ORD-456": {"status": "Shipped", "eta": "2 days", "details": "FedEx"},
            "ORD-789": {"status": "Processing", "eta": "5 days", "details": "Preparing"}
        }