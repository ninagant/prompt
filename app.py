from flask import Flask, render_template_string, request, session
import llm_sse_client
import asyncio
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)  # Secure random 64-character hex string
history = None

def process_prompt(prompt_text):
    # Add your processing logic here
    client_response = llm_sse_client.client_manager().process_prompt(prompt_text)
    return asyncio.run(client_response)

@app.route('/', methods=['GET', 'POST'])
def prompt():
    user_input = 'What is the price of BTC?'
    history = session.get('history', [])
    processed_output = ''
    print(f"Current history: {history}")
    if request.method == 'POST':
        user_input = request.form.get('prompt', '')
        processed_output = process_prompt(user_input)
        if user_input and processed_output:
            history.append({'question': user_input, 'answer': processed_output})
            if len(history) > 20:
                history = history[-20:]
            session['history'] = history
    return render_template_string('''
        <html>
        <head>
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <style>
                body {
                    background: #f7f8fa;
                    font-family: 'Inter', 'Segoe UI', Arial, sans-serif;
                    display: flex;
                    flex-direction: column;
                    align-items: center;
                    min-height: 100vh;
                    margin: 0;
                }
                .container {
                    background: #fff;
                    box-shadow: 0 4px 24px rgba(0,0,0,0.08);
                    border-radius: 16px;
                    padding: 32px 24px 24px 24px;
                    width: 60vw;
                    min-width: 350px;
                    max-width: 60vw;
                }
                h2 {
                    margin-top: 0;
                    font-weight: 600;
                    color: #222;
                    font-size: 1.5rem;
                    text-align: center;
                }
                form {
                    display: flex;
                    flex-direction: column;
                    gap: 16px;
                }
                input[name="prompt"] {
                    padding: 14px 16px;
                    border: 1px solid #e0e3e8;
                    border-radius: 12px;
                    font-size: 1rem;
                    outline: none;
                    transition: border-color 0.2s;
                }
                input[name="prompt"]:focus {
                    border-color: #a3a8b8;
                }
                .submit-btn {
                    background: linear-gradient(90deg, #6c47ff 0%, #a259ff 100%);
                    color: #fff;
                    border: none;
                    border-radius: 12px;
                    padding: 12px;
                    font-size: 1rem;
                    font-weight: 600;
                    cursor: pointer;
                    box-shadow: 0 2px 8px rgba(108,71,255,0.08);
                    transition: background 0.2s;
                }
                .submit-btn:hover {
                    background: linear-gradient(90deg, #a259ff 0%, #6c47ff 100%);
                }
                .result {
                    margin-top: 24px;
                    background: #f3f4f8;
                    border-radius: 12px;
                    padding: 16px;
                    color: #333;
                    font-size: 1.05rem;
                    text-align: left;
                }
            </style>
        </head>
        <body>
            <div>&nbsp;</div>
            <div class="container">
                <h2>Crypto Prompt Playground</h2>
                <form method="post">
                    <input name="prompt" placeholder="Enter your prompt..." value="{{ user_input }}" autocomplete="off" autofocus>
                    <input type="submit" value="Send" class="submit-btn">
                </form>
                {% if processed_output %}
                    <div class="result">
                        <strong>{{ processed_output }}</strong>
                    </div>
                {% endif %}
            </div>
            <div>&nbsp;</div>
            {% if history %}
                <div class="container">
                    <h2>History</h2>
                    <ul style="list-style:none; padding:0;">
                    {% for item in history[::-1] %}
                        <li style="margin-bottom:18px; background:#f3f4f8; border-radius:10px; padding:12px;">
                            <div><strong>Q:</strong> {{ item.question }}</div>
                            <div><strong>A:</strong> {{ item.answer }}</div>
                        </li>
                    {% endfor %}
                    </ul>
                </div>
            {% endif %}
        </body>
        </html>
    ''', user_input=user_input, processed_output=processed_output, history=history)

if __name__ == '__main__':
    app.run(debug=True, port=5002)