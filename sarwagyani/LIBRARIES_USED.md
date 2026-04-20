# Libraries Used in `chatbot.py`

This file lists the libraries/modules used in the chatbot script and why they are used.

## External Library (install required)

1. **Flask**
   - Imports used: `Flask`, `jsonify`, `render_template_string`, `request`
   - Purpose:
     - `Flask`: creates the web application
     - `jsonify`: returns JSON responses from API endpoints
     - `render_template_string`: serves inline HTML for the chat UI
     - `request`: reads incoming POST data from users
   - Install:
     - `pip install Flask`

## Python Standard Library (no install required)

1. **datetime**
   - Import used: `datetime`
   - Purpose: gets current time for chatbot replies.

2. **argparse**
   - Imported inside `if __name__ == "__main__":`
   - Purpose: handles command-line arguments like `--mode`, `--host`, and `--port`.

3. **random**
   - Imported inside the recommendation block in `reply()`
   - Purpose: picks a random AI recommendation to return.

## Notes

- Only **Flask** is a third-party dependency in this file.
- `requirements.txt` already includes Flask for deployment.
