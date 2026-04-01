// Simple menu toggle example
function toggleMenu() {
    const menu = document.getElementById('main-menu');
    menu.classList.toggle('show');
}

document.addEventListener('DOMContentLoaded', function() {
    const btn = document.getElementById('menu-btn');
    if (btn) {
        btn.addEventListener('click', toggleMenu);
    }
});