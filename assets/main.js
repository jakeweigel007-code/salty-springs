// Salty Springs: mobile nav, demo form handling, ministry sign-up prefill
(function () {
  // Mobile nav toggle
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      document.body.classList.toggle('nav-open', open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('is-open')) toggle.click();
    });
  }

  // Forms: show a thank-you message on submit (no backend connected)
  document.querySelectorAll('form[data-demo]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      form.classList.add('is-sent');
      var msg = form.querySelector('.form-success');
      if (msg) { msg.setAttribute('tabindex', '-1'); msg.focus(); }
      form.querySelectorAll('input, select, textarea, button').forEach(function (el) { el.disabled = true; });
    });
  });

  // Ministry sign-up buttons prefill the select
  document.querySelectorAll('[data-ministry]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var sel = document.getElementById('signup-ministry');
      if (sel) sel.value = btn.getAttribute('data-ministry');
    });
  });

  // Footer year
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
