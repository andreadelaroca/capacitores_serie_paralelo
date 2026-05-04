const form = document.querySelector("#circuit-form");
const elementsBody = document.querySelector("#elements-body");
const summaryCards = document.querySelector("#summary-cards");
const resultHead = document.querySelector("#result-head");
const resultBody = document.querySelector("#result-body");
const resultSummary = document.querySelector("#result-summary");
const formulaBox = document.querySelector("#formula-box");
const errorBox = document.querySelector("#error-box");
const batteryInput = document.querySelector("#battery");
const inputHelp = document.querySelector("#input-help");

const examples = {
    resistor: ["100", "220", "330"],
    capacitor: ["3553 pF", "10 uF", "2 nF"],
};

function selectedValue(name) {
    return document.querySelector(`input[name="${name}"]:checked`).value;
}

function formatNumber(value) {
    if (Math.abs(value) >= 1000 || (Math.abs(value) > 0 && Math.abs(value) < 0.001)) {
        return Number(value).toExponential(4);
    }
    return Number(value).toFixed(4).replace(/\.?0+$/, "");
}

function setError(message) {
    if (!message) {
        errorBox.classList.add("hidden");
        errorBox.textContent = "";
        return;
    }

    errorBox.textContent = message;
    errorBox.classList.remove("hidden");
}

function refreshChoiceCards() {
    document.querySelectorAll(".choice-card").forEach((card) => {
        const input = card.querySelector("input");
        card.classList.toggle("selected", input.checked);
    });
}

function rowLabel(index) {
    return selectedValue("tipo") === "resistor" ? `R${index}` : `C${index}`;
}

function addRow(value = "") {
    const row = document.createElement("tr");
    row.innerHTML = `
        <td class="px-3 py-3 text-slate-500"></td>
        <td class="px-3 py-3 font-semibold text-slate-700"></td>
        <td class="px-3 py-3">
            <input type="text" value="${value}" class="field-input element-value" placeholder="Ej: 2 K">
        </td>
        <td class="px-3 py-3">
            <button type="button" class="remove-row inline-flex h-9 w-9 items-center justify-center rounded-md border border-red-200 text-red-600 hover:bg-red-50" title="Eliminar">
                <i data-lucide="trash-2" class="h-4 w-4"></i>
            </button>
        </td>
    `;
    elementsBody.appendChild(row);
    updateRows();
}

function updateRows() {
    Array.from(elementsBody.children).forEach((row, index) => {
        row.children[0].textContent = index + 1;
        row.children[1].textContent = rowLabel(index + 1);
    });

    if (window.lucide) {
        window.lucide.createIcons();
    }
}

function resetRows(values) {
    elementsBody.innerHTML = "";
    values.forEach((value) => addRow(value));
}

function updateHelpAndFormulas() {
    const tipo = selectedValue("tipo");
    const conexion = selectedValue("conexion");

    inputHelp.textContent = tipo === "resistor"
        ? "Ejemplos: 2 K, 330, 5 M. Se calculan ohmios, amperios y voltios."
        : "Ejemplos: 3553 pF, 10 uF, 2 nF. Se calculan faradios, coulombs y voltios.";

    if (tipo === "resistor" && conexion === "serie") {
        formulaBox.innerHTML = `
            <p><strong>Serie:</strong> Req = R1 + R2 + ... + Rn</p>
            <p>I = V / Req</p>
            <p>Vi = I * Ri</p>
        `;
    } else if (tipo === "resistor") {
        formulaBox.innerHTML = `
            <p><strong>Paralelo:</strong> 1 / Req = 1/R1 + 1/R2 + ... + 1/Rn</p>
            <p>Ii = V / Ri</p>
            <p>Itotal = I1 + I2 + ... + In</p>
        `;
    } else if (conexion === "serie") {
        formulaBox.innerHTML = `
            <p><strong>Serie:</strong> 1 / Ceq = 1/C1 + 1/C2 + ... + 1/Cn</p>
            <p>Q = Ceq * V</p>
            <p>Vi = Q / Ci</p>
        `;
    } else {
        formulaBox.innerHTML = `
            <p><strong>Paralelo:</strong> Ceq = C1 + C2 + ... + Cn</p>
            <p>Qi = Ci * V</p>
            <p>Qtotal = Q1 + Q2 + ... + Qn</p>
        `;
    }
}

function renderCards(items) {
    summaryCards.innerHTML = items.map((item) => `
        <div class="result-card">
            <span>${item.label}</span>
            <strong>${item.value}</strong>
        </div>
    `).join("");
}

function renderSummary(items) {
    resultSummary.innerHTML = items.map((item) => `
        <div class="grid grid-cols-[1fr_auto] gap-3 py-2">
            <dt class="font-semibold text-slate-600">${item.label}</dt>
            <dd class="text-right text-slate-900">${item.value}</dd>
        </div>
    `).join("");
}

