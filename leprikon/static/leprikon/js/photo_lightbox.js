(function () {
    var modalElement = document.getElementById('photo-lightbox');
    if (!modalElement || !window.bootstrap || !bootstrap.Modal) {
        return;
    }

    var modal = bootstrap.Modal.getOrCreateInstance(modalElement);
    var image = document.getElementById('photo-lightbox-image');
    var title = document.getElementById('photo-lightbox-title');

    document.addEventListener('click', function (event) {
        var link = event.target.closest ? event.target.closest('a.photo-lightbox') : null;
        if (!link) {
            return;
        }

        event.preventDefault();

        var photoTitle = link.getAttribute('data-photo-title') || '';
        image.src = link.href;
        image.alt = photoTitle;
        title.textContent = photoTitle;
        modal.show();
    });
})();
