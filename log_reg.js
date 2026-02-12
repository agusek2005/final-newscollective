function esEmailValido(email) {
    return email.includes("@") && email.includes(".");
}

function esUsuarioValido(usuario) {
    for (let i = 0; i < usuario.length; i++) {
    let c = usuario[i];
    if (!"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_.".includes(c)) {
        return false;
    }
    }
    return true;
}

function validarRegistro() {
    let usuario = document.getElementById("usuario").value.trim();
    let email = document.getElementById("email").value.trim();
    let password = document.getElementById("password").value.trim();
    let confirmar = document.getElementById("confirmar").value.trim();

    document.getElementById("errorUsuario").textContent = "";
    document.getElementById("errorEmail").textContent = "";
    document.getElementById("errorPassword").textContent = "";
    document.getElementById("errorConfirmar").textContent = "";

    let errores = false;

    if (usuario === "") {
    document.getElementById("errorUsuario").textContent = "El usuario es obligatorio.";
    errores = true;
    } else if (!esUsuarioValido(usuario)) {
    document.getElementById("errorUsuario").textContent = "Solo letras, números, punto y guión bajo.";
    errores = true;
    }

    if (email === "") {
    document.getElementById("errorEmail").textContent = "El email es obligatorio.";
    errores = true;
    } else if (!esEmailValido(email)) {
    document.getElementById("errorEmail").textContent = "Email no válido.";
    errores = true;
    }

    if (password.length < 6) {
    document.getElementById("errorPassword").textContent = "Mínimo 6 caracteres.";
    errores = true;
    }

    if (password !== confirmar) {
    document.getElementById("errorConfirmar").textContent = "Las contraseñas no coinciden.";
    errores = true;
    }

    if (!errores) {
    // No mostraremos alerta de éxito aquí; la respuesta del servidor determinará el resultado
    }
} 

function validarLogin() {
    let loginUsuario = document.getElementById("loginUsuario").value.trim();
    let loginPassword = document.getElementById("loginPassword").value.trim();

    document.getElementById("errorLoginUsuario").textContent = "";
    document.getElementById("errorLoginPassword").textContent = "";

    let errores = false;

    if (loginUsuario === "") {
    document.getElementById("errorLoginUsuario").textContent = "Campo obligatorio.";
    errores = true;
    }

    if (loginPassword === "") {
    document.getElementById("errorLoginPassword").textContent = "Contraseña obligatoria.";
    errores = true;
    }

    if (!errores) {
    // No mostraremos alerta de éxito aquí; la respuesta del servidor determinará el resultado
    }
}


document.getElementById("btnRegistro").onclick = validarRegistro;
document.getElementById("btnLogin").onclick = validarLogin;


// --- Integración Flask (AJAX) ---
async function apiPost(url, payload) {
  const res = await fetch(url, {
    method: "POST",
    credentials: "same-origin",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
  let data = null;
  try { data = await res.json(); } catch(e) {}
  if (!res.ok) {
    const msg = (data && (data.error || data.message)) || "Error";
    throw new Error(msg);
  }
  return data;
}

// Reemplazo de handlers: si la validación pasa, hacemos login/registro contra Flask
document.addEventListener("DOMContentLoaded", () => {
  // Si llegamos desde "Registrarse" en el menú, abrimos la pestaña de registro.
  // Usamos hash: /login-register#register o #login
  try {
    const hash = (window.location.hash || "").toLowerCase();
    const tabLogin = document.getElementById("pestania-login");
    const tabReg = document.getElementById("pestania-registro");
    if (hash.includes("register") && tabReg) tabReg.checked = true;
    if (hash.includes("login") && tabLogin) tabLogin.checked = true;
  } catch (e) {}

  const btnLogin = document.getElementById("btnLogin");
  const btnRegistro = document.getElementById("btnRegistro");

  if (btnLogin) {
    btnLogin.addEventListener("click", async (ev) => {
      ev.preventDefault();
      // correr validación existente si está
      try { validarLogin(); } catch(e) {}
      // Si la validación muestra errores, frená por heurística:
      const err = document.querySelector(".error, .mensaje-error, #errorLogin, #error");
      // igual intentamos si no hay campos vacíos
      const identifier = (document.getElementById("loginUsuario")?.value || "").trim();
      const password = (document.getElementById("loginPassword")?.value || "").trim();
      if (!identifier || !password) return;

      try {
        const response = await apiPost("/api/login", { user: identifier, password });
        // Si el usuario es admin, redirígelo a /admin; si no, al home
        if (response.user && response.user.tipo_usuario === "admin") {
          window.location.href = "/admin";
        } else {
          window.location.href = "/";
        }
      } catch (e) {
        alert(e.message || "No se pudo iniciar sesión");
      }
    });
  }

  if (btnRegistro) {
    btnRegistro.addEventListener("click", async (ev) => {
      ev.preventDefault();
      try { validarRegistro(); } catch(e) {}

      const username = (document.getElementById("usuario")?.value || "").trim();
      const email = (document.getElementById("email")?.value || "").trim();
      const password = (document.getElementById("password")?.value || "").trim();
      const confirm = (document.getElementById("confirmar")?.value || "").trim();

      if (!username || !email || !password || !confirm) return;
      if (password !== confirm) return;

      try {
        await apiPost("/api/register", { username, email, password });
        // Registro exitoso: el servidor crea la sesión, redirigimos al home logueado
        window.location.href = "/";
      } catch (e) {
        alert(e.message || "No se pudo registrar");
      }
    });
  }
});
