# backend/memory.py
"""
Memory Module - Redis Integration Layer

This module provides persistent storage and chat history management using Redis.
It serves as the single source of truth for all Redis connections in the application.
"""

from langchain_community.chat_message_histories import RedisChatMessageHistory
from backend.config import REDIS_URL


def get_chat_history(session_id: str):
    """
    Return a Redis-backed chat message history for the given session.
    
    This enables long-term memory across page refreshes and browser sessions.
    
    Args:
        session_id (str): Unique identifier for the customer/session
        
    Returns:
        RedisChatMessageHistory: LangChain-compatible chat history object
    """
    return RedisChatMessageHistory(
        session_id=session_id,
        url=REDIS_URL,                    # LangChain v0.3+ uses 'url' instead of 'redis_url'
        ttl=60 * 60 * 24 * 30             # 30 days persistence
    )


def get_redis_client():
    """
    Return a configured Redis client with string decoding enabled.
    
    Used by orders.py and tickets.py for direct Redis operations.
    decode_responses=True ensures we work with Python strings instead of bytes.
    """
    from redis import Redis
    return Redis.from_url(REDIS_URL, decode_responses=True)