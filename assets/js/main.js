// Marcelduchamp.net recreation — shared front-end behavior
document.addEventListener('DOMContentLoaded', function () {

  /* ---------- Mobile nav toggle ---------- */
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.querySelector('.main-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      nav.classList.toggle('is-open');
    });
  }

  /* ---------- Image-of-the-day slider ---------- */
  var slider = document.querySelector('[data-slider]');
  if (slider) {
    var slides = Array.prototype.slice.call(slider.querySelectorAll('img'));
    var dotsWrap = slider.querySelector('.slider-dots');
    var captionEl = document.querySelector('[data-slider-caption]');
    var thumbsWrap = document.querySelector('[data-slider-thumbs]');
    var thumbButtons = thumbsWrap ? Array.prototype.slice.call(thumbsWrap.querySelectorAll('button')) : [];
    var current = 0;
    var timer;

    function show(i) {
      slides.forEach(function (img, idx) {
        img.classList.toggle('is-active', idx === i);
      });
      if (dotsWrap) {
        Array.prototype.forEach.call(dotsWrap.children, function (dot, idx) {
          dot.classList.toggle('is-active', idx === i);
        });
      }
      thumbButtons.forEach(function (btn, idx) {
        btn.classList.toggle('is-active', idx === i);
      });
      if (captionEl && slides[i]) {
        captionEl.textContent = slides[i].getAttribute('data-caption') || slides[i].alt || '';
      }
      current = i;
    }

    function next() { show((current + 1) % slides.length); }
    function prev() { show((current - 1 + slides.length) % slides.length); }

    function restart() {
      clearInterval(timer);
      timer = setInterval(next, 4500);
    }

    if (dotsWrap) {
      slides.forEach(function (_, idx) {
        var dot = document.createElement('button');
        dot.type = 'button';
        dot.setAttribute('aria-label', 'Show slide ' + (idx + 1));
        dot.addEventListener('click', function () { show(idx); restart(); });
        dotsWrap.appendChild(dot);
      });
    }

    thumbButtons.forEach(function (btn, idx) {
      btn.addEventListener('click', function () { show(idx); restart(); });
    });

    var prevBtn = slider.querySelector('.slider-btn.prev');
    var nextBtn = slider.querySelector('.slider-btn.next');
    if (prevBtn) prevBtn.addEventListener('click', function () { prev(); restart(); });
    if (nextBtn) nextBtn.addEventListener('click', function () { next(); restart(); });

    if (slides.length) {
      show(0);
      restart();
    }
  }

  /* ---------- Video / media lightbox ---------- */
  var lightbox = document.getElementById('lightbox');
  var lightboxInner = lightbox ? lightbox.querySelector('.lightbox-inner') : null;

  function openLightbox(html) {
    if (!lightbox || !lightboxInner) return;
    lightboxInner.innerHTML =
      '<button class="lightbox-close" aria-label="Close">&times;</button>' + html;
    lightbox.classList.add('is-open');
    lightboxInner.querySelector('.lightbox-close').addEventListener('click', closeLightbox);
  }

  function closeLightbox() {
    if (!lightbox || !lightboxInner) return;
    lightbox.classList.remove('is-open');
    lightboxInner.innerHTML = '';
  }

  if (lightbox) {
    lightbox.addEventListener('click', function (e) {
      if (e.target === lightbox) closeLightbox();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') closeLightbox();
    });
  }

  document.querySelectorAll('[data-youtube]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var id = btn.getAttribute('data-youtube');
      openLightbox(
        '<iframe src="https://www.youtube.com/embed/' + id +
        '?autoplay=1&rel=0" allow="autoplay; encrypted-media" allowfullscreen></iframe>'
      );
    });
  });

  document.querySelectorAll('[data-video-src]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var src = btn.getAttribute('data-video-src');
      openLightbox('<video controls autoplay src="' + src + '"></video>');
    });
  });

});
