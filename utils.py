"""
Utility functions for Stack Overflow Auto Search Tool
"""

import webbrowser
from datetime import datetime


def format_timestamp(unix_timestamp):
    """
    Convert Unix timestamp to readable date format
    
    Args:
        unix_timestamp: Unix epoch timestamp
        
    Returns:
        Formatted date string
    """
    try:
        dt = datetime.fromtimestamp(unix_timestamp)
        return dt.strftime("%b %d, %Y")
    except (ValueError, OSError):
        return "Unknown date"


def format_number(num):
    """
    Format large numbers with K/M suffixes
    
    Args:
        num: Number to format
        
    Returns:
        Formatted string (e.g., "1.2K", "3.5M")
    """
    if num >= 1000000:
        return f"{num / 1000000:.1f}M"
    elif num >= 1000:
        return f"{num / 1000:.1f}K"
    else:
        return str(num)


def open_url(url):
    """
    Open URL in default web browser
    
    Args:
        url: URL to open
    """
    try:
        webbrowser.open(url)
    except Exception as e:
        print(f"Error opening URL: {e}")


def truncate_text(text, max_length=100):
    """
    Truncate text to specified length with ellipsis
    
    Args:
        text: Text to truncate
        max_length: Maximum length before truncation
        
    Returns:
        Truncated text with ellipsis if needed
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def validate_search_input(query, tags):
    """
    Validate search input parameters
    
    Args:
        query: Search query string
        tags: Tags string
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not query.strip() and not tags.strip():
        return False, "Please enter a search query or at least one tag"
    
    return True, ""
