from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/ringtones')
def index():
    ringtones = os.listdir('static/ringtones')
    return render_template('index.html', ringtones=ringtones)

@app.route('/download/<filename>')
def download(filename):
    return send_from_directory('static/ringtones', filename, as_attachment=True)

@app.route('/songs')
def songs():
    songs_list = os.listdir('static/songs')
    return render_template('songs.html', songs=songs_list)

@app.route('/download_song/<filename>')
def download_song(filename):
    return send_from_directory('static/songs', filename, as_attachment=True)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)