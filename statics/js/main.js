document.addEventListener('DOMContentLoaded', function() {
    const menuToggle = document.getElementById('menu-toggle');
    const sidebar = document.querySelector('.sidebar');
    const mainContent = document.querySelector('.main-content');
    const footer = document.querySelector('footer');

    // Créer l'overlay pour le mobile s'il n'existe pas
    let overlay = document.querySelector('.sidebar-overlay');
    if (!overlay) {
        overlay = document.createElement('div');
        overlay.className = 'sidebar-overlay';
        document.body.appendChild(overlay);
    }

    function toggleMenu() {
        if (window.innerWidth <= 768) {
            // Mobile : Overlay par-dessus
            sidebar.classList.toggle('mobile-open');
            overlay.classList.toggle('active');
        } else {
            // PC : Réduction latérale
            sidebar.classList.toggle('collapsed');
            mainContent.classList.toggle('expanded');
            if (footer) footer.classList.toggle('expanded');
            localStorage.setItem('sidebarState', sidebar.classList.contains('collapsed'));
        }
    }

    if (menuToggle) menuToggle.addEventListener('click', toggleMenu);
    overlay.addEventListener('click', toggleMenu);

    // Restaurer l'état Desktop
    if (window.innerWidth > 768 && localStorage.getItem('sidebarState') === 'true') {
        sidebar.classList.add('collapsed');
        mainContent.classList.add('expanded');
        if (footer) footer.classList.add('expanded');
    }
});