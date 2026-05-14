// Lógica del Frontend para BOT SAP FB02 - Rediseño Profesional

let archivoSeleccionado = null;
let registrosValidados = null;
let registrosParaEjecutar = [];
let sapDisponible = false;

// Elementos del DOM
const uploadZone = document.getElementById('uploadZone');
const fileInput = document.getElementById('fileInput');
const fileInfo = document.getElementById('fileInfo');
const fileName = document.getElementById('fileName');
const fileSize = document.getElementById('fileSize');
const btnValidar = document.getElementById('btnValidar');
const btnEjecutar = document.getElementById('btnEjecutar');
const btnCheckSap = document.getElementById('btnCheckSap');
const btnReiniciar = document.getElementById('btnReiniciar');
const validationResult = document.getElementById('validationResult');
const validationAlert = document.getElementById('validationAlert');
const resultsCard = document.getElementById('resultsCard');
const executionSpinner = document.getElementById('executionSpinner');
const execSection = document.getElementById('execSection');
const sapStatus = document.getElementById('sapStatus');
const sapDot = document.getElementById('sapDot');
const sapTrafficText = document.getElementById('sapTrafficText');
const executionText = document.getElementById('executionText');
const executionCounter = document.getElementById('executionCounter');
const executionProgressFill = document.getElementById('executionProgressFill');

async function fetchJsonSafe(url, options = {}) {
    const response = await fetch(url, options);
    const contentType = (response.headers.get('content-type') || '').toLowerCase();
    const raw = await response.text();

    let data = null;

    if (contentType.includes('application/json')) {
        try {
            data = JSON.parse(raw);
        } catch (error) {
            throw new Error(`Respuesta JSON inválida desde ${url}.`);
        }
    } else {
        try {
            data = JSON.parse(raw);
        } catch (error) {
            const sugerencia = response.status === 404
                ? 'Endpoint no encontrado. Reinicia Flask para cargar los cambios recientes.'
                : 'El servidor devolvió HTML en lugar de JSON.';
            throw new Error(`${sugerencia} (HTTP ${response.status})`);
        }
    }

    return { response, data };
}

// ===== Carga de Archivo =====
uploadZone.addEventListener('click', () => fileInput.click());

uploadZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadZone.classList.add('dragover');
});

uploadZone.addEventListener('dragleave', () => {
    uploadZone.classList.remove('dragover');
});

uploadZone.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadZone.classList.remove('dragover');
    if (e.dataTransfer.files.length > 0) {
        fileInput.files = e.dataTransfer.files;
        handleFileSelect();
    }
});

fileInput.addEventListener('change', handleFileSelect);

function handleFileSelect() {
    const file = fileInput.files[0];
    if (file) {
        archivoSeleccionado = file;
        fileName.textContent = file.name;
        fileSize.textContent = `${(file.size / 1024).toFixed(2)} KB`;
        fileInfo.style.display = 'block';
        btnValidar.disabled = false;
        validationResult.style.display = 'none';
        resultsCard.style.display = 'none';
        execSection.style.display = 'none';
        sapDisponible = false;
        sapStatus.style.display = 'none';
        actualizarSemaforoSap('unknown', 'SAP: Sin verificar');
    }
}

// ===== Validación =====
btnValidar.addEventListener('click', async () => {
    if (!archivoSeleccionado) {
        mostrarAlerta('error', 'Selecciona un archivo primero.');
        return;
    }

    btnValidar.disabled = true;
    btnValidar.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Validando...';

    try {
        const formData = new FormData();
        formData.append('archivo', archivoSeleccionado);

        const { data } = await fetchJsonSafe('/api/validar', {
            method: 'POST',
            body: formData
        });

        if (data.ok) {
            mostrarAlerta('success', `✓ Validación exitosa: ${data.cantidad} registro(s) válido(s)`);
            registrosValidados = data.cantidad;
            registrosParaEjecutar = data.registros || [];
            btnEjecutar.disabled = true;
            execSection.style.display = 'block';
            sapDisponible = false;
            sapStatus.className = 'alert-custom info mt-3';
            sapStatus.innerHTML = '<strong>ℹ SAP pendiente:</strong> verifica conexión una vez o ejecuta para validar automáticamente.';
            sapStatus.style.display = 'block';
            actualizarSemaforoSap('unknown', 'SAP: Pendiente de validar');
        } else {
            mostrarAlerta('error', `✗ Validación fallida: ${data.error}`);
            btnEjecutar.disabled = true;
            registrosParaEjecutar = [];
            sapDisponible = false;
            sapStatus.style.display = 'none';
            execSection.style.display = 'none';
        }

        validationResult.style.display = 'block';
    } catch (error) {
        mostrarAlerta('error', `✗ Error: ${error.message}`);
        validationResult.style.display = 'block';
    } finally {
        btnValidar.disabled = false;
        btnValidar.innerHTML = '<i class="fas fa-check-circle me-2"></i>Validar Archivo';
    }
});

