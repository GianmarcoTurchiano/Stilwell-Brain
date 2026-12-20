function _render_overlay(state, overlay_canvas)
{
    const retina_state = state?.retina;

    if (!retina_state) {
        return
    }

    const overlay_ctx = overlay_canvas.getContext('2d');

    const n_rows = retina_state.length;
    const n_cols = retina_state[0].length;

    const cell_width = overlay_canvas.width / n_cols;
    const cell_height = overlay_canvas.height / n_rows;

    overlay_ctx.clearRect(0, 0, overlay_canvas.width, overlay_canvas.height);

    overlay_ctx.lineWidth = 1;
    overlay_ctx.strokeStyle = 'rgba(0, 0, 0, 0.2)';
    overlay_ctx.fillStyle = getComputedStyle(document.documentElement).getPropertyValue('--activation-color').trim();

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

function clear_canvas(canvas)
{
    const ctx = canvas.getContext('2d');
    ctx.fillRect(0, 0, canvas.width, canvas.height);
}

function get_position(e, canvas)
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

async function create_samples_buttons(samples_dir, retina_canvas, overlay_canvas, canvas_spinner, predictions_list, clear_button, samples_buttons, brain_module)
{
    const retina_ctx = retina_canvas.getContext('2d');
    const manifest_file_path = samples_dir + 'manifest.json'

    const response = await fetch(manifest_file_path);

    if (!response.ok) {
        throw new Error(`Failed to fetch ${manifest_file_path} (${response.status})`);
    }

    const digits = await response.json();
    const image = new Image();

    image.addEventListener('load',() => {
        clear_canvas(retina_canvas);
        retina_ctx.drawImage(image, 0, 0, retina_canvas.width, retina_canvas.height);
        render_canvas_classification_outputs(brain_module, retina_canvas, overlay_canvas, predictions_list);
        canvas_buttons_set_disabled(false, clear_button, samples_buttons);
        retina_canvas.classList.toggle('disabled', false);
        canvas_spinner.hidden = true;
    });

    for (const digit of digits) {
        const button = document.createElement('button');
        button.textContent = digit;

        button.addEventListener('click', () => {
            canvas_buttons_set_disabled(true, clear_button, samples_buttons);
            retina_canvas.classList.toggle('disabled', true);
            canvas_spinner.hidden = false;
            image.src = samples_dir + digit + '.png';
        });
        
        samples_buttons.append(button);
    }
}

async function load_brain_module(zip_file_path)
{
    const pyodide = await loadPyodide();
    await pyodide.loadPackage(['numpy', 'pillow']);

    const response = await fetch(zip_file_path);
    if (!response.ok) {
        throw new Error(`Failed to fetch ${zip_file_path} (${response.status})`);
    }

    data = await response.arrayBuffer()
    pyodide.unpackArchive(data, 'zip');

    return pyodide.pyimport('inference');
}

function _render_predictions(state, predictions_list)
{
    predictions_list.innerHTML = ''
    const predictions = state?.predictions

    if (!predictions) {
        return
    }

    if (predictions.length == 0)
    {
        const item = document.createElement('li');
        item.textContent = 'No predictions.'
        predictions_list.append(item)
    }

    for (const prediction of predictions) {
        const item = document.createElement('li');
        item.textContent = prediction
        predictions_list.append(item)
    }
}

function _render_activations(state)
{
    const activations = state.activations;

    for (const key in activations)
    {
        const element = document.getElementById(key);

        if (!element) {
            continue;
        }

        element.innerHTML = '';

        let grid = activations[key];

        if (!Array.isArray(grid[0])) {
            grid = [grid];
        }

        const columns = grid[0].length;

        const container = document.createElement('div');
        container.classList.add('activation-grid');
        container.style.setProperty('--columns', columns);

        for (let y = 0; y < grid.length; y++)
        {
            for (let x = 0; x < columns; x++)
            {
                const cell = document.createElement('div');
                cell.classList.add('activation-cell');

                if (grid[y][x]) {
                    cell.classList.add('active');
                }

                container.appendChild(cell);
            }
        }

        element.appendChild(container);
    }
}

function _classify_canvas(brain_module, canvas)
{
    const data = canvas.toDataURL('image/png');
    const output = brain_module.web_inference(data);
    return JSON.parse(output);
}

function render_canvas_classification_outputs(brain_module, retina_canvas, overlay_canvas, predictions_list)
{
    const state = _classify_canvas(brain_module, retina_canvas);
    _render_overlay(state, overlay_canvas);
    _render_predictions(state, predictions_list);
    _render_activations(state);
}

function canvas_buttons_set_disabled(bool, clear_button, samples_buttons)
{
    clear_button.disabled = bool;

    for(const sample_button of samples_buttons.children)
    {
        sample_button.disabled = bool;
    }
}

addEventListener('load', async () => {
    let drawing = false;

    const clear_button = document.getElementById('clearBtn');
    const samples_buttons = document.getElementById('samplesButtons');
    const predictions_list = document.getElementById('predictionsList');
    const canvas_spinner = document.getElementById('canvasSpinner');
    const loader = document.getElementById('loader');

    const retina_canvas = document.getElementById('retinaCanvas');
    const retina_ctx = retina_canvas.getContext('2d');
    retina_ctx.fillStyle = '#ffffff';
    retina_ctx.strokeStyle = '#000000';
    retina_ctx.lineWidth = 10;
    retina_ctx.lineCap = 'round';
    retina_ctx.lineJoin = 'round';

    const overlay_canvas = document.getElementById('overlayCanvas');
    overlay_canvas.width = retina_canvas.width;
    overlay_canvas.height = retina_canvas.height;

    const zip_file_path = './brain.zip';
    const brain_module = await load_brain_module(zip_file_path);

    const samples_dir = './samples/'
    await create_samples_buttons(samples_dir, retina_canvas, overlay_canvas, canvas_spinner, predictions_list, clear_button, samples_buttons, brain_module);

    clear_button.addEventListener('click', () => {
        clear_canvas(retina_canvas);
        render_canvas_classification_outputs(brain_module, retina_canvas, overlay_canvas, predictions_list);
    });

    retina_canvas.addEventListener('pointerdown', (e) => {
        drawing = true;
        const { x, y } = get_position(e, retina_canvas);
        retina_ctx.beginPath();
        retina_ctx.moveTo(x, y);
    });

    retina_canvas.addEventListener('pointermove', (e) => {
        if (!drawing) {
            return;
        }
        
        const { x, y } = get_position(e, retina_canvas);
        retina_ctx.lineTo(x, y);
        retina_ctx.stroke();
        render_canvas_classification_outputs(brain_module, retina_canvas, overlay_canvas, predictions_list);
    });

    window.addEventListener('pointerup', () => {
        if (drawing)
        {
            drawing = false;
        }
    });

    render_canvas_classification_outputs(brain_module, retina_canvas, overlay_canvas, predictions_list);

    loader.remove();
});