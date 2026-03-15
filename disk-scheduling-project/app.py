from flask import Flask, render_template, request, jsonify
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

def calculate_movement(sequence):
    movement = 0
    for i in range(len(sequence)-1):
        movement += abs(sequence[i+1] - sequence[i])
    return movement


def scan(requests, head):
    requests.sort()
    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]
    sequence = [head] + right + left[::-1]
    return sequence


def cscan(requests, head):
    requests.sort()
    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]
    sequence = [head] + right + left
    return sequence


def look(requests, head):
    requests.sort()
    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]
    sequence = [head] + right + left[::-1]
    return sequence


def clook(requests, head):
    requests.sort()
    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]
    sequence = [head] + right + left
    return sequence


def generate_graph(sequence):
    plt.figure()
    plt.plot(sequence, marker='o')
    plt.xlabel("Request Order")
    plt.ylabel("Track Number")
    plt.title("Disk Head Movement")

    img = io.BytesIO()
    plt.savefig(img, format='png')
    img.seek(0)

    graph_url = base64.b64encode(img.getvalue()).decode()
    plt.close()

    return graph_url


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/simulate', methods=['POST'])
def simulate():

    data = request.get_json()

    requests = list(map(int, data['requests'].split(',')))
    head = int(data['head'])
    algorithm = data['algorithm']

    if algorithm == "scan":
        sequence = scan(requests, head)

    elif algorithm == "cscan":
        sequence = cscan(requests, head)

    elif algorithm == "look":
        sequence = look(requests, head)

    elif algorithm == "clook":
        sequence = clook(requests, head)

    movement = calculate_movement(sequence)
    graph = generate_graph(sequence)

    return jsonify({
        "sequence": sequence,
        "movement": movement,
        "graph": graph
    })


if __name__ == "__main__":
    app.run(debug=True)