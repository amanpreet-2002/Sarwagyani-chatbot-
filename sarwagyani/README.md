# Sarwagyani Chatbot

A lightweight rule-based chatbot with:
- CLI mode
- Flask web interface (`/` UI + `/api/chat` endpoint)
- Basic memory, time, greetings, jokes, and AI tool recommendations

## Files
- `chatbot.py` - main runnable chatbot app (CLI + web)
- `database.py` - AI tools dataset/model helpers
- `test.html` - standalone HTML test/demo page
- `requirements.txt` - Python dependency list

## Quick Start
1. Create a virtual environment (recommended)
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run web mode:
   ```bash
   python chatbot.py --mode web
   ```
4. Open `http://127.0.0.1:5000`

## CLI Mode
```bash
python chatbot.py --mode cli
```

## Requirements
- Python 3.10+
- Flask 3.x

## License
Add a `LICENSE` file before public distribution (MIT is a common choice).
