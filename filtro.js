// Script para manejar el filtro de categorías
document.addEventListener('DOMContentLoaded', function() {
    const form = document.querySelector('.filtro-form');
    
    if (form) {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            
            // Obtener valores del formulario
            const fecha = document.getElementById('fecha')?.value || '';
            const palabraClave = document.getElementById('palabra-clave')?.value || '';
            
            // Construir parámetros de query
            const params = new URLSearchParams();
            if (fecha) params.append('fecha', fecha);
            if (palabraClave) params.append('palabra-clave', palabraClave);
            
            // Obtener la categoría actual del URL o del HTML
            const currentCategory = document.querySelector('[data-current-category]')?.getAttribute('data-current-category');
            
            if (currentCategory) {
                // Navegar a la URL de la categoría con los filtros
                const queryString = params.toString();
                const newUrl = `/categoria/${currentCategory}${queryString ? '?' + queryString : ''}`;
                window.location.href = newUrl;
            }
        });
    }
});
