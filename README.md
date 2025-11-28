# Stack Overflow Auto Search Tool

A Python-based desktop application that allows you to search Stack Overflow questions using a modern GUI interface.

![Stack Overflow Auto Search Tool](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Features

✨ **Modern GUI Interface** - Clean and intuitive tkinter-based interface
🔍 **Advanced Search** - Search by keywords and filter by tags
📊 **Multiple Sort Options** - Sort by relevance, votes, activity, or creation date
📝 **Detailed Results** - View question titles, scores, answer counts, tags, and more
🔗 **Direct Links** - Click on any question to open it in your browser
⚡ **Fast & Responsive** - Asynchronous API calls with loading indicators
🎨 **Stack Overflow Themed** - Familiar orange and blue color scheme

## Installation

### Prerequisites

- Python 3.7 or higher
- Internet connection (for API calls)

### Setup

1. **Clone or download this repository**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Application

Simply run the main script:

```bash
python main.py
```

### How to Search

1. **Enter Search Query**: Type your search terms in the "Search Query" field
   - Example: "how to sort list in python"

2. **Add Tags (Optional)**: Enter tags separated by semicolons
   - Example: "python;list;sorting"

3. **Select Sort Option**: Choose how to sort results
   - **Relevance**: Most relevant to your query (default)
   - **Votes**: Highest voted questions first
   - **Activity**: Most recently active questions
   - **Creation Date**: Newest questions first

4. **Click Search**: Press the Search button or hit Enter

### Understanding Results

Each result card displays:
- **Votes**: Number of upvotes the question received
- **Answers**: Number of answers (green if accepted answer exists)
- **Views**: Number of times the question was viewed
- **Title**: Clickable question title (opens in browser)
- **Tags**: Associated tags
- **Metadata**: Author and creation date

## Project Structure

```
stack flow/
│
├── main.py                    # Main entry point
├── gui.py                     # GUI implementation
├── stack_overflow_api.py      # API integration
├── config.py                  # Configuration settings
├── utils.py                   # Utility functions
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## API Information

This tool uses the **Stack Exchange API v2.3** to fetch questions from Stack Overflow.

- **API Endpoint**: `https://api.stackexchange.com/2.3/search/advanced`
- **Rate Limit**: 300 requests per day (no authentication)
- **Documentation**: [Stack Exchange API Docs](https://api.stackexchange.com/docs)

### API Features Used

- Search by keywords (`q` parameter)
- Filter by tags (`tagged` parameter)
- Multiple sort options (`sort` parameter)
- Pagination support
- Comprehensive question data

## Configuration

You can customize the application by editing `config.py`:

- **API Settings**: Timeout, page size, endpoints
- **GUI Styling**: Colors, fonts, dimensions
- **Sort Options**: Available sorting methods

## Dependencies

- **requests** (>=2.31.0): For making HTTP requests to the Stack Exchange API
- **tkinter**: Built-in Python GUI library (no installation needed)

## Troubleshooting

### "Connection Error" Message
- Check your internet connection
- Verify that Stack Exchange API is accessible
- Check if you've exceeded the API rate limit

### GUI Not Displaying Properly
- Ensure you're using Python 3.7 or higher
- Try resizing the window
- Check that tkinter is properly installed

### No Results Found
- Try broader search terms
- Remove or change tag filters
- Check spelling of search terms

## Keyboard Shortcuts

- **Enter**: Perform search (when in search fields)
- **Mouse Wheel**: Scroll through results

## Limitations

- Maximum 20 results per search (API limitation)
- 300 API requests per day without authentication
- Search requires either a query or at least one tag
- No answer content displayed (only question data)

## Future Enhancements

Potential features for future versions:
- User authentication for higher API limits
- Save favorite questions
- Export search results
- View answer previews
- Dark mode theme
- Search history

## License

This project is open source and available under the MIT License.

## Credits

- **Stack Exchange API**: For providing the data
- **Stack Overflow**: For the amazing Q&A platform
- **Python Community**: For the excellent libraries

## Support

If you encounter any issues or have suggestions, please:
1. Check the Troubleshooting section
2. Review the Stack Exchange API documentation
3. Verify your Python version and dependencies

---

**Note**: This is an unofficial tool and is not affiliated with Stack Overflow or Stack Exchange Inc.

**Happy Searching! 🚀**
