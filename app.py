from flask import Flask, render_template, request, redirect, url_for, session
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')


@app.route('/', methods=['GET'])
def hello():
    if 'chat_history' not in session:
        session['chat_history'] = []
        session['chat_history'].append({
            'sender': 'bot',
            'message': 'Hello! I\'m the M.E.R.I.T Chat-Bot. How can I help you today?',
            'timestamp': datetime.now().strftime('%H:%M')
        })
    
    return render_template("index.html", chat_history=session['chat_history'])


@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.form.get('message', '').strip()
    
    if user_message:
        # Initialize chat history if not exists
        if 'chat_history' not in session:
            session['chat_history'] = []
        
        # Add user message to chat history
        session['chat_history'].append({
            'sender': 'user',
            'message': user_message,
            'timestamp': datetime.now().strftime('%H:%M')
        })
        
        # Integrate  chatbot logic here
        bot_response = f"This is a test for the code to check if the chat history is working or not"
        
        # Add bot response to chat history
        session['chat_history'].append({
            'sender': 'bot',
            'message': bot_response,
            'timestamp': datetime.now().strftime('%H:%M')
        })
        
        # Mark session as modified
        session.modified = True
    
    return redirect(url_for('hello'))


@app.route('/clear', methods=['POST'])
def clear_chat():
    session['chat_history'] = []
    return redirect(url_for('hello'))


@app.route("/data_upload")
def feed_data():
    return render_template("data_form.html")


if __name__ == '__main__':
    app.run(debug=True)