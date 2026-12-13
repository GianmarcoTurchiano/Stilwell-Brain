const canvas = document.getElementById("drawCanvas");
const ctx = canvas.getContext("2d");
const status_element = document.getElementById("status");
const output_element = document.getElementById("output");
const run_button = document.getElementById("runBtn");
const clear_button = document.getElementById("clearBtn");

function clear_canvas()
{
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.strokeStyle = "#000000";
    ctx.lineWidth = 18;
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
}

clear_canvas();

let drawing = false;

function get_position(e)
{
    const bounds = canvas.getBoundingClientRect();
    
    let client_x;
    let client_y;

    if (e.touches) {
        client_x = e.touches[0].clientX
        client_y = e.touches[0].clientY
    }
    else {
        client_x = e.clientX;
        client_y = e.clientY;
    }
       
    return {
        x: client_x - bounds.left,
        y: client_y - bounds.top
    };
}

canvas.addEventListener("pointerdown", (e) => {
    drawing = true;
    const { x, y } = get_position(e);
    ctx.beginPath();
    ctx.moveTo(x, y);
});

canvas.addEventListener("pointermove", (e) => {
    if (!drawing) {
        return;
    }
    
    const { x, y } = get_position(e);
    ctx.lineTo(x, y);
    ctx.stroke();
});

window.addEventListener("pointerup", () => { drawing = false; });
clear_button.addEventListener("click", clear_canvas);

async function load_brain()
{
    const pyodide = await loadPyodide();
    await pyodide.loadPackage(["numpy", "pillow"]);

    const response = await fetch("./brain.zip");
    if (!response.ok) {
        throw new Error(`Failed to fetch brain.zip (${response.status})`);
    }

    data = await response.arrayBuffer()
    pyodide.unpackArchive(data, "zip");

    const inference = pyodide.pyimport("inference");
    status_element.textContent = "";
    run_button.disabled = false;
    return inference;
}

const brain_ready = load_brain().catch((err) => {
    status_element.textContent = `Error: ${err.message}`;
    console.error(err);
});

run_button.addEventListener("click", async () => {
    const bridge = await brain_ready;
    run_button.disabled = true;

    try {
        data = canvas.toDataURL("image/png")
        output_element.textContent = bridge.web_inference(data);
    }
    catch (err) {
        output_element.textContent = String(err);
        status_element.textContent = "Inference failed.";
    }
    finally {
        run_button.disabled = false;
    }
});