import os
from openai import OpenAI
import gradio as gr
from prompts import SYSTEM_PROMPT

OPENAI_API_KEY = None  # will be fetched at inference time

def fetch_api_key():
    return os.getenv("OPENAI_API_KEY")

def respond(message, history):
    global OPENAI_API_KEY
    if OPENAI_API_KEY is None:
        OPENAI_API_KEY = fetch_api_key()
    if not OPENAI_API_KEY:
        return "🔐 Set OPENAI_API_KEY in this Space's secrets to enable inference."
    client = OpenAI(api_key=OPENAI_API_KEY)
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    for h_user, h_assistant in history:
        msgs.append({"role": "user", "content": h_user})
        msgs.append({"role": "assistant", "content": h_assistant})
    msgs.append({"role": "user", "content": message})
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=msgs,
        )
        return resp.choices[0].message.content
    except Exception as exc:
        return f"⚠️ Inference error: {exc}"

def clear_secrets():
    global OPENAI_API_KEY
    OPENAI_API_KEY = None

def main():
    with gr.Blocks(title="DeFi Executor 🧠") as demo:
        gr.Markdown(
            """
            # DeFi Executor 🚀
            DeFi Executor is an AI agent that listens to your voice or text commands and autonomously executes token swaps, yield farming deposits, and portfolio rebalancing across multiple chains. Just tell it what you need — it handles the rest.
            """
        )
        chatbot = gr.Chatbot()
        msg = gr.Textbox(placeholder="Type your DeFi command here...", label="Command")
        clear = gr.ClearButton([msg, chatbot])

        def respond_on_click(message, chat_history):
            bot_reply = respond(message, chat_history)
            chat_history.append((message, bot_reply))
            return "", chat_history

        msg.submit(respond_on_click, [msg, chatbot], [msg, chatbot])

    demo.launch()

if __name__ == "__main__":
    main()
# fix later
# adjust
# not sure why
# hmm
# hmm
# idk
