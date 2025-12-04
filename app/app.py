from flask import Flask

app = Flask(__name__)


@app.route('/')
def home():
    """Simple home page"""
    return '''
    <html>
        <body>
            <h1>Hello, DevOps! 🚀</h1>
            <p>API endpoint: <a href="/messages">/messages</a></p>
            <ul>
                <li>POST - Persist a message</li>
                <li>GET - Retrieve all saved messaged</li>
            </ul>
        </body>
    </html>
    '''


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
