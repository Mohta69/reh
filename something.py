# 1. Write a program to implement Caesar Cipher.
def caesar(text, key):
    result = ""
    for ch in text:
        if ch.isalpha():
            start = ord('A') if ch.isupper() else ord('a')
            result += chr((ord(ch) - start + key) % 26 + start)
        else:
            result += ch
    return result

text = input("Enter text: ")
key = int(input("Enter key: "))
enc = caesar(text, key)
print("Encrypted:", enc)
print("Decrypted:", caesar(enc, -key))


# 2. Write a program to implement Vigenère Cipher.
def vigenere(text, key, mode):
    result = ""
    j = 0
    for ch in text:
        if ch.isalpha():
            start = ord('A') if ch.isupper() else ord('a')
            shift = ord(key[j % len(key)].lower()) - ord('a')
            result += chr((ord(ch) - start + mode * shift) % 26 + start)
            j += 1
        else:
            result += ch
    return result

text = input("Enter text: ")
key = input("Enter key: ")
enc = vigenere(text, key, 1)
print("Encrypted:", enc)
print("Decrypted:", vigenere(enc, key, -1))


# 3. Write a program to implement Playfair Cipher.
def make_matrix(key):
    letters = ""
    for ch in key.upper() + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        ch = ch.replace("J", "I")
        if ch.isalpha() and ch not in letters:
            letters += ch
    return letters

def make_pairs(text):
    text = [c for c in text.upper().replace("J", "I") if c.isalpha()]
    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        filler = "X" if a != "X" else "Q"
        if i + 1 < len(text) and text[i + 1] != a:
            pairs.append((a, text[i + 1]))
            i += 2
        else:
            pairs.append((a, filler))
            i += 1
    return pairs

def playfair(pairs, m, mode):
    result = ""
    for a, b in pairs:
        r1, c1 = divmod(m.index(a), 5)
        r2, c2 = divmod(m.index(b), 5)
        if r1 == r2:
            c1, c2 = (c1 + mode) % 5, (c2 + mode) % 5
        elif c1 == c2:
            r1, r2 = (r1 + mode) % 5, (r2 + mode) % 5
        else:
            c1, c2 = c2, c1
        t = m[r1 * 5 + c1] + m[r2 * 5 + c2]
        result += t
    return result

key = input("Enter key: ")
text = input("Enter text: ")
m = make_matrix(key)
print("Key Matrix:")
for i in range(0, 25, 5):
    print(" ".join(m[i:i + 5]))
enc = playfair(make_pairs(text), m, 1)
print("Encrypted:", enc)
pairs = [(enc[i], enc[i + 1]) for i in range(0, len(enc), 2)]
print("Decrypted:", playfair(pairs, m, -1))


# 4. Write a program to implement Cyclic Redundancy Check (CRC).
def divide(data, gen):
    bits = list(data)
    for i in range(len(data) - len(gen) + 1):
        if bits[i] == '1':
            for j in range(len(gen)):
                bits[i + j] = str(int(bits[i + j]) ^ int(gen[j]))
    return "".join(bits[-(len(gen) - 1):])

data = input("Enter data bits: ")
gen = input("Enter generator bits: ")
crc = divide(data + "0" * (len(gen) - 1), gen)
code = data + crc
print("CRC:", crc)
print("Transmitted codeword:", code)
received = input("Enter received codeword: ")
if "1" in divide(received, gen):
    print("Error detected")
else:
    print("No error")


# 5. Write a program to send a message from a server to a client using socket programming on the same device.
# Server Code
import socket
server = socket.create_server(("127.0.0.1", 5005))
print("Server is waiting...")
conn, addr = server.accept()
print("Connected to", addr[0])
msg = input("Enter message: ")
conn.sendall(msg.encode())
conn.close()
server.close()

# Client Code
import socket
client = socket.create_connection(("127.0.0.1", 5005))
print("Message from server:", client.recv(1024).decode())
client.close()


# 6. Write a program to send a message from a server to multiple clients using socket programming.
# Server Code
import socket
server = socket.create_server(("127.0.0.1", 5006))
total = int(input("Number of clients: "))
clients = []
while len(clients) < total:
    conn, addr = server.accept()
    clients.append(conn)
    print("Client", len(clients), "connected")
msg = input("Enter message: ")
for conn in clients:
    conn.sendall(msg.encode())
    conn.close()
print("Message sent to all clients")
server.close()

# Client Code
import socket
client = socket.create_connection(("127.0.0.1", 5006))
print("Message from server:", client.recv(1024).decode())
client.close()


# 7. Implement a UDP echo client-server program. The server sends back the message received from the client.
# Server Code
import socket
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(("127.0.0.1", 5007))
print("UDP server is running...")
data, addr = server.recvfrom(1024)
print("Received:", data.decode())
server.sendto(data, addr)
server.close()

