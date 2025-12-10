from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

# ВАЖНО: Добавить эту настройку для статических файлов
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0
app.config['TEMPLATES_AUTO_RELOAD'] = True

@app.route('/')
def index():
    return render_template('index.html')

# Маршрут для статических файлов
@app.route('/static/<path:path>')
def serve_static(path):
    return send_from_directory('static', path)

# Маршрут для картинок
@app.route('/images/<path:filename>')
def serve_image(filename):
    return send_from_directory('static/images', filename)

# ВАЖНО: Убираем app.run() или меняем
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)