"""
Configuration file for Stack Overflow Auto Search Tool
"""

# API Configuration
API_BASE_URL = "https://api.stackexchange.com/2.3"
SEARCH_ENDPOINT = "/search/advanced"
DEFAULT_SITE = "stackoverflow"
DEFAULT_PAGE_SIZE = 20
API_TIMEOUT = 10  # seconds

# GUI Configuration
WINDOW_TITLE = "Stack Overflow Auto Search Tool"
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700
WINDOW_MIN_WIDTH = 800
WINDOW_MIN_HEIGHT = 600

# Colors
PRIMARY_COLOR = "#f48024"  # Stack Overflow orange
SECONDARY_COLOR = "#0077cc"  # Stack Overflow blue
BACKGROUND_COLOR = "#ffffff"
SEARCH_BG_COLOR = "#f6f6f6"
RESULT_BG_COLOR = "#fafafa"
BORDER_COLOR = "#d6d9dc"
TEXT_COLOR = "#242729"
LINK_COLOR = "#0077cc"
TAG_BG_COLOR = "#e1ecf4"
TAG_TEXT_COLOR = "#39739d"

# Fonts
FONT_FAMILY = "Segoe UI"
TITLE_FONT_SIZE = 14
NORMAL_FONT_SIZE = 10
SMALL_FONT_SIZE = 9
TAG_FONT_SIZE = 9

# Spacing
PADDING = 10
RESULT_PADDING = 15
TAG_PADDING = 5

# Sort Options
SORT_OPTIONS = {
    "Relevance": "relevance",
    "Votes": "votes",
    "Activity": "activity",
    "Creation Date": "creation"
}
