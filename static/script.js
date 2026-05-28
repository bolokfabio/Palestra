// =========================
// 🔵 REGISTRA ALLENAMENTO
// =========================

async function allenamento() {

    // prende input
    const nome = document.getElementById("nome").value;

    const minuti = document.getElementById("minuti").value;

    // POST
    await fetch("/allenamento", {
        method: "POST",

        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },

        body: `nome=${nome}&minuti=${minuti}`
    });

    // GET
    const res = await fetch(`/allenamento?nome=${nome}&minuti=${minuti}`);

    const data = await res.json();

    // stampa messaggio
    document.getElementById("out").innerText =
        data.messaggio;
}


// =========================
// 🔵 ANALISI
// =========================

async function analisi() {

    // POST
    await fetch("/analisi", {
        method: "POST"
    });

    // GET
    const res = await fetch("/analisi");

    const data = await res.json();

    // stampa stato
    document.getElementById("out").innerText =
        "Allenamento: " + data.stato;
}


// =========================
// 🔵 ATLETI ATTIVI
// =========================

async function attivi() {

    // POST
    await fetch("/attivi", {
        method: "POST"
    });

    // GET
    const res = await fetch("/attivi");

    const data = await res.json();

    let testo = "";

    // ciclo risultati
    data.forEach(a => {

        testo += a.nome + " - " + a.minuti + " minuti\n";

    });

    // stampa risultati
    document.getElementById("out").innerText = testo;
}