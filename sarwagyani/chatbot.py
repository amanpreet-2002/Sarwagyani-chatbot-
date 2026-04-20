"""Apex chatbot with both CLI and web interface."""

from datetime import datetime
from flask import Flask, jsonify, render_template_string, request


class ApexChatbot:
		"""Lightweight rule-based chatbot."""

		def __init__(self) -> None:
				self.name = "Sarwagyani"
				self.memory: list[str] = []

		def reply(self, message: str) -> str:
				normalized = message.strip().lower()
				if not normalized:
						return "I am listening - say something."

				if normalized in {"hi", "hello", "hey", "hola"}:
						return "Hey there! I am Sarwagyani. How can I help today?"

				if "time" in normalized:
						now = datetime.now().strftime("%H:%M:%S")
						return f"Current time is {now}."

				if "help" in normalized or "what can you do" in normalized:
					return (
							"You can say hi, ask the time, tell me to remember notes, "
							"ask about AI recommendations, or type 'bye' to end the chat."
					)

				if "recommend" in normalized or "ai" in normalized or "ai recommend" in normalized:
					recommendations = [
						"Claude (by Anthropic) - Great for complex reasoning and code.",
						"ChatGPT (by OpenAI) - Versatile assistant with broad knowledge.",
						"Gemini (by Google) - Strong at research and summarization.",
						"LLaMA (Meta) - Open-source, runs locally.",
						"Copilot (Microsoft) - Integrated into VS Code and Office."
					]
					import random
					return random.choice(recommendations)

				if normalized.startswith("remember"):
						note = message.split("remember", 1)[1].strip()
						if note:
								self.memory.append(note)
								return f"Got it. I will remember: {note}"
						return "Tell me what to remember."

				if "recall" in normalized or "memory" in normalized:
						if self.memory:
								return "Here is what you asked me to remember: " + "; ".join(self.memory)
						return "I have not memorized anything yet."

				if "joke" in normalized:
						return "Why do programmers prefer dark mode? Because light attracts bugs."

				return "I am not sure about that yet, but I am learning."


bot = ApexChatbot()


