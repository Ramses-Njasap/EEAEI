// Toggle Modal
function toggleModal() {
    const modal = document.getElementById('modal');
    modal.classList.toggle('hidden');
}

// Toggle Dropdown
function toggleDropdown() {
    const dropdown = document.getElementById('dropdown');
    dropdown.classList.toggle('hidden');
}

// Close Modal on Outside Click
window.addEventListener('click', function (event) {
    const modal = document.getElementById('modal');
    if (!modal.contains(event.target) && !event.target.matches('.modal-topic')) {
        modal.classList.add('hidden');
    }
});
