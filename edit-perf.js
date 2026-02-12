function validarFormulario() {
  clearErrors();

  const avatar = document.getElementById("avatar");
  const nombre = document.getElementById("nombre");
  const cont = document.getElementById("cont");
  const ncont = document.getElementById("ncont");

  const currentPassword = cont.value.trim();
  const newPassword = ncont.value.trim();

  let isValid = true;

  if (!validateAvatar(avatar)) isValid = false;
  if (!validateNombre(nombre)) isValid = false;
  if (!validateContraseñaActual(cont)) isValid = false;
  if (!validateNuevaContraseña(ncont, currentPassword, newPassword)) isValid = false;

  return isValid; 
}

function validateAvatar(input) {
  if (!input.files || input.files.length === 0) {
    showError(input, "Debe subir una imagen de perfil.");
    return false;
  }
  return true;
}

function validateNombre(input) {
  if (input.value.trim() === "") {
    showError(input, "El nombre no puede estar vacío.");
    return false;
  }
  return true;
}

function validateContraseñaActual(input) {
  if (input.value.trim() === "") {
    showError(input, "Debe ingresar la contraseña actual.");
    return false;
  }
  return true;
}

function validateNuevaContraseña(input, actual, nueva) {
  const contCondicon = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$/;

  if (nueva === "") {
    showError(input, "Debe ingresar una nueva contraseña.");
    return false;
  } else if (!contCondicon.test(nueva)) {
    showError(input, "Debe tener al menos 8 caracteres, una mayúscula, una minúscula y un número.");
    return false;
  } else if (nueva === actual) {
    showError(input, "La nueva contraseña debe ser distinta a la actual.");
    return false;
  }
  return true;
}


function showError(inputElement, message) {
  const error = document.createElement("span");
  error.className = "error";
  error.textContent = message;
  inputElement.parentNode.insertBefore(error, inputElement.nextSibling);
}


function clearErrors() {
  const erroresViejos = document.querySelectorAll(".error");
  erroresViejos.forEach(error => error.remove());
}
