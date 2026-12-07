(function(){
  var slides = document.querySelectorAll('.hero-bg-slide');
  if (!slides.length) return;
  var i = 0;

  function startCarousel(){
    setInterval(function(){
      slides[i].classList.remove('is-active', 'is-first');
      i = (i + 1) % slides.length;
      slides[i].classList.add('is-active');
    }, 3000);
  }

  // No arrancar el temporizador del carrusel hasta que la primera imagen
  // (la que cuenta para el LCP) haya terminado de cargar. En conexiones
  // lentas, si los 3s del temporizador se cumplen antes de que esa imagen
  // termine de descargarse, se le quita "is-active" a la primera slide sin
  // que el usuario llegue a verla, y el navegador termina "persiguiendo"
  // una imagen tras otra -- disparando el LCP muy por encima de lo real.
  // Con este guard, en conexiones lentas la primera imagen simplemente se
  // queda más tiempo en pantalla antes de que arranque la rotación.
  var match = /url\(["']?([^"')]+)["']?\)/.exec(slides[0].style.backgroundImage);
  var started = false;
  function safeStart(){
    if (started) return;
    started = true;
    startCarousel();
  }
  if (match) {
    var img = new Image();
    img.onload = safeStart;
    img.onerror = safeStart;
    img.src = match[1];
  } else {
    safeStart();
  }
  setTimeout(safeStart, 5000); // resguardo por si 'load' nunca dispara
})();

(function(){
  // En móvil, el menú (.nav-links.is-open) se queda abierto y flotando sobre
  // la página después de tocar un enlace, porque solo el botón ☰ lo cierra.
  // Como el menú está pegado a la barra sticky, al saltar a una sección (ej.
  // "Comité Diocesano") el menú abierto tapa la pantalla y parece que el
  // salto no ocurrió. Aquí lo cerramos apenas se toca cualquier enlace
  // dentro del menú, para que el salto a la sección quede visible.
  // Agregado 2026-09-19.
  var navLinks = document.querySelector('.nav-links');
  if (!navLinks) return;
  navLinks.addEventListener('click', function(e){
    if (e.target.closest('a')) {
      navLinks.classList.remove('is-open');
      document.body.classList.remove('nav-open');
    }
  });
})();

(function(){
  // Eventos clave para GA4: WhatsApp, inscripciones (Google Forms), descargas, teléfono y correo.
  document.addEventListener('click', function(e){
    var a = e.target.closest ? e.target.closest('a[href]') : null;
    if (!a || typeof gtag !== 'function') return;
    var h = a.getAttribute('href') || '', ev = null;
    if (/wa\.me|api\.whatsapp\.com/.test(h)) ev = 'whatsapp_click';
    else if (/docs\.google\.com\/forms|forms\.gle/.test(h)) ev = 'inscripcion_click';
    else if (a.hasAttribute('download') || /\.(pdf|ics)(\?|$)/i.test(h)) ev = 'descarga';
    else if (/^tel:/.test(h)) ev = 'llamada_click';
    else if (/^mailto:/.test(h)) ev = 'correo_click';
    if (ev) gtag('event', ev, {link_url: a.href, page_path: location.pathname});
    // Revista: descarga de una edición (parámetro «edicion» igual que en revista_pagina).
    var m = /\/revista\/descargas\/.*Edicion-(\d+)/i.exec(h);
    if (m) gtag('event', 'revista_descarga', {edicion: a.getAttribute('data-edicion') || ('Edición n.º ' + parseInt(m[1], 10)), link_url: a.href, page_path: location.pathname});
  }, true);
})();
