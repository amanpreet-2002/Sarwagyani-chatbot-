# Testing Guide

## 1) Dependency check
```bash
pip install -r requirements.txt
```

## 2) CLI smoke test
```bash
python chatbot.py --mode cli
```
Try:
- `hi`
- `time`
- `remember buy milk`
- `recall`
- `bye`

Expected:
- Greeting/time/memory responses appear
- Exits cleanly on `bye`

## 3) Web smoke test
```bash
python chatbot.py --mode web
```
Open `http://127.0.0.1:5000` and send:
- `hello`
- `what can you do`
- `tell me a joke`

Expected:
- UI loads
- Messages are sent/received
- No server crash

## 4) API check (optional)
Use any REST client:
- `POST /api/chat`
- JSON body: `{ "message": "hello" }`

Expected JSON:
- `{ "reply": "..." }`
