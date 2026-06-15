import socket
import threading
import time

HOST = "127.0.0.1"
PORT = 9000

NUM_REQUESTS = 200
NUM_THREADS = 20

results = []


def send_request():
    start = time.time()

    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((HOST, PORT))

        request = "GET / HTTP/1.1\r\nHost: localhost\r\n\r\n"
        client.send(request.encode())

        response = client.recv(1024)
        client.close()

        end = time.time()
        results.append(end - start)

    except:
        pass


def worker():
    while True:
        if len(results) >= NUM_REQUESTS:
            break
        send_request()


threads = []

start_time = time.time()

for i in range(NUM_THREADS):
    t = threading.Thread(target=worker)
    t.start()
    threads.append(t)

for t in threads:
    t.join()

end_time = time.time()

# 📊 METRICS
total_time = end_time - start_time
avg_latency = sum(results) / len(results)
rps = len(results) / total_time

print("\n===== LOAD TEST RESULTS =====")
print("Total Requests:", len(results))
print("Total Time:", round(total_time, 2), "sec")
print("Requests/sec:", round(rps, 2))
print("Avg Latency:", round(avg_latency * 1000, 2), "ms")