def create_app() -> Flask:
		app = Flask(__name__)

		@app.get("/")
		def index() -> str:
				# Inline HTML for simplicity; serves a single-page chat UI.
				return render_template_string(
						"""
						<!doctype html>
						<html lang="en">
						<head>
							<meta charset="utf-8">
							<meta name="viewport" content="width=device-width, initial-scale=1" />
							<title>Sarwagyani Chatbot</title>
							<link rel="preconnect" href="https://fonts.googleapis.com">
							<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
							<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600&display=swap" rel="stylesheet">
							<style>
								:root {
									--bg: radial-gradient(circle at 20% 20%, #0f172a, #0b1020 45%, #060913 80%);
									--panel: rgba(255, 255, 255, 0.06);
									--accent: #34d399;
									--text: #e2e8f0;
									--muted: #94a3b8;
									--user: #38bdf8;
									--bot: #34d399;
									--border: rgba(255,255,255,0.08);
									--shadow: 0 20px 60px rgba(0,0,0,0.45);
								}
								* { box-sizing: border-box; }
								body {
									margin: 0;
									min-height: 100vh;
									display: flex;
									align-items: center;
									justify-content: center;
									background: var(--bg);
									color: var(--text);
									font-family: 'Space Grotesk', 'Segoe UI', sans-serif;
									padding: 24px;
								}
								.card {
									width: min(960px, 100%);
									background: var(--panel);
									border: 1px solid var(--border);
									border-radius: 18px;
									box-shadow: var(--shadow);
									display: grid;
									grid-template-rows: auto 1fr auto;
									overflow: hidden;
									backdrop-filter: blur(10px);
								}
								header {
									padding: 18px 20px;
									display: flex;
									justify-content: space-between;
									align-items: center;
									border-bottom: 1px solid var(--border);
								}
								header .title {
									font-size: 18px;
									font-weight: 600;
									letter-spacing: 0.02em;
								}
								header .status {
									color: var(--muted);
									font-size: 14px;
								}
								#transcript {
									padding: 20px;
									overflow-y: auto;
									display: grid;
									gap: 12px;
									background: linear-gradient(180deg, rgba(255,255,255,0.01), rgba(255,255,255,0.04));
								}
								.msg {
									max-width: 80ch;
									padding: 12px 14px;
									border-radius: 12px;
									border: 1px solid var(--border);
									background: rgba(0,0,0,0.2);
									line-height: 1.5;
									animation: fadeIn 180ms ease;
								}
								.msg.user { border-color: rgba(56,189,248,0.35); color: var(--text); }
								.msg.bot { border-color: rgba(52,211,153,0.35); color: var(--text); }
								footer {
									border-top: 1px solid var(--border);
									padding: 14px;
									display: flex;
									gap: 10px;
									background: rgba(0,0,0,0.25);
								}
								input[type="text"] {
									flex: 1;
									padding: 12px 14px;
									border-radius: 12px;
									border: 1px solid var(--border);
									background: rgba(255,255,255,0.04);
									color: var(--text);
									font-size: 15px;
								}
								button {
									padding: 12px 18px;
									border-radius: 12px;
									border: 1px solid rgba(52,211,153,0.45);
									background: linear-gradient(135deg, #34d399, #22c55e);
									color: #0b1020;
									font-weight: 600;
									cursor: pointer;
									transition: transform 120ms ease, box-shadow 120ms ease;
									box-shadow: 0 10px 30px rgba(52,211,153,0.35);
								}
								button:disabled { opacity: 0.6; cursor: not-allowed; box-shadow: none; }
								button:hover:not(:disabled) { transform: translateY(-1px); }
								@keyframes fadeIn { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: translateY(0); } }
							</style>
						</head>
						<body>
							<div class="card">
								<header>
									<div class="title">Sarwagyani Chatbot</div>
									<div class="status">Online</div>
								</header>
								<div id="transcript">
									<div class="msg bot">Hello! I am Sarwagyani. Ask me the time, tell me to remember something, or say hi.</div>
								</div>
								<footer>
									<input id="message" type="text" placeholder="Type a message and press Enter" autocomplete="off" />
									<button id="send">Send</button>
								</footer>
							</div>
							<script>
								const transcript = document.getElementById('transcript');
								const input = document.getElementById('message');
								const sendBtn = document.getElementById('send');

								function appendMessage(text, author) {
									const div = document.createElement('div');
									div.className = `msg ${author}`;
									div.textContent = text;
									transcript.appendChild(div);
									transcript.scrollTop = transcript.scrollHeight;
								}

								async function sendMessage() {
									const text = input.value.trim();
									if (!text) return;
									appendMessage(text, 'user');
									input.value = '';
									sendBtn.disabled = true;

									try {
										const res = await fetch('/api/chat', {
											method: 'POST',
											headers: { 'Content-Type': 'application/json' },
											body: JSON.stringify({ message: text })
										});
										const data = await res.json();
										const reply = data.reply || 'I did not catch that.';
										appendMessage(reply, 'bot');
									} catch (err) {
										appendMessage('Network error. Please try again.', 'bot');
									} finally {
										sendBtn.disabled = false;
										input.focus();
									}
								}

								sendBtn.addEventListener('click', sendMessage);
								input.addEventListener('keydown', (e) => {
									if (e.key === 'Enter' && !e.shiftKey) {
										e.preventDefault();
										sendMessage();
									}
								});
								input.focus();
							</script>
						</body>
						</html>
						"""
				)

		@app.post("/api/chat")
		def chat() -> tuple[dict[str, str], int] | dict[str, str]:
				data = request.get_json(silent=True) or {}
				message = str(data.get("message", "")).strip()
				if not message:
						return {"reply": "Please type something."}, 200

				reply_text = bot.reply(message)
				return jsonify({"reply": reply_text})

		return app


def run_cli() -> None:
		print("Sarwagyani chatbot ready. Say something (type 'bye' to exit).")
		while True:
				try:
						user_input = input("You: ")
				except EOFError:
						print("\nGoodbye!")
						break

				if user_input.strip().lower() in {"bye", "exit", "quit"}:
						print("Sarwagyani: Goodbye!")
						break

				response = bot.reply(user_input)
				print(f"Sarwagyani: {response}")


def run_web(host: str = "127.0.0.1", port: int = 5000) -> None:
		app = create_app()
		app.run(host=host, port=port, debug=False)


if __name__ == "__main__":
		import argparse

		parser = argparse.ArgumentParser(description="Run Sarwagyani chatbot in web or CLI mode.")
		parser.add_argument("--mode", choices=["web", "cli"], default="web", help="Launch mode (web default)")
		parser.add_argument("--host", default="127.0.0.1", help="Host for web mode")
		parser.add_argument("--port", type=int, default=5000, help="Port for web mode")
		args = parser.parse_args()

		if args.mode == "cli":
				run_cli()
		else:
				run_web(host=args.host, port=args.port)