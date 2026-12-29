import os, socket, sys
sock_path = sys.argv[1]
if os.path.exists(sock_path): os.unlink(sock_path)
srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
srv.bind(sock_path); srv.listen(1)
conn, _ = srv.accept()
for line in conn.makefile("rb"):
    enc = "utf-8"
    try: line.decode("utf-8")
    except UnicodeDecodeError: enc = "latin-1"
    print(enc, flush=True)