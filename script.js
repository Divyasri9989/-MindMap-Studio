const cards = document.querySelectorAll(".card");
const columns = document.querySelectorAll(".column");

let draggedCard = null;

cards.forEach(card => {
    card.addEventListener("dragstart", () => {
        draggedCard = card;
    });

    card.addEventListener("dragend", () => {
        draggedCard = null;
    });
});

columns.forEach(column => {
    column.addEventListener("dragover", (e) => {
        e.preventDefault();
    });

    column.addEventListener("drop", () => {
        if (draggedCard) {
            column.appendChild(draggedCard);
        }
    });
});
