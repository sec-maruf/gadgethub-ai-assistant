# backend/tickets.py
"""
Tickets Module - Support Ticket Management

Handles creation and retrieval of customer support tickets using Redis.
Fully persistent across sessions and page reloads.
"""

from backend.memory import get_redis_client
from uuid import uuid4
from typing import Dict


def create_ticket(session_id: str, issue: str) -> str:
    """
    Create a new support ticket and store it in Redis.
    
    Args:
        session_id (str): Customer identifier
        issue (str): Customer's complaint/description
        
    Returns:
        str: Generated ticket ID (e.g., TICK-ABC123)
    """
    try:
        r = get_redis_client()
        ticket_id = f"TICK-{uuid4().hex[:6].upper()}"
        
        ticket_data = {
            "status": "Open",
            "summary": issue[:120] + "..." if len(issue) > 120 else issue,
            "created_at": "Just now",
            "issue": issue
        }
        
        # Store ticket details
        ticket_key = f"ticket:{session_id}:{ticket_id}"
        r.hset(ticket_key, mapping=ticket_data)
        
        # Add ticket to customer's list of tickets
        tickets_set_key = f"tickets:{session_id}"
        r.sadd(tickets_set_key, ticket_id)
        
        return ticket_id
        
    except Exception as e:
        print(f"[ERROR] Redis error in create_ticket: {e}")
        return "TICK-ERROR"


def get_tickets(session_id: str) -> Dict[str, dict]:
    """
    Retrieve all tickets for a customer from Redis.
    
    Args:
        session_id (str): Customer identifier
        
    Returns:
        Dict[str, dict]: Dictionary of ticket_id -> ticket details
    """
    try:
        r = get_redis_client()
        tickets_set_key = f"tickets:{session_id}"
        
        ticket_ids = r.smembers(tickets_set_key)
        if not ticket_ids:
            return {}
        
        tickets = {}
        for tid in ticket_ids:
            key = f"ticket:{session_id}:{tid}"
            data = r.hgetall(key)
            if data:
                tickets[tid] = data   # Already decoded strings due to decode_responses=True
        
        return tickets
        
    except Exception as e:
        print(f"[ERROR] Redis error in get_tickets: {e}")
        return {}