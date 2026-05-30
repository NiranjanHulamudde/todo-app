from flask import Flask, jsonify, request
import psycopg2
import os

app = Flask(__name__)

def get_db():
        conn = psycopg2.connect(
                        host=os.getenv('DB_HOST', 'localhost'),
                                database=os.getenv('DB_NAME', 'todos'),
                                        user=os.getenv('DB_USER', 'postgres'),
                                                password=os.getenv('DB_PASSWORD', 'password')
                                                    )
            return conn

        @app.route('/api/health', methods=['GET'])
        def health():
                return jsonify({"status": "healthy"}), 200

            @app.route('/api/todos', methods=['GET'])
            def get_todos():
                    try:
                                conn = get_db()
                                        cursor = conn.cursor()
                                                cursor.execute('SELECT id, title, completed FROM todos;')
                                                        todos = cursor.fetchall()
                                                                cursor.close()
                                                                        conn.close()
                                                                                return jsonify([{"id": t[0], "title": t[1], "completed": t[2]} for t in todos]), 200
                                                                                except Exception as e:
                                                                                            return jsonify({"error": str(e)}), 500

                                                                                        @app.route('/api/todos', methods=['POST'])
                                                                                        def create_todo():
                                                                                                try:
                                                                                                            data = request.json
                                                                                                                    conn = get_db()
                                                                                                                            cursor = conn.cursor()
                                                                                                                                    cursor.execute('INSERT INTO todos (title, completed) VALUES (%s, %s) RETURNING id;', 
                                                                                                                                                                  (data['title'], False))
                                                                                                                                            todo_id = cursor.fetchone()[0]
                                                                                                                                                    conn.commit()
                                                                                                                                                            cursor.close()
                                                                                                                                                                    conn.close()
                                                                                                                                                                            return jsonify({"id": todo_id, "title": data['title'], "completed": False}), 201
                                                                                                                                                                            except Exception as e:
                                                                                                                                                                                        return jsonify({"error": str(e)}), 500

                                                                                                                                                                                    if __name__ == '__main__':
                                                                                                                                                                                            app.run(host='0.0.0.0', port=5000, debug=True)
                                                                                                                                                                                            
