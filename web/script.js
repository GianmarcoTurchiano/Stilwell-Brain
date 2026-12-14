const canvas = document.getElementById("drawCanvas");
const ctx = canvas.getContext("2d");
const status_element = document.getElementById("status");
const output_element = document.getElementById("output");
const clear_button = document.getElementById("clearBtn");
const samples_element = document.getElementById("samples");
let brain;

const samples_dir = "./samples/"

function clear_canvas()
{
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.strokeStyle = "#000000";
    ctx.lineWidth = 10;
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
}

function load_sample(digit_file)
{
    const image = new Image();
    image.onload = () => {
        clear_canvas();
        ctx.drawImage(image, 0, 0, canvas.width, canvas.height);
        infer();
    };
    image.src = samples_dir + digit_file + '.png';
}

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

clear_button.addEventListener("click", () => {
    clear_canvas();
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

function infer()
{
    try {
        data = canvas.toDataURL("image/png")
        output_element.textContent = brain.web_inference(data);
    }
    catch(error) {
        output_element.textContent = String(error);
    }
}

addEventListener("load", async () => {
    clear_button.disabled = true;

    const response = await fetch(samples_dir + "manifest.json");

    if (response.ok) {
        const digits = await response.json();

        for (const digit of digits) {
            const button = document.createElement("button");
            button.textContent = digit;
            button.disabled = true;

            button.addEventListener("click", () => {
                load_sample(digit);
            });
            
            samples_element.append(button);
        }
    }

    clear_canvas();

    try {
        brain = await load_brain();
    }
    catch (error) {
        output_element.textContent = `Failed to load: ${error}`;
        return;
    }

    infer();
    clear_button.disabled = false;

    for(const sample_button of samples_element.children)
    {
        sample_button.disabled = false;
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

    window.addEventListener("pointerup", () => {
        if (drawing)
        {
            infer()
            drawing = false;
        }
    });
})