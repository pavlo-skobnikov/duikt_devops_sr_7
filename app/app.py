import logging
import os
from pathlib import Path

import psycopg
from flask import Flask, jsonify, request

# Flask application setup.
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler()]
)

logger = logging.getLogger(__name__)

app = Flask(__name__)

# DB setup.
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'port': os.getenv('DB_PORT', '5432'),
    'dbname': os.getenv('DB_NAME', 'application'),
    'user': os.getenv('DB_USER', 'admin'),
    'password': os.getenv('DB_PASSWORD', 'admin'),
}


def get_db_connection() -> psycopg.connection.Connection:
    """Create database connection"""
    return psycopg.connect(**DB_CONFIG)


def run_sql_migrations():
    for migration_file_path in Path('./app/sql').iterdir():
        if migration_file_path.is_file():
            logger.info(f'Running migration file: {migration_file_path.name}...')

            with get_db_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(migration_file_path.read_text())
                    connection.commit()

            logger.info(f'Ran migration file successfully: {migration_file_path.name}...')


# Home route.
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


# Messages route.
@app.route('/messages', methods=['GET', 'POST'])
def messages():
    """JSON API for messages"""
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            if request.method == 'GET':
                cursor.execute('SELECT id, name, message, created_at FROM messages ORDER BY created_at DESC')

                messages_list = cursor.fetchall()
                print(messages_list)

                cursor.close()
                connection.close()

                return jsonify([{
                    'name': row[1],
                    'message': row[2],
                    'submitted': row[3],
                } for row in messages_list])
            elif request.method == 'POST':
                data = request.get_json() or {}
                name = data.get('name')
                message = data.get('message')

                if not name or not message:
                    return jsonify({'error': 'Message is required'}), 400

                cursor.execute(
                    'INSERT INTO messages (name, message) VALUES (%s, %s) RETURNING id, name, message, created_at',
                    (name, message)
                )

                connection.commit()
                cursor.close()
                connection.close()

                return jsonify({'status': 'success'}), 201
            else:
                return jsonify({'error': 'Method not allowed'}), 405


if __name__ == '__main__':
    logger.info('Running DB migrations...')
    run_sql_migrations()

    logger.info('Starting Flask server...')
    app.run(host='0.0.0.0', port=5000)
