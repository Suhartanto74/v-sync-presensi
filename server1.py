from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
    return "Server Radar V-SYNC Aktif!"

@socketio.on('join')
def handle_join(data):
    nama = data.get('name')
    print(f"📢 ABSEN MASUK: {nama} baru saja mengaktifkan radar!")
    # Di sini Bapak bisa tambahkan kode untuk simpan ke Excel atau Database

if __name__ == '__main__':
    # Jalankan di port 5000
    socketio.run(app, host='0.0.0.0', port=5000)