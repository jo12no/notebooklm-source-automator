# NotebookLM Source Automator

- An automated tool for bulk adding sources to Google NotebookLM notebooks using Selenium WebDriver.
- Streamlines the process of creating NotebookLM notebooks with multiple web sources and YouTube videos.
- There is a separate util to delete all notebooks. 

NotebookLM doesn't currently offer the ability to do these features at scale.

This means you can automatically add 50 YouTube videos to your AI notebook, which would otherwise be manual! 

This is offered for reference and testing of Claude Code functionality. 

## Features

- 🚀 Automated source addition to NotebookLM
- 📹 Support for YouTube videos and websites
- 🔄 Batch processing from source list file
- ⚡ Configurable source limits and timeouts
- 🔐 Chrome profile persistence for authentication
- 📊 Comprehensive logging and error handling

## Prerequisites

- Python 3.7+
- Google Chrome browser
- Chrome profile with NotebookLM access
- pip libraries

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd notebooklm-source-automator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create your source list:
```bash
# Edit list_of_sources.txt with your URLs (one per line)
https://www.example.com
https://www.youtube.com/watch?v=example
```

## Usage

### Add Sources to New Notebook
```bash
python add_sources.py
```

### Delete All Notebooks (Use with caution!)
```bash
python delete_all_notebooks.py
```

## Example Flow & Logs
<img width="1035" height="214" alt="example_flow" src="https://github.com/user-attachments/assets/54e36c70-d3a5-4912-bd17-132969e24b8f" />


## Configuration

### Environment Variables (Optional)
```bash
export CHROME_PROFILE_DIR="/path/to/your/chrome/profile"
export CHROME_PROFILE_NAME="Profile 1"
export ELEMENT_TIMEOUT="10"
export SOURCE_CAP="50"
```

### Chrome Profile Setup
The tool uses Chrome profiles to maintain authentication. Make sure you're logged into NotebookLM in your specified Chrome profile.


## File Structure

- `add_sources.py` - Main script for adding sources to NotebookLM
- `delete_all_notebooks.py` - Utility to delete all existing notebooks
- `utils.py` - Shared utilities for browser automation
- `config.py` - Configuration constants and settings
- `list_of_sources.txt` - Source URLs (one per line)
- `requirements.txt` - Python dependencies

## How It Works

1. **Browser Setup**: Launches Chrome with your specified profile
2. **Authentication**: Checks login status and waits for manual login if needed
3. **Navigation**: Navigates to NotebookLM and creates new notebook
4. **Source Processing**: Reads URLs from `list_of_sources.txt`
5. **Automated Addition**: Adds each source using appropriate UI elements
6. **Completion**: Provides final notebook URL and closes session

## Supported Source Types

- **Websites**: Any valid HTTP/HTTPS URL
- **YouTube Videos**: YouTube watch URLs (e.g., `https://www.youtube.com/watch?v=...`)

## Error Handling

The tool includes comprehensive error handling for:
- Login timeouts and failures
- Missing UI elements
- Invalid URLs
- Network connectivity issues
- Browser automation failures

## Limitations

- Maximum 50 sources per notebook (configurable)
- Requires manual login if session expires
- Chrome-specific implementation
- Rate limited by NotebookLM UI response times

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed - see the [LICENSE](LICENSE) file for details.

## Disclaimer

This tool is for educational and personal use only. Please respect Google's terms of service and rate limits when using this automation tool.

## Troubleshooting

### Common Issues

**Login Required**: If the script stops at login, manually log into NotebookLM in the Chrome window and the script will continue.

**Element Not Found**: Increase `ELEMENT_TIMEOUT` if UI elements load slowly.

**Too Many Sources**: Reduce `SOURCE_CAP` if hitting NotebookLM limits.

**Chrome Profile Issues**: Ensure the specified Chrome profile directory exists and has NotebookLM access.