# Client Code
import socket
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
msg = input("Enter message: ")
client.sendto(msg.encode(), ("127.0.0.1", 5007))
data, addr = client.recvfrom(1024)
print("Echo from server:", data.decode())
client.close()


# 8. Implement a client-server program based on UDP socket in which the client sends a binary message to the server and server sends back the number of ones in the message.
# Server Code
import socket
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(("127.0.0.1", 5008))
print("UDP server is running...")
data, addr = server.recvfrom(1024)
msg = data.decode()
print("Binary message:", msg)
if msg and set(msg) <= {"0", "1"}:
    reply = "Number of ones = " + str(msg.count("1"))
else:
    reply = "Invalid binary message"
server.sendto(reply.encode(), addr)
server.close()

# Client Code
import socket
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
msg = input("Enter binary message: ")
client.sendto(msg.encode(), ("127.0.0.1", 5008))
data, addr = client.recvfrom(1024)
print(data.decode())
client.close()


# 9. Write a program in which the client reads a text file and sends it to the server.
# Server Code
import socket
server = socket.create_server(("127.0.0.1", 5009))
print("Server is waiting...")
conn, addr = server.accept()
data = b""
while True:
    part = conn.recv(1024)
    if not part:
        break
    data += part
print("File content received:")
print(data.decode())
conn.close()
server.close()

# Client Code
import socket
name = input("Enter file name: ")
with open(name, "rb") as f:
    data = f.read()
client = socket.create_connection(("127.0.0.1", 5009))
client.sendall(data)
client.close()
print("File sent successfully")


# 10. Write a multi-client server program that handles several clients at the same time. Each client is uniquely identified using a unique client ID. The server also maintains the unique joining and leaving time of every client. The server sends response messages to only that client that made request.
# Server Code
import socket
import threading
from datetime import datetime

def now():
    return datetime.now().strftime("%H:%M:%S.%f")[:-3]

def handle(conn, cid):
    print("Client", cid, "joined at", now())
    while True:
        msg = conn.recv(1024).decode()
        if not msg or msg == "exit":
            break
        print("Client", cid, "says:", msg)
        reply = "Server reply to Client " + str(cid) + ": got '" + msg + "'"
        conn.sendall(reply.encode())
    print("Client", cid, "left at", now())
    conn.close()

server = socket.create_server(("127.0.0.1", 5010))
print("Server started")
cid = 0
while True:
    conn, addr = server.accept()
    cid += 1
    threading.Thread(target=handle, args=(conn, cid)).start()

# Client Code
import socket
client = socket.create_connection(("127.0.0.1", 5010))
while True:
    msg = input("Enter message: ")
    if not msg:
        continue
    client.sendall(msg.encode())
    if msg == "exit":
        break
    print(client.recv(1024).decode())
client.close()


# 11. Write a multi-client server that receives a file from each client and stores each one under a unique name.
# Server Code
import socket
import threading

def handle(conn, cid):
    name = "client" + str(cid) + "_file.txt"
    with open(name, "wb") as f:
        while True:
            part = conn.recv(1024)
            if not part:
                break
            f.write(part)
    print("File saved as", name)
    conn.close()

server = socket.create_server(("127.0.0.1", 5011))
print("Server started")
cid = 0
while True:
    conn, addr = server.accept()
    cid += 1
    threading.Thread(target=handle, args=(conn, cid)).start()

# Client Code
import socket
name = input("Enter file name: ")
with open(name, "rb") as f:
    data = f.read()
client = socket.create_connection(("127.0.0.1", 5011))
client.sendall(data)
client.close()
print("File sent successfully")


# 12. Write a program where one server has multiple active clients connected, and the server can send a message to one selected client.
# Server Code
import socket
import threading

clients = {}

def accept_clients(server):
    cid = 0
    while True:
        conn, addr = server.accept()
        cid += 1
        clients[cid] = conn
        print("Client", cid, "connected")

server = socket.create_server(("127.0.0.1", 5012))
print("Server started")
threading.Thread(target=accept_clients, args=(server,), daemon=True).start()
input("Press Enter after clients connect\n")

while True:
    choice = input("Enter client ID (0 to exit): ")
    if choice == "0":
        break
    if choice.isdigit() and int(choice) in clients:
        msg = input("Enter message: ")
        clients[int(choice)].sendall(msg.encode())
    else:
        print("Client not found")

for conn in clients.values():
    conn.close()
server.close()

# Client Code
import socket
client = socket.create_connection(("127.0.0.1", 5012))
print("Connected to server")
while True:
    data = client.recv(1024)
    if not data:
        break
    print("Message from server:", data.decode())
client.close()
```[cite: 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 14, 15]
