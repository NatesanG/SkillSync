<script>
    const menuIcon = document.querySelector('.hamburg-menu i');
    const menuItems = document.querySelector('.menu-items');

    menuIcon.addEventListener('click', () => {
        menuItems.classList.toggle('show');
    });
</script>
