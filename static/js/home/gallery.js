document.addEventListener('DOMContentLoaded', () => {
    const gallery = document.querySelector('.scattered-gallery');
    const items = document.querySelectorAll('.gallery-item');

    const generateRandomPosition = (vw, vh, maxWidth, maxHeight) => {
        const top = Math.random() * (vh - maxHeight);
        const left = Math.random() * (vw - maxWidth);
        const rotation = Math.random() * 30 - 15; // Random rotation between -15 and 15 degrees
        const scale = Math.random() * 0.3 + 0.9; // Random scale between 0.9 and 1.2

        return { top, left, rotation, scale };
    };

    const scatterImages = () => {
        const vw = window.innerWidth;
        const vh = window.innerHeight;
        const maxWidth = 300; // Match the max-width of the images
        const maxHeight = 200; // Match the max-height of the images

        items.forEach(item => {
            const { top, left, rotation, scale } = generateRandomPosition(vw, vh, maxWidth, maxHeight);

            item.style.top = `${top}px`;
            item.style.left = `${left}px`;
            item.style.setProperty('--rotation', rotation);
            item.style.setProperty('--scale', scale);
        });
    };

    scatterImages();

    // Re-scatter on window resize for responsiveness
    window.addEventListener('resize', scatterImages);
});
