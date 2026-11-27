
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import subprocess
import base64

class NotificationHandler(BaseHTTPRequestHandler):

    def do_POST(self):
        if self.path != "/notify":
            self.send_error(404)
            return

        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length))

            title = str(data.get("title", "NEXUS AI"))
            message = str(data.get("message", "No briefing available"))

            # Safely escape PowerShell single quotes
            title = title.replace("'", "''")
            message = message.replace("'", "''")

            script = f"""
            Add-Type -AssemblyName PresentationFramework
            [System.Windows.MessageBox]::Show(
                '{message}',
                '{title}',
                'OK',
                'Information'
            )
            """

            encoded = base64.b64encode(
                script.encode("utf-16le")
            ).decode("ascii")

            subprocess.Popen([
                "powershell.exe",
                "-NoProfile",
                "-EncodedCommand",
                encoded
            ])

            response = {
                "status": "success",
                "message": "NEXUS AI notification launched"
            }

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())

        except Exception as e:
            self.send_error(500, str(e))

server = HTTPServer(("127.0.0.1", 8765), NotificationHandler)

print("NEXUS AI Notification Server running!")
print("Address: http://127.0.0.1:8765")

server.serve_forever()
