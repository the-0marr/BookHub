
document.addEventListener("DOMContentLoaded", function () {

    // Book Listings
    const bookButton = document.getElementById("bookListingsBtn");
    const bookContent = document.getElementById("bookListingsContent");

    if (bookButton && bookContent) {
        bookButton.addEventListener("click", function () {
            bookContent.hidden = !bookContent.hidden;
        });
    }

    // Rental History
    const historyButton = document.getElementById("rentalHistoryBtn");
    const historyContent = document.getElementById("rentalHistoryContent");

    if (historyButton && historyContent) {
        historyButton.addEventListener("click", function () {
            historyContent.hidden = !historyContent.hidden;

            historyButton.textContent = historyContent.hidden
                ? "View Rental History"
                : "Hide Rental History";
        });
    }

});
