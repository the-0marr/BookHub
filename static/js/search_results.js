function openAvailability(id) {
    const modal = document.getElementById(id);

    if (modal) {
        modal.classList.add("active");
        modal.setAttribute("aria-hidden", "false");
        document.body.style.overflow = "hidden";
    }
}


function closeAvailability(id) {
    const modal = document.getElementById(id);

    if (modal) {
        modal.classList.remove("active");
        modal.setAttribute("aria-hidden", "true");
        document.body.style.overflow = "";
    }
}


// Close popup when clicking outside it
document.querySelectorAll(".bh-modal").forEach(function(modal) {

    modal.addEventListener("click", function(event) {

        if (event.target === modal) {
            closeAvailability(modal.id);
        }

    });

});


// Close popup using Escape key
document.addEventListener("keydown", function(event) {

    if (event.key === "Escape") {

        document.querySelectorAll(".bh-modal.active").forEach(function(modal) {
            closeAvailability(modal.id);
        });

    }

});