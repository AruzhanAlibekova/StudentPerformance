from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

from main import Student

PAGE = """<!DOCTYPE html>
<html lang="kk">
<head>
<meta charset="utf-8">
<title>Студент үлгерімі</title>
<style>
body { font-family: Arial; background: #eef2f7; }
.box { width: 360px; margin: 50px auto; background: white; padding: 24px; border-radius: 12px; }
input, button { width: 100%; box-sizing: border-box; padding: 10px; margin: 6px 0 14px; }
button { background: #2563eb; color: white; border: 0; border-radius: 6px; }
</style>
</head>
<body>
<div class="box">
<h2>Студент үлгерімін есептеу</h2>
<form method="post">
Аты: <input name="name" required>
Тобы: <input name="group" required>
Бағалары (үтір арқылы): <input name="grades" placeholder="90, 85, 95">
<button>Есептеу</button>
</form>
RESULT
</div>
</body>
</html>"""


class Handler(BaseHTTPRequestHandler):
    def show(self, result):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(PAGE.replace("RESULT", result).encode("utf-8"))

    def do_GET(self):
        self.show("")

    def do_POST(self):
        length = int(self.headers["Content-Length"])
        data = parse_qs(self.rfile.read(length).decode("utf-8"))
        name = data.get("name", [""])[0]
        group = data.get("group", [""])[0]
        text = data.get("grades", [""])[0]

        try:
            grades = [int(x) for x in text.split(",") if x.strip()]
            if any(g < 0 or g > 100 for g in grades):
                raise ValueError
        except ValueError:
            self.show("<p>Қате: бағаларды 0-ден 100-ге дейінгі санмен жазыңыз.</p>")
            return

        s = Student(name, group, grades)
        self.show(
            f"<h3>{escape(s.name)}, {escape(s.group)}</h3>"
            f"<p>Орташа балл: <b>{s.average()}</b></p>"
            f"<p>Үлгерім деңгейі: <b>{s.rating()}</b></p>"
        )


print("Сайт: http://localhost:8000")
HTTPServer(("localhost", 8000), Handler).serve_forever()