function renderResults(data) {
    const resultado = data.resultado;
    const tipo = resultado.tipo;
    const conexion = resultado.conexion;

    if (tipo === "resistor") {
        renderCards([
            { label: "Resistencia equivalente", value: `${formatNumber(resultado.resistencia_equivalente)} ohm` },
            { label: "Corriente en bateria", value: `${formatNumber(resultado.corriente_bateria)} A` },
            { label: "Conexion", value: conexion },
        ]);

        if (conexion === "serie") {
            resultHead.innerHTML = "<tr><th class='px-3 py-3'>Elemento</th><th class='px-3 py-3'>Voltaje (V)</th></tr>";
            resultBody.innerHTML = resultado.voltajes.map((voltaje, index) => `
                <tr><td class="px-3 py-3 font-semibold">R${index + 1}</td><td class="px-3 py-3">${formatNumber(voltaje)}</td></tr>
            `).join("");
        } else {
            resultHead.innerHTML = "<tr><th class='px-3 py-3'>Elemento</th><th class='px-3 py-3'>Corriente (A)</th></tr>";
            resultBody.innerHTML = resultado.corrientes.map((corriente, index) => `
                <tr><td class="px-3 py-3 font-semibold">R${index + 1}</td><td class="px-3 py-3">${formatNumber(corriente)}</td></tr>
            `).join("");
        }

        renderSummary([
            { label: "Tipo", value: "Resistores" },
            { label: "Conexion", value: conexion },
            { label: "Resistencia equivalente", value: `${formatNumber(resultado.resistencia_equivalente)} ohm` },
            { label: "Corriente en bateria", value: `${formatNumber(resultado.corriente_bateria)} A` },
        ]);
        return;
    }

    renderCards([
        { label: "Capacitancia equivalente", value: `${formatNumber(resultado.capacitancia_equivalente)} F` },
        { label: conexion === "serie" ? "Carga por capacitor" : "Carga total", value: `${formatNumber(conexion === "serie" ? resultado.cargas[0] : resultado.carga_total)} C` },
        { label: "Conexion", value: conexion },
    ]);

    if (conexion === "serie") {
        resultHead.innerHTML = "<tr><th class='px-3 py-3'>Elemento</th><th class='px-3 py-3'>Carga (C)</th><th class='px-3 py-3'>Voltaje (V)</th></tr>";
        resultBody.innerHTML = resultado.cargas.map((carga, index) => `
            <tr>
                <td class="px-3 py-3 font-semibold">C${index + 1}</td>
                <td class="px-3 py-3">${formatNumber(carga)}</td>
                <td class="px-3 py-3">${formatNumber(resultado.voltajes[index])}</td>
            </tr>
        `).join("");
    } else {
        resultHead.innerHTML = "<tr><th class='px-3 py-3'>Elemento</th><th class='px-3 py-3'>Carga (C)</th></tr>";
        resultBody.innerHTML = resultado.cargas.map((carga, index) => `
            <tr><td class="px-3 py-3 font-semibold">C${index + 1}</td><td class="px-3 py-3">${formatNumber(carga)}</td></tr>
        `).join("");
    }

    renderSummary([
        { label: "Tipo", value: "Capacitores" },
        { label: "Conexion", value: conexion },
        { label: "Capacitancia equivalente", value: `${formatNumber(resultado.capacitancia_equivalente)} F` },
        { label: "Carga total", value: `${formatNumber(conexion === "serie" ? resultado.cargas[0] : resultado.carga_total)} C` },
    ]);
}

async function calculateCircuit() {
    setError("");
    const valores = Array.from(document.querySelectorAll(".element-value")).map((input) => input.value.trim());

    if (!batteryInput.value.trim()) {
        setError("Ingrese el voltaje de la bateria.");
        return;
    }

    if (valores.length === 0 || valores.some((value) => value === "")) {
        setError("Ingrese el valor de todos los elementos.");
        return;
    }

    const response = await fetch("/api/resolver-circuito", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            tipo: selectedValue("tipo"),
            conexion: selectedValue("conexion"),
            voltaje_bateria: batteryInput.value.trim(),
            valores,
        }),
    });

    const data = await response.json();

    if (!data.ok) {
        setError(data.mensaje || "No se pudo resolver el circuito.");
        return;
    }

    renderResults(data);
}

document.querySelectorAll("input[name='tipo'], input[name='conexion']").forEach((input) => {
    input.addEventListener("change", () => {
        refreshChoiceCards();
        updateRows();
        updateHelpAndFormulas();
    });
});

document.querySelector("#btn-add").addEventListener("click", () => addRow(""));

elementsBody.addEventListener("click", (event) => {
    const button = event.target.closest(".remove-row");
    if (!button) {
        return;
    }

    if (elementsBody.children.length === 1) {
        setError("Debe quedar al menos un elemento.");
        return;
    }

    button.closest("tr").remove();
    updateRows();
});

document.querySelector("#btn-clear").addEventListener("click", () => {
    batteryInput.value = "10 V";
    resetRows(["", ""]);
    setError("");
});

document.querySelector("#btn-example").addEventListener("click", () => {
    document.querySelector("input[name='tipo'][value='resistor']").checked = true;
    document.querySelector("input[name='conexion'][value='serie']").checked = true;
    batteryInput.value = "12 V";
    resetRows(examples.resistor);
    refreshChoiceCards();
    updateHelpAndFormulas();
    calculateCircuit();
});

form.addEventListener("submit", (event) => {
    event.preventDefault();
    calculateCircuit();
});

resetRows(examples.resistor);
refreshChoiceCards();
updateHelpAndFormulas();
calculateCircuit();

if (window.lucide) {
    window.lucide.createIcons();
}
