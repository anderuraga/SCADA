// Dinamismo para el contador de piezas
    let parts = 4567;
    setInterval(() => {
        parts++;
        document.getElementById('total-parts').innerText = parts.toLocaleString();
    }, 3000);