// ===== Ejecución =====
btnEjecutar.addEventListener('click', async () => {
    if (!archivoSeleccionado || registrosValidados === null || registrosParaEjecutar.length === 0) {
        mostrarAlerta('error', 'Primero valida el archivo.');
        return;
    }

    const sapOk = await verificarEstadoSap(true);
    if (!sapOk) {
        mostrarAlerta('error', 'No hay conexión SAP activa. Verifica SAP GUI y vuelve a intentar.');
        return;
    }

    const confirmacion = confirm(
        `Se van a procesar ${registrosValidados} documento(s) en SAP.\n\n` +
        `⚠️ Asegúrate de que:\n` +
        `- SAP GUI esté abierto\n` +
        `- Tengas sesión activa en FB02\n` +
        `- No muevas el mouse durante la ejecución\n\n` +
        `¿Deseas continuar?`
    );

    if (!confirmacion) return;

    try {
        btnEjecutar.disabled = true;
        btnCheckSap.disabled = true;
        executionSpinner.style.display = 'block';
        executionText.textContent = 'Iniciando ejecución en SAP...';
        executionCounter.textContent = `Procesados 0 de ${registrosParaEjecutar.length}`;
        executionProgressFill.style.animation = 'none';
        executionProgressFill.style.width = '0%';

        const { data: startData } = await fetchJsonSafe('/api/ejecutar', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                registros: registrosParaEjecutar
            })
        });

        if (!startData.ok || !startData.job_id) {
            throw new Error(startData.error || 'No se pudo iniciar la ejecución.');
        }

        const finalData = await esperarResultadoJob(startData.job_id);
        mostrarResultados(finalData.resultados, finalData.resumen);
    } catch (error) {
        mostrarAlerta('error', `Error durante la ejecución: ${error.message}`);
    } finally {
        btnEjecutar.disabled = false;
        btnCheckSap.disabled = false;
        executionSpinner.style.display = 'none';
    }
});

async function esperarResultadoJob(jobId) {
    while (true) {
        const { response, data } = await fetchJsonSafe(`/api/ejecutar/estado/${jobId}`, {
            method: 'GET'
        });

        if (!response.ok) {
            throw new Error(data.error || 'Error consultando el estado de ejecución.');
        }

        const procesados = data.processed || 0;
        const total = data.total || registrosParaEjecutar.length;
        const porcentaje = Number.isFinite(data.progress_pct) ? data.progress_pct : 0;
        const actual = data.current_document ? ` | Doc actual: ${data.current_document}` : '';

        executionText.textContent = 'Procesando documentos en SAP...';
        executionCounter.textContent = `Procesados ${procesados} de ${total}${actual}`;
        executionProgressFill.style.width = `${Math.max(0, Math.min(100, porcentaje))}%`;

        if (data.status === 'done') {
            executionCounter.textContent = `Procesados ${total} de ${total}`;
            executionProgressFill.style.width = '100%';
            return data;
        }

        await new Promise((resolve) => setTimeout(resolve, 900));
    }
}

// ===== Mostrar Resultados =====
function mostrarResultados(resultados, resumen) {
    resultsCard.style.display = 'block';

    // Actualizar resumen
    document.getElementById('countSuccess').textContent = resumen.success;
    document.getElementById('countError').textContent = resumen.sap_error;
    document.getElementById('countSkip').textContent = resumen.skip;
    document.getElementById('countTotal').textContent = resumen.total;

    // Calcular tasa de éxito
    const tasa = resumen.total > 0 ? ((resumen.success / resumen.total) * 100).toFixed(0) : 0;
    document.getElementById('successRate').textContent = `${tasa}%`;
    document.getElementById('progressFill').style.width = `${tasa}%`;

    // Llenar tabla de todos los resultados
    const tbodyResultados = document.getElementById('tbodyResultados');
    tbodyResultados.innerHTML = '';

    resultados.forEach(r => {
        const fila = document.createElement('tr');
        let clase = '';
        
        if (r.estado === 'SUCCESS') {
            clase = 'success-row';
        } else if (r.estado === 'SAP_ERROR') {
            clase = 'error-row';
        } else {
            clase = 'skip-row';
        }

        fila.className = clase;
        fila.innerHTML = `
            <td>${r.documento}</td>
            <td>${r.sociedad}</td>
            <td>${r.ejercicio}</td>
            <td>${getEstadoBadge(r.estado)}</td>
            <td><small>${r.detalle.substring(0, 60)}${r.detalle.length > 60 ? '...' : ''}</small></td>
        `;
        tbodyResultados.appendChild(fila);
    });

    // Llenar tab de errores y omisiones
    const erroresContainer = document.getElementById('erroresContainer');
    const problemasResultados = resultados.filter(r => r.estado !== 'SUCCESS');

    if (problemasResultados.length === 0) {
        erroresContainer.innerHTML = '<div class="alert-custom success"><strong>✓ Éxito Total</strong><br>¡Todos los documentos se procesaron correctamente!</div>';
    } else {
        erroresContainer.innerHTML = '';
        problemasResultados.forEach(r => {
            const detalle = document.createElement('div');
            detalle.className = 'error-item';
            detalle.innerHTML = `
                <strong>${r.documento}</strong> | ${r.sociedad} | ${r.ejercicio}
                <br><small class="mt-2" style="display: block;"><strong>${r.estado}</strong></small>
                <small>${r.detalle}</small>
            `;
            erroresContainer.appendChild(detalle);
        });
    }

    // Configurar tabs
    setupTabs();

    // Desplazar a resultados
    resultsCard.scrollIntoView({ behavior: 'smooth' });
}

