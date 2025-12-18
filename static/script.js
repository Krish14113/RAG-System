const chat = document.getElementById("chat");
const input = document.getElementById("question");

/* -----------------------------
   Chat Bubble Renderer
------------------------------ */
function addBubble(text, cls, sources = []) {
  const div = document.createElement("div");
  div.className = `bubble ${cls}`;
  div.innerText = text;

  if (sources.length) {
    const src = document.createElement("div");
    src.className = "sources";
    src.innerText = "Sources: " + sources.join(", ");
    div.appendChild(src);
  }

  chat.appendChild(div);
  chat.scrollTop = chat.scrollHeight;
}

/* -----------------------------
   Upload Multiple Files
------------------------------ */
async function upload() {
  const files = document.getElementById("file").files;

  if (!files.length) {
    alert("Select at least one file");
    return;
  }

  const form = new FormData();
  for (let file of files) {
    form.append("files", file); // must match backend
  }

  const res = await fetch("/upload", {
    method: "POST",
    body: form
  });

  const data = await res.json();
  alert(data.message || data.error);
}

/* -----------------------------
   Ask Question
------------------------------ */
async function ask() {
  const q = input.value.trim();
  if (!q) return;

  addBubble(q, "user");
  input.value = "";

  const res = await fetch(`/ask?q=${encodeURIComponent(q)}`);
  const data = await res.json();

  addBubble(data.answer, "bot", data.sources || []);
}

/* -----------------------------
   ENTER to Send | SHIFT+ENTER New Line
------------------------------ */
input.addEventListener("keydown", function (e) {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault(); // prevent newline
    ask();
  }
});
