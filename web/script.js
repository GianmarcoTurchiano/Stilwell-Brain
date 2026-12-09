const canvas = document.getElementById("drawCanvas");
const ctx = canvas.getContext("2d");
const statusEl = document.getElementById("status");
const outputEl = document.getElementById("output");
const runBtn = document.getElementById("runBtn");
const clearBtn = document.getElementById("clearBtn");

python_script = `
import sys
if "/brain" not in sys.path:
    sys.path.insert(0, "/brain")

import base64
import io
import json
from PIL import Image
from inference import preprocess_image, infer

def run_on_data_url(data_url: str) -> str:
    _, b64_data = data_url.split(",", 1)
    raw_bytes = base64.b64decode(b64_data)
    img = Image.open(io.BytesIO(raw_bytes))
    processed = preprocess_image(img)
    result = infer(processed)
    return json.dumps(result, indent=2)
`

// Initialize white background so transparent/alpha handling is predictable
function clearCanvas() {
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.strokeStyle = "#000000";
    ctx.lineWidth = 18;
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
}
clearCanvas();

let drawing = false;
function getPos(e) {
    const rect = canvas.getBoundingClientRect();
    const clientX = e.touches ? e.touches[0].clientX : e.clientX;
    const clientY = e.touches ? e.touches[0].clientY : e.clientY;
    return { x: clientX - rect.left, y: clientY - rect.top };
}

canvas.addEventListener("pointerdown", (e) => {
    drawing = true;
    const { x, y } = getPos(e);
    ctx.beginPath();
    ctx.moveTo(x, y);
});
canvas.addEventListener("pointermove", (e) => {
    if (!drawing) return;
    const { x, y } = getPos(e);
    ctx.lineTo(x, y);
    ctx.stroke();
});
window.addEventListener("pointerup", () => { drawing = false; });
clearBtn.addEventListener("click", clearCanvas);

let pyodideReady = null;

async function initPyodide() {
    const pyodide = await loadPyodide();
    await pyodide.loadPackage(["numpy", "pillow"]);

    const baseBrainUrl = "../brain";
    const filesToLoad = [
        { url: `${baseBrainUrl}/inference.py`, path: "/brain/inference.py" },
        { url: `${baseBrainUrl}/layers/retina.py`, path: "/brain/layers/retina.py" },
        { url: `${baseBrainUrl}/layers/v1.py`, path: "/brain/layers/v1.py" },
        { url: `${baseBrainUrl}/layers/v2.py`, path: "/brain/layers/v2.py" },
        { url: `${baseBrainUrl}/layers/v3.py`, path: "/brain/layers/v3.py" },
        { url: `${baseBrainUrl}/layers/it.py`, path: "/brain/layers/it.py" },
    ];

    pyodide.FS.mkdirTree("/brain/layers");

    for (const file of filesToLoad) {
        const res = await fetch(file.url);
        if (!res.ok) {
            if (file.optional) continue;
            throw new Error(`Failed to fetch ${file.url} (${res.status})`);
        }
        const code = await res.text();
        pyodide.FS.writeFile(file.path, code);
    }

    await pyodide.runPythonAsync(python_script);

    statusEl.textContent = "Draw on the canvas and click Run Inference.";
    runBtn.disabled = false;
    return pyodide;
}

pyodideReady = initPyodide().catch((err) => {
    statusEl.textContent = `Error: ${err.message}`;
    console.error(err);
});

runBtn.addEventListener("click", async () => {
    const pyodide = await pyodideReady;
    runBtn.disabled = true;

    try {
        const dataUrl = canvas.toDataURL("image/png");
        pyodide.globals.set("canvas_data_url", dataUrl);
        const jsonOutput = await pyodide.runPythonAsync("run_on_data_url(canvas_data_url)");
        outputEl.textContent = jsonOutput;
    }
    catch(err) {
        outputEl.textContent = String(err);
        statusEl.textContent = "Inference failed.";
    }
    finally {
        runBtn.disabled = false;
    }
});