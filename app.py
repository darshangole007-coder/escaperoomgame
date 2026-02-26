from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit, join_room
import random, time

app = Flask(__name__)
app.config["SECRET_KEY"] = "escape_multiplayer"
socketio = SocketIO(app, cors_allowed_origins="*")

rooms = {}

PUZZLES = [
    {"q": "5 + 7 ?", "a": "12"},
    {"q": "Binary of 6?", "a": "110"},
    {"q": "Reverse of 'room'?", "a": "moor"},
    {"q": "9 x 8 ?", "a": "72"},
]

TIME_LIMIT = 300

@app.route("/")
def index():
    return render_template("index.html")

@socketio.on("create_room")
def create_room(data):
    room = data["room"]
    username = data["username"]

    rooms[room] = {
        "players": {},
        "puzzle": random.choice(PUZZLES),
        "level": 1,
        "start": time.time()
    }

    join_room(room)
    rooms[room]["players"][username] = 0

    emit("room_joined", rooms[room], room=room)

@socketio.on("join_room")
def join_game(data):
    room = data["room"]
    username = data["username"]

    if room not in rooms:
        emit("error", "Room does not exist")
        return

    join_room(room)
    rooms[room]["players"][username] = 0
    emit("room_joined", rooms[room], room=room)

@socketio.on("submit_answer")
def submit(data):
    room = data["room"]
    username = data["username"]
    answer = data["answer"]

    puzzle = rooms[room]["puzzle"]

    if answer == puzzle["a"]:
        rooms[room]["players"][username] += 100
        rooms[room]["level"] += 1
        rooms[room]["puzzle"] = random.choice(PUZZLES)

    emit("update", rooms[room], room=room)

@socketio.on("send_message")
def chat(data):
    emit("receive_message", data, room=data["room"])

if __name__ == "__main__":
    socketio.run(app, debug=True)
