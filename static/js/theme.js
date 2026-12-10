(function () {
  var themeToggle = document.getElementById('theme-toggle');
  if (themeToggle) {
    themeToggle.addEventListener('click', function () {
      var current = document.documentElement.getAttribute('data-theme');
      var next = current === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      localStorage.setItem('theme', next);
    });
  }

  var burgerBtn = document.getElementById('burger-btn');
  var navWrapper = document.getElementById('main-nav');
  if (burgerBtn && navWrapper) {
    function setMenuOpen(isOpen) {
      navWrapper.classList.toggle('is-open', isOpen);
      burgerBtn.setAttribute('aria-expanded', String(isOpen));
    }

    burgerBtn.addEventListener('click', function () {
      var expanded = burgerBtn.getAttribute('aria-expanded') === 'true';
      setMenuOpen(!expanded);
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && navWrapper.classList.contains('is-open')) {
        setMenuOpen(false);
        burgerBtn.focus();
      }
    });
  }
})();
