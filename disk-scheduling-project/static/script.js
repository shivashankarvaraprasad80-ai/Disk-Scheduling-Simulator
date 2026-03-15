function runSimulation(){

let requests = document.getElementById("requests").value;
let head = document.getElementById("head").value;
let algorithm = document.getElementById("algorithm").value;

fetch("/simulate", {
method: "POST",
headers: {
"Content-Type": "application/json"
},
body: JSON.stringify({
requests: requests,
head: head,
algorithm: algorithm
})
})

.then(response => response.json())

.then(data => {

document.getElementById("sequence").innerText =
"Seek Sequence: " + data.sequence;

document.getElementById("movement").innerText =
"Total Head Movement: " + data.movement;

document.getElementById("graph").src =
"data:image/png;base64," + data.graph;

});

}