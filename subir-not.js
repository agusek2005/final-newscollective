function iniciarValidacion() {
    const btnPublicar = document.getElementById("btnPublicar");
    const btnCancelar = document.getElementById("btnCancelar");

    btnPublicar.onclick = validarFormulario;
    // Al tocar cancelar queremos volver al home
    btnCancelar.onclick = function () { window.location.href = "/"; };
}

iniciarValidacion();

function validarFormulario() {
    limpiarMensajesError();

    const titulo = document.getElementById("tit01").value.trim();
    const descripcion = document.getElementById("des01").value.trim();
    const archivo = document.getElementById("arch01").files[0];
    const categoria = document.getElementById("selcat").value;

    let hayErrores = false;

    if (titulo === "") {
        mostrarError("error-tit01", "El título es obligatorio.");
        hayErrores = true;
    } else if (!titulo.match(/^[A-Z]/)) {
        mostrarError("error-tit01", "El título debe comenzar con una letra mayúscula.");
        hayErrores = true;
    }

    if (descripcion === "") {
        mostrarError("error-des01", "La descripción es obligatoria.");
        hayErrores = true;
    } else if (!descripcion.match(/^[A-Z]/)) {
        mostrarError("error-des01", "La descripción debe comenzar con una letra mayúscula.");
        hayErrores = true;
    } else if (!descripcion.endsWith(".")) {
        mostrarError("error-des01", "La descripción debe terminar con un punto.");
        hayErrores = true;
    }

    if (!archivo) {
        mostrarError("error-arch01", "Debe seleccionar una imagen.");
        hayErrores = true;
    } else {
        // Aceptamos más tipos (coincidente con ALLOWED_EXT del servidor)
        const allowedTypes = ["image/jpeg", "image/png", "image/webp", "image/gif"];
        const name = archivo.name || "";
        const ext = name.slice(name.lastIndexOf(".")).toLowerCase();
        const allowedExt = [".jpg", ".jpeg", ".png", ".webp", ".gif", ".jfif"];

        if (!archivo.type) {
            // Fallback: validar por extensión si el MIME type no está disponible
            if (!allowedExt.includes(ext)) {
                mostrarError("error-arch01", "La imagen debe ser JPG/PNG/WebP/GIF/JFIF.");
                hayErrores = true;
            }
        } else if (!allowedTypes.includes(archivo.type)) {
            // Aceptamos image/jpeg que cubre .jfif también; si no está en la lista, chequeamos la extensión
            if (!allowedExt.includes(ext)) {
                mostrarError("error-arch01", "La imagen debe ser JPG/PNG/WebP/GIF/JFIF.");
                hayErrores = true;
            }
        }

        if (archivo.size > 2 * 1024 * 1024) {
            mostrarError("error-arch01", "La imagen no debe superar los 2 MB.");
            hayErrores = true;
        }
    }

    if (categoria === "0") {
        mostrarError("error-selcat", "Debe seleccionar una categoría.");
        hayErrores = true;
    }

    if (!hayErrores) {
        document.getElementById("miFormulario").submit();
    }
}

function limpiarMensajesError() {
    const mensajes = document.querySelectorAll(".error-message");
    mensajes.forEach(function (elemento) {
        elemento.textContent = "";
    });
}

function mostrarError(id, mensaje) {
    const contenedor = document.getElementById(id);
    contenedor.textContent = mensaje;
}