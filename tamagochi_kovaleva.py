import socket

HOST = "127.0.0.1"
PORT = 5000
health = 50

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(5)

print(f"Сервер запущен: http://{HOST}:{PORT}")

while True:
    conn, addr = server.accept()

    request = conn.recv(4096).decode("utf-8", errors="ignore")

    if request.startswith("POST"):
        health = min(100, health + 20)

    face = "😺" if health > 60 else "😿" if health < 30 else "😸"

    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Котёнок</title>
</head>
<body style="text-align:center; font-family:Arial;">
<h1>Мой котёнок</h1>
<div style="font-size:100px;">{face}</div>
<h2>Здоровье: {health}/100</h2>

<form method="POST">
<button style="font-size:25px; padding:15px;">
Покормить котёнка
</button>
</form>
</body>
</html>"""

    body = html.encode("utf-8")

    response = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: text/html; charset=utf-8\r\n"
        f"Content-Length: {len(body)}\r\n"
        "Connection: close\r\n"
        "\r\n"
    ).encode("utf-8") + body

    conn.sendall(response)
    conn.close()