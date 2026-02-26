const socket = io();
let ROOM, USER;

function createRoom() {
    USER = username.value;
    ROOM = room.value;
    socket.emit("create_room", { room: ROOM, username: USER });
}

function joinRoom() {
    USER = username.value;
    ROOM = room.value;
    socket.emit("join_room", { room: ROOM, username: USER });
}

socket.on("room_joined", data => {
    login.hidden = true;
    game.hidden = false;
    updateGame(data);
});

socket.on("update", data => updateGame(data));

function updateGame(data) {
    puzzle.innerText = data.puzzle.q;
    level.innerText = data.level;
    scores.innerHTML = "";

    for (let p in data.players) {
        scores.innerHTML += `<li>${p}: ${data.players[p]}</li>`;
    }
}

function submitAnswer() {
    socket.emit("submit_answer", {
        room: ROOM,
        username: USER,
        answer: answer.value
    });
    answer.value = "";
}

function sendMessage() {
    socket.emit("send_message", {
        room: ROOM,
        user: USER,
        msg: msg.value
    });
    msg.value = "";
}

socket.on("receive_message", data => {
    messages.innerHTML += `<p><b>${data.user}:</b> ${data.msg}</p>`;
});
