// Hamburger menu
const hamburger = document.getElementById('hamburger');
const nav = document.getElementById('nav');

if (hamburger && nav) {
  hamburger.addEventListener('click', () => {
    nav.classList.toggle('nav--open');
    hamburger.setAttribute('aria-expanded', nav.classList.contains('nav--open'));
  });
}

// Close menu when a nav link is clicked (mobile)
document.querySelectorAll('.nav-link').forEach(link => {
  link.addEventListener('click', () => {
    nav?.classList.remove('nav--open');
  });
});