// ===== Helpers =====
function getEstadoBadge(estado) {
    if (estado === 'SUCCESS') {
        return '<span style="background-color: #28A745; color: white; padding: 4px 8px; border-radius: 4px; font-size: 0.85rem; font-weight: bold;">✓ EXITOSO</span>';
    } else if (estado === 'SAP_ERROR') {
        return '<span style="background-color: #DC3545; color: white; padding: 4px 8px; border-radius: 4px; font-size: 0.85rem; font-weight: bold;">✗ ERROR</span>';
    } else {
        return '<span style="background-color: #FFC107; color: #000; padding: 4px 8px; border-radius: 4px; font-size: 0.85rem; font-weight: bold;">⊘ OMITIDO</span>';
    }
}

function mostrarAlerta(tipo, mensaje) {
    validationAlert.className = `alert-custom ${tipo}`;
    validationAlert.innerHTML = mensaje;
    validationResult.style.display = 'block';
}

function actualizarSemaforoSap(estado, texto) {
    if (!sapDot || !sapTrafficText) {
        return;
    }

    sapDot.classList.remove('ok', 'error', 'unknown');

    if (estado === 'ok') {
        sapDot.classList.add('ok');
    } else if (estado === 'error') {
        sapDot.classList.add('error');
    } else {
        sapDot.classList.add('unknown');
    }

    sapTrafficText.textContent = texto;
}

// ===== Tabs =====
function setupTabs() {
    const tabLinks = document.querySelectorAll('.tab-link');
    const tabPanes = document.querySelectorAll('.tab-pane');

    tabLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const tabName = link.getAttribute('data-tab');

            // Desactivar todos los tabs
            tabLinks.forEach(l => l.classList.remove('active'));
            tabPanes.forEach(p => p.style.display = 'none');

            // Activar tab seleccionado
            link.classList.add('active');
            const activeTab = document.querySelector(`#tab${tabName.charAt(0).toUpperCase() + tabName.slice(1)}`);
            if (activeTab) {
                activeTab.style.display = 'block';
            }
        });
    });
}

// ===== Reiniciar =====
btnReiniciar.addEventListener('click', () => {
    location.reload();
});

btnCheckSap.addEventListener('click', () => {
    verificarEstadoSap(true);
});

async function verificarEstadoSap(mostrarMensaje = false) {
    btnCheckSap.disabled = true;
    btnCheckSap.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Verificando SAP...';

    try {
        const { data } = await fetchJsonSafe('/api/health/sap', {
            method: 'GET'
        });

        if (data.ok) {
            sapDisponible = true;
            btnEjecutar.disabled = false;
            sapStatus.className = 'alert-custom success mt-3';
            sapStatus.innerHTML = '<strong>✓ SAP conectado:</strong> ' + data.mensaje;
            sapStatus.style.display = 'block';
            actualizarSemaforoSap('ok', 'SAP: Conectado');
            if (mostrarMensaje) {
                mostrarAlerta('success', 'SAP listo para ejecutar.');
            }
            return true;
        }

        sapDisponible = false;
        btnEjecutar.disabled = true;
        sapStatus.className = 'alert-custom error mt-3';
        sapStatus.innerHTML = '<strong>✗ SAP no disponible:</strong> ' + (data.error || 'No se pudo validar conexión SAP.');
        sapStatus.style.display = 'block';
        actualizarSemaforoSap('error', 'SAP: No disponible');
        return false;
    } catch (error) {
        sapDisponible = false;
        btnEjecutar.disabled = true;
        sapStatus.className = 'alert-custom error mt-3';
        sapStatus.innerHTML = '<strong>✗ Error al verificar SAP:</strong> ' + error.message;
        sapStatus.style.display = 'block';
        actualizarSemaforoSap('error', 'SAP: Error de verificación');
        return false;
    } finally {
        btnCheckSap.disabled = false;
        btnCheckSap.innerHTML = '<i class="fas fa-link"></i> Verificar conexión SAP';
    }
}

function programarVerificacionAutomaticaSap() {
    // Sin verificación periódica: la conexión SAP se valida manualmente o una sola vez al ejecutar.
}

programarVerificacionAutomaticaSap();
actualizarSemaforoSap('unknown', 'SAP: Sin verificar');

