
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

HOST = "0.0.0.0"
PORT = 8000

server = ThreadingHTTPServer(
    (HOST, PORT),
    SimpleHTTPRequestHandler
)

print("Classroom Audio Local Server Started")
print("Teacher: http://127.0.0.1:8000/teacher.html")
print("Student: http://127.0.0.1:8000/student.html")

server.serve_forever()
