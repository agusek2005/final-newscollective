document.addEventListener('DOMContentLoaded', () => {
  function handleErrorResponse(res) {
    return res.json().catch(() => null).then(data => {
      if (res.status === 401) {
        alert('❌ Debes iniciar sesión para usar reacciones. Serás redirigido.');
        window.location.href = '/login-register#login';
        return null;
      }
      throw new Error((data && (data.error || data.message)) || 'Error');
    });
  }

  async function toggleLike(postId, likeBtn) {
    try {
      const res = await fetch(`/api/posts/${postId}/like`, { method: 'POST', credentials: 'same-origin' });
      if (!res.ok) {
        await handleErrorResponse(res);
        return;
      }
      const data = await res.json();
      // Aplicamos estado visual según 'liked' y 'disliked'
      likeBtn.classList.toggle('active', !!data.liked);
      const container = likeBtn.closest('.btn');
      if (container) {
        const dislikeBtn = container.querySelector('button.dislike[data-post-id]');
        if (dislikeBtn) dislikeBtn.classList.toggle('active', !!data.disliked);
      }
      // Mostrar confirmación
      if (data.liked) {
        console.log(`✓ Like agregado. Total: ${data.likes} likes`);
      } else {
        console.log(`✗ Like removido`);
      }
    } catch (e) {
      console.error('Error en like:', e);
      alert('❌ ' + (e.message || 'No se pudo procesar la acción'));
    }
  }

  async function toggleDislike(postId, dislikeBtn) {
    try {
      const res = await fetch(`/api/posts/${postId}/dislike`, { method: 'POST', credentials: 'same-origin' });
      if (!res.ok) {
        await handleErrorResponse(res);
        return;
      }
      const data = await res.json();
      // Aplicamos estado visual según 'disliked' y 'liked'
      dislikeBtn.classList.toggle('active', !!data.disliked);
      const container = dislikeBtn.closest('.btn');
      if (container) {
        const likeBtn = container.querySelector('button.like[data-post-id]');
        if (likeBtn) likeBtn.classList.toggle('active', !!data.liked);
      }
      // Mostrar confirmación
      if (data.disliked) {
        console.log(`✓ Dislike agregado. Total: ${data.dislikes} dislikes`);
      } else {
        console.log(`✗ Dislike removido`);
      }
    } catch (e) {
      console.error('Error en dislike:', e);
      alert('❌ ' + (e.message || 'No se pudo procesar la acción'));
    }
  }

  document.querySelectorAll('button.like[data-post-id]').forEach(btn => {
    btn.addEventListener('click', (ev) => {
      ev.preventDefault();
      const postId = btn.getAttribute('data-post-id');
      if (!postId) return;
      toggleLike(postId, btn);
    });
  });

  document.querySelectorAll('button.dislike[data-post-id]').forEach(btn => {
    btn.addEventListener('click', (ev) => {
      ev.preventDefault();
      const postId = btn.getAttribute('data-post-id');
      if (!postId) return;
      toggleDislike(postId, btn);
    });
  });
});