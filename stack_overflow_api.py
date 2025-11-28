"""
Stack Overflow API integration module
Handles all API requests to Stack Exchange API
"""

import requests
import json
from config import (
    API_BASE_URL, SEARCH_ENDPOINT, DEFAULT_SITE, 
    DEFAULT_PAGE_SIZE, API_TIMEOUT
)


class StackOverflowAPI:
    """
    Wrapper class for Stack Exchange API interactions
    """
    
    def __init__(self):
        self.base_url = API_BASE_URL
        self.site = DEFAULT_SITE
        
    def search_questions(self, query="", tags="", sort="relevance", page=1):
        """
        Search for questions on Stack Overflow
        
        Args:
            query: Search query string
            tags: Semicolon-separated list of tags
            sort: Sort order (relevance, votes, activity, creation)
            page: Page number for pagination
            
        Returns:
            Dictionary containing search results and metadata
        """
        endpoint = f"{self.base_url}{SEARCH_ENDPOINT}"
        
        # Build query parameters
        params = {
            "site": self.site,
            "pagesize": DEFAULT_PAGE_SIZE,
            "page": page,
            "sort": sort,
            "order": "desc"
        }
        
        # Add optional parameters
        if query.strip():
            params["q"] = query.strip()
            
        if tags.strip():
            # Convert comma or space separated to semicolon
            tag_list = tags.replace(",", ";").replace(" ", ";")
            params["tagged"] = tag_list
            
        try:
            # Make API request
            response = requests.get(
                endpoint, 
                params=params, 
                timeout=API_TIMEOUT
            )
            response.raise_for_status()
            
            # Parse JSON response
            data = response.json()
            
            # Check for API errors
            if "error_id" in data:
                return {
                    "success": False,
                    "error": data.get("error_message", "Unknown API error"),
                    "items": []
                }
            
            # Return successful response
            return {
                "success": True,
                "items": data.get("items", []),
                "has_more": data.get("has_more", False),
                "quota_remaining": data.get("quota_remaining", 0),
                "total": len(data.get("items", []))
            }
            
        except requests.exceptions.Timeout:
            return {
                "success": False,
                "error": "Request timed out. Please check your internet connection.",
                "items": []
            }
            
        except requests.exceptions.ConnectionError:
            return {
                "success": False,
                "error": "Connection error. Please check your internet connection.",
                "items": []
            }
            
        except requests.exceptions.HTTPError as e:
            return {
                "success": False,
                "error": f"HTTP error: {e}",
                "items": []
            }
            
        except json.JSONDecodeError:
            return {
                "success": False,
                "error": "Invalid response from API",
                "items": []
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Unexpected error: {str(e)}",
                "items": []
            }
    
    def format_question(self, question_data):
        """
        Format question data for display
        
        Args:
            question_data: Raw question data from API
            
        Returns:
            Formatted question dictionary
        """
        return {
            "title": question_data.get("title", "No title"),
            "link": question_data.get("link", ""),
            "score": question_data.get("score", 0),
            "answer_count": question_data.get("answer_count", 0),
            "view_count": question_data.get("view_count", 0),
            "tags": question_data.get("tags", []),
            "is_answered": question_data.get("is_answered", False),
            "creation_date": question_data.get("creation_date", 0),
            "owner": question_data.get("owner", {}).get("display_name", "Unknown")
        }
