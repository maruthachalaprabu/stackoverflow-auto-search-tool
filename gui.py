"""
GUI module for Stack Overflow Auto Search Tool
Implements the user interface using tkinter
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
from stack_overflow_api import StackOverflowAPI
from utils import format_timestamp, format_number, open_url, validate_search_input
from config import *


class StackOverflowGUI:
    """
    Main GUI class for Stack Overflow Auto Search Tool
    """
    
    def __init__(self, root):
        self.root = root
        self.api = StackOverflowAPI()
        self.current_results = []
        
        # Configure window
        self.root.title(WINDOW_TITLE)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.minsize(WINDOW_MIN_WIDTH, WINDOW_MIN_HEIGHT)
        self.root.configure(bg=BACKGROUND_COLOR)
        
        # Create GUI components
        self.create_header()
        self.create_search_section()
        self.create_results_section()
        self.create_status_bar()
        
    def create_header(self):
        """Create header section with title"""
        header_frame = tk.Frame(self.root, bg=PRIMARY_COLOR, height=60)
        header_frame.pack(fill=tk.X, side=tk.TOP)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="Stack Overflow Auto Search Tool",
            font=(FONT_FAMILY, 18, "bold"),
            bg=PRIMARY_COLOR,
            fg="white"
        )
        title_label.pack(pady=15)
        
    def create_search_section(self):
        """Create search input section"""
        search_frame = tk.Frame(self.root, bg=SEARCH_BG_COLOR, padx=PADDING, pady=PADDING)
        search_frame.pack(fill=tk.X, side=tk.TOP)
        
        # Search query input
        query_label = tk.Label(
            search_frame,
            text="Search Query:",
            font=(FONT_FAMILY, NORMAL_FONT_SIZE),
            bg=SEARCH_BG_COLOR,
            fg=TEXT_COLOR
        )
        query_label.grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.query_entry = tk.Entry(
            search_frame,
            font=(FONT_FAMILY, NORMAL_FONT_SIZE),
            width=50
        )
        self.query_entry.grid(row=0, column=1, padx=10, pady=5, sticky=tk.EW)
        self.query_entry.bind("<Return>", lambda e: self.perform_search())
        
        # Tags input
        tags_label = tk.Label(
            search_frame,
            text="Tags (optional):",
            font=(FONT_FAMILY, NORMAL_FONT_SIZE),
            bg=SEARCH_BG_COLOR,
            fg=TEXT_COLOR
        )
        tags_label.grid(row=1, column=0, sticky=tk.W, pady=5)
        
        self.tags_entry = tk.Entry(
            search_frame,
            font=(FONT_FAMILY, NORMAL_FONT_SIZE),
            width=50
        )
        self.tags_entry.grid(row=1, column=1, padx=10, pady=5, sticky=tk.EW)
        self.tags_entry.bind("<Return>", lambda e: self.perform_search())
        
        # Add placeholder text
        self.tags_entry.insert(0, "e.g., python;django;api")
        self.tags_entry.config(fg="gray")
        self.tags_entry.bind("<FocusIn>", self.on_tags_focus_in)
        self.tags_entry.bind("<FocusOut>", self.on_tags_focus_out)
        
        # Sort options
        sort_label = tk.Label(
            search_frame,
            text="Sort by:",
            font=(FONT_FAMILY, NORMAL_FONT_SIZE),
            bg=SEARCH_BG_COLOR,
            fg=TEXT_COLOR
        )
        sort_label.grid(row=2, column=0, sticky=tk.W, pady=5)
        
        self.sort_var = tk.StringVar(value="Relevance")
        sort_combo = ttk.Combobox(
            search_frame,
            textvariable=self.sort_var,
            values=list(SORT_OPTIONS.keys()),
            state="readonly",
            font=(FONT_FAMILY, NORMAL_FONT_SIZE),
            width=20
        )
        sort_combo.grid(row=2, column=1, padx=10, pady=5, sticky=tk.W)
        
        # Search button
        self.search_button = tk.Button(
            search_frame,
            text="Search",
            font=(FONT_FAMILY, NORMAL_FONT_SIZE, "bold"),
            bg=SECONDARY_COLOR,
            fg="white",
            padx=30,
            pady=8,
            cursor="hand2",
            command=self.perform_search
        )
        self.search_button.grid(row=2, column=1, padx=10, pady=5, sticky=tk.E)
        
        # Configure grid weights
        search_frame.columnconfigure(1, weight=1)
        
    def create_results_section(self):
        """Create results display section"""
        results_frame = tk.Frame(self.root, bg=BACKGROUND_COLOR)
        results_frame.pack(fill=tk.BOTH, expand=True, padx=PADDING, pady=PADDING)
        
        # Results header
        self.results_label = tk.Label(
            results_frame,
            text="Results will appear here",
            font=(FONT_FAMILY, NORMAL_FONT_SIZE),
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR,
            anchor=tk.W
        )
        self.results_label.pack(fill=tk.X, pady=(0, 5))
        
        # Create canvas with scrollbar
        canvas_frame = tk.Frame(results_frame, bg=BACKGROUND_COLOR)
        canvas_frame.pack(fill=tk.BOTH, expand=True)
        
        self.results_canvas = tk.Canvas(canvas_frame, bg=BACKGROUND_COLOR, highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=self.results_canvas.yview)
        
        self.scrollable_frame = tk.Frame(self.results_canvas, bg=BACKGROUND_COLOR)
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.results_canvas.configure(scrollregion=self.results_canvas.bbox("all"))
        )
        
        self.results_canvas.create_window((0, 0), window=self.scrollable_frame, anchor=tk.NW)
        self.results_canvas.configure(yscrollcommand=scrollbar.set)
        
        self.results_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind mousewheel
        self.results_canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        
    def create_status_bar(self):
        """Create status bar at bottom"""
        self.status_bar = tk.Label(
            self.root,
            text="Ready",
            font=(FONT_FAMILY, SMALL_FONT_SIZE),
            bg=BORDER_COLOR,
            fg=TEXT_COLOR,
            anchor=tk.W,
            padx=10,
            pady=5
        )
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        
    def on_tags_focus_in(self, event):
        """Clear placeholder text on focus"""
        if self.tags_entry.get() == "e.g., python;django;api":
            self.tags_entry.delete(0, tk.END)
            self.tags_entry.config(fg=TEXT_COLOR)
            
    def on_tags_focus_out(self, event):
        """Restore placeholder text if empty"""
        if not self.tags_entry.get():
            self.tags_entry.insert(0, "e.g., python;django;api")
            self.tags_entry.config(fg="gray")
            
    def _on_mousewheel(self, event):
        """Handle mousewheel scrolling"""
        self.results_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        
    def perform_search(self):
        """Perform search in background thread"""
        query = self.query_entry.get().strip()
        tags = self.tags_entry.get().strip()
        
        # Clear placeholder from tags
        if tags == "e.g., python;django;api":
            tags = ""
        
        # Validate input
        is_valid, error_msg = validate_search_input(query, tags)
        if not is_valid:
            messagebox.showwarning("Invalid Input", error_msg)
            return
        
        # Disable search button
        self.search_button.config(state=tk.DISABLED, text="Searching...")
        self.status_bar.config(text="Searching Stack Overflow...")
        
        # Get sort option
        sort_key = SORT_OPTIONS[self.sort_var.get()]
        
        # Run search in background thread
        thread = threading.Thread(
            target=self._search_thread,
            args=(query, tags, sort_key)
        )
        thread.daemon = True
        thread.start()
        
    def _search_thread(self, query, tags, sort):
        """Background thread for API call"""
        try:
            # Make API call
            result = self.api.search_questions(query=query, tags=tags, sort=sort)
            
            # Update UI in main thread
            self.root.after(0, self._update_results, result)
            
        except Exception as e:
            error_result = {
                "success": False,
                "error": f"Unexpected error: {str(e)}",
                "items": []
            }
            self.root.after(0, self._update_results, error_result)
            
    def _update_results(self, result):
        """Update results display (called in main thread)"""
        # Re-enable search button
        self.search_button.config(state=tk.NORMAL, text="Search")
        
        # Clear previous results
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        if not result["success"]:
            # Show error
            self.results_label.config(text="Error occurred")
            self.status_bar.config(text=f"Error: {result['error']}")
            
            error_label = tk.Label(
                self.scrollable_frame,
                text=f"❌ {result['error']}",
                font=(FONT_FAMILY, NORMAL_FONT_SIZE),
                bg=BACKGROUND_COLOR,
                fg="red",
                wraplength=WINDOW_WIDTH - 50
            )
            error_label.pack(pady=20)
            return
        
        items = result["items"]
        
        if not items:
            # No results found
            self.results_label.config(text="No results found")
            self.status_bar.config(text="No results found")
            
            no_results_label = tk.Label(
                self.scrollable_frame,
                text="No questions found matching your search criteria.\nTry different keywords or tags.",
                font=(FONT_FAMILY, NORMAL_FONT_SIZE),
                bg=BACKGROUND_COLOR,
                fg=TEXT_COLOR,
                justify=tk.CENTER
            )
            no_results_label.pack(pady=50)
            return
        
        # Display results
        self.current_results = items
        self.results_label.config(text=f"Found {len(items)} results")
        self.status_bar.config(
            text=f"Found {len(items)} results | Quota remaining: {result.get('quota_remaining', 'N/A')}"
        )
        
        # Create result cards
        for idx, question in enumerate(items):
            self.create_result_card(question, idx)
            
    def create_result_card(self, question, index):
        """Create a card for a single question result"""
        # Format question data
        formatted = self.api.format_question(question)
        
        # Card frame
        card = tk.Frame(
            self.scrollable_frame,
            bg=RESULT_BG_COLOR,
            relief=tk.SOLID,
            borderwidth=1,
            highlightbackground=BORDER_COLOR,
            highlightthickness=1
        )
        card.pack(fill=tk.X, pady=5, padx=5)
        
        # Content frame
        content = tk.Frame(card, bg=RESULT_BG_COLOR, padx=RESULT_PADDING, pady=RESULT_PADDING)
        content.pack(fill=tk.BOTH, expand=True)
        
        # Stats section (left side)
        stats_frame = tk.Frame(content, bg=RESULT_BG_COLOR, width=80)
        stats_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15))
        stats_frame.pack_propagate(False)
        
        # Score
        score_label = tk.Label(
            stats_frame,
            text=str(formatted["score"]),
            font=(FONT_FAMILY, TITLE_FONT_SIZE, "bold"),
            bg=RESULT_BG_COLOR,
            fg=TEXT_COLOR
        )
        score_label.pack()
        tk.Label(
            stats_frame,
            text="votes",
            font=(FONT_FAMILY, SMALL_FONT_SIZE),
            bg=RESULT_BG_COLOR,
            fg="gray"
        ).pack()
        
        # Answers
        answer_color = "green" if formatted["is_answered"] else "gray"
        answer_label = tk.Label(
            stats_frame,
            text=str(formatted["answer_count"]),
            font=(FONT_FAMILY, TITLE_FONT_SIZE, "bold"),
            bg=RESULT_BG_COLOR,
            fg=answer_color
        )
        answer_label.pack(pady=(10, 0))
        tk.Label(
            stats_frame,
            text="answers",
            font=(FONT_FAMILY, SMALL_FONT_SIZE),
            bg=RESULT_BG_COLOR,
            fg="gray"
        ).pack()
        
        # Views
        views_label = tk.Label(
            stats_frame,
            text=format_number(formatted["view_count"]),
            font=(FONT_FAMILY, TITLE_FONT_SIZE),
            bg=RESULT_BG_COLOR,
            fg=TEXT_COLOR
        )
        views_label.pack(pady=(10, 0))
        tk.Label(
            stats_frame,
            text="views",
            font=(FONT_FAMILY, SMALL_FONT_SIZE),
            bg=RESULT_BG_COLOR,
            fg="gray"
        ).pack()
        
        # Details section (right side)
        details_frame = tk.Frame(content, bg=RESULT_BG_COLOR)
        details_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Title (clickable)
        title_label = tk.Label(
            details_frame,
            text=formatted["title"],
            font=(FONT_FAMILY, TITLE_FONT_SIZE, "bold"),
            bg=RESULT_BG_COLOR,
            fg=LINK_COLOR,
            cursor="hand2",
            anchor=tk.W,
            justify=tk.LEFT,
            wraplength=WINDOW_WIDTH - 200
        )
        title_label.pack(fill=tk.X, pady=(0, 8))
        title_label.bind("<Button-1>", lambda e, url=formatted["link"]: open_url(url))
        
        # Tags
        tags_frame = tk.Frame(details_frame, bg=RESULT_BG_COLOR)
        tags_frame.pack(fill=tk.X, pady=(0, 8))
        
        for tag in formatted["tags"][:5]:  # Limit to 5 tags
            tag_label = tk.Label(
                tags_frame,
                text=tag,
                font=(FONT_FAMILY, TAG_FONT_SIZE),
                bg=TAG_BG_COLOR,
                fg=TAG_TEXT_COLOR,
                padx=TAG_PADDING,
                pady=2
            )
            tag_label.pack(side=tk.LEFT, padx=(0, 5))
        
        # Metadata
        meta_text = f"Asked by {formatted['owner']} on {format_timestamp(formatted['creation_date'])}"
        meta_label = tk.Label(
            details_frame,
            text=meta_text,
            font=(FONT_FAMILY, SMALL_FONT_SIZE),
            bg=RESULT_BG_COLOR,
            fg="gray",
            anchor=tk.W
        )
        meta_label.pack(fill=tk.X)


def create_gui():
    """Create and run the GUI application"""
    root = tk.Tk()
    app = StackOverflowGUI(root)
    root.mainloop()


if __name__ == "__main__":
    create_gui()
