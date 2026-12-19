const retina_canvas = document.getElementById("retinaCanvas");
const retina_ctx = retina_canvas.getContext("2d");
const status_element = document.getElementById("status");
const clear_button = document.getElementById("clearBtn");
const samples_element = document.getElementById("samples");
const predictions_list = document.getElementById("predictionsList");
let brain;

const samples_dir = "./samples/"

const overlay_canvas = document.getElementById("overlayCanvas");
overlay_canvas.width = retina_canvas.width;
overlay_canvas.height = retina_canvas.height;
const overlay_ctx = overlay_canvas.getContext("2d");

function render_overlay(state)
{
    const retina_state = state?.retina;

    if (!retina_state) {
        return
    }

    const n_rows = retina_state.length;
    const n_cols = retina_state[0].length;

    const cell_width = overlay_canvas.width / n_cols;
    const cell_height = overlay_canvas.height / n_rows;

    overlay_ctx.clearRect(0, 0, overlay_canvas.width, overlay_canvas.height);

    overlay_ctx.lineWidth = 1;
    overlay_ctx.strokeStyle = "rgba(0, 0, 0, 0.2)";
    overlay_ctx.fillStyle = getComputedStyle(document.documentElement).getPropertyValue("--activation-color").trim();

    for (let y = 0; y < n_rows; y++) {
        for (let x = 0; x < n_cols; x++) {
            const px = x * cell_width;
            const py = y * cell_height;

            if (retina_state[y][x]) {
                overlay_ctx.fillRect(px, py, cell_width, cell_height);
            }

            overlay_ctx.strokeRect(px, py, cell_width, cell_height);
        }
    }
}

function clear_retina()
{
    retina_ctx.fillStyle = "#ffffff";
    retina_ctx.fillRect(0, 0, retina_canvas.width, retina_canvas.height);
    retina_ctx.strokeStyle = "#000000";
    retina_ctx.lineWidth = 10;
    retina_ctx.lineCap = "round";
    retina_ctx.lineJoin = "round";
}

let drawing = false;

function get_position(e)
{
    const bounds = retina_canvas.getBoundingClientRect();
    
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

clear_button.addEventListener("click", () => {
    clear_retina();
    infer();
});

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

    const brain = pyodide.pyimport("inference");
    return brain;
}

function render_preditions(state)
{
    predictions_list.innerHTML = ""
    const predictions = state?.predictions

    if (!predictions) {
        return
    }

    if (predictions.length == 0)
    {
        const item = document.createElement("li");
        item.textContent = "No predictions."
        predictions_list.append(item)
    }

    for (const prediction of predictions) {
        const item = document.createElement("li");
        item.textContent = prediction
        predictions_list.append(item)
    }
}

function render_activations(state)
{
    const activations = state.activations;

    for (const key in activations)
    {
        const element = document.getElementById(key);

        if (!element) {
            continue;
        }

        element.innerHTML = "";

        let grid = activations[key];

        if (!Array.isArray(grid[0])) {
            grid = [grid];
        }

        const columns = grid[0].length;

        const container = document.createElement("div");
        container.classList.add("activation-grid");
        container.style.setProperty("--columns", columns);

        for (let y = 0; y < grid.length; y++)
        {
            for (let x = 0; x < columns; x++)
            {
                const cell = document.createElement("div");
                cell.classList.add("activation-cell");

                if (grid[y][x]) {
                    cell.classList.add("active");
                }

                container.appendChild(cell);
            }
        }

        element.appendChild(container);
    }
}

function infer()
{
    try {
        const data = retina_canvas.toDataURL("image/png")
        const output = brain.web_inference(data)
        const state = JSON.parse(output);
        render_overlay(state)
        render_preditions(state)
        render_activations(state)
    }
    catch(error) {
        console.log(error)
    }
}

function canvas_buttons_set_disabled(bool)
{
    clear_button.disabled = bool;

    for(const sample_button of samples_element.children)
    {
        sample_button.disabled = bool;
    }
}


addEventListener("load", async () => {
    clear_button.disabled = true;

    const response = await fetch(samples_dir + "manifest.json");

    if (response.ok) {
        const digits = await response.json();

        const image = new Image();

        image.addEventListener("load",() => {
            clear_retina();
            retina_ctx.drawImage(image, 0, 0, retina_canvas.width, retina_canvas.height);
            infer();
            canvas_buttons_set_disabled(false)
        });

        for (const digit of digits) {
            const button = document.createElement("button");
            button.textContent = digit;
            button.disabled = true;

            button.addEventListener("click", () => {
                canvas_buttons_set_disabled(true)
                image.src = samples_dir + digit + '.png';
            });
            
            samples_element.append(button);
        }
    }

    clear_retina();

    brain = await load_brain();

    infer();

    canvas_buttons_set_disabled(false)

    retina_canvas.addEventListener("pointerdown", (e) => {
        drawing = true;
        const { x, y } = get_position(e);
        retina_ctx.beginPath();
        retina_ctx.moveTo(x, y);
    });

    retina_canvas.addEventListener("pointermove", (e) => {
        if (!drawing) {
            return;
        }
        
        const { x, y } = get_position(e);
        retina_ctx.lineTo(x, y);
        retina_ctx.stroke();
        infer();
    });

    window.addEventListener("pointerup", () => {
        if (drawing)
        {
            drawing = false;
        }
    });

    const loader = document.getElementById("loader");
    
    if (loader) {
        loader.remove();
    }
});