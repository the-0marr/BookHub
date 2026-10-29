function selectLibrary(button) {

    let rentalCheckoutDetails = null;
    let rentalFulfilmentMethod = null;

    const libraryCard = button.closest(".bh-modal-library-card");
    const modal = button.closest(".bh-modal");
    modal.dataset.selectedListingId = button.dataset.listingId;

    // Remove previous selection
    modal.querySelectorAll(".bh-modal-library-card").forEach(card => {
        card.classList.remove("selected");
    });

    // Highlight selected library
    libraryCard.classList.add("selected");

    // Reset all button labels
    modal.querySelectorAll(".bh-choose-library-btn").forEach(btn => {
        btn.textContent = "Choose Library";
    });

    button.textContent = "Selected";

    // Show confirmation message
    let message = modal.querySelector(".bh-library-selection-message");

    if (!message) {
        message = document.createElement("p");
        message.className = "bh-library-selection-message";
        modal.querySelector(".bh-modal-libraries").appendChild(message);
    }

    message.textContent =
        button.dataset.libraryName +
        " selected. Choose your book format below.";

    // Show book format options
    let formatOptions = modal.querySelector(".bh-book-format-options");

    if (!formatOptions) {
        formatOptions = document.createElement("div");
        formatOptions.className = "bh-book-format-options";

        formatOptions.innerHTML = `
            <h3 class="bh-format-heading">Choose Your Book Format</h3>

            <div class="bh-format-options-grid">

                <div class="bh-format-card">
                    <div class="bh-format-icon">📖</div>
                    <h4>Physical Book</h4>
                    <p>Rent a printed copy and enjoy reading your book.</p>
                    <button
                        type="button"
                        class="bh-primary-btn bh-format-btn"
                        onclick="chooseBookFormat('PHYSICAL')">
                        Choose Physical Book
                    </button>
                </div>

                <div class="bh-format-card">
                    <div class="bh-format-icon">💻</div>
                    <h4>Digital Book</h4>
                    <p>Purchase a digital edition and access it online.</p>
                    <button
                        type="button"
                        class="bh-primary-btn bh-format-btn"
                        onclick="chooseBookFormat('DIGITAL')">
                        Choose Digital Book
                    </button>
                </div>

            </div>
        `;

        message.insertAdjacentElement("afterend", formatOptions);
    }
}


// Handle book format selection
function chooseBookFormat(format) {

    const modal = document.querySelector(".bh-modal.active");

    if (!modal) return;

    const formatOptions = modal.querySelector(".bh-book-format-options");

    if (format === "PHYSICAL") {

        formatOptions.innerHTML = `
            <h3 class="bh-format-heading">Physical Book Rental</h3>

            <p class="bh-format-description">
                Choose how you would like to receive your book.
            </p>

            <div class="bh-format-options-grid">

                <div class="bh-format-card">
                    <div class="bh-format-icon">🚚</div>
                    <h4>Home Delivery</h4>
                    <p>Get the physical book delivered to your address.</p>
                    <button type="button"
                        class="bh-primary-btn bh-format-btn"
                        onclick="chooseDeliveryMethod('DELIVERY')">
                        Choose Home Delivery
                    </button>
                </div>

                <div class="bh-format-card">
                    <div class="bh-format-icon">📍</div>
                    <h4>Self Pickup</h4>
                    <p>Collect your book directly from the library.</p>
                    <button type="button"
                        class="bh-primary-btn bh-format-btn"
                        onclick="chooseDeliveryMethod('PICKUP')">
                        Choose Self Pickup
                    </button>
                </div>

            </div>

            <button type="button" class="bh-browse-books-link"
                onclick="goBackToFormats()">
                ← Back to book formats
            </button>
        `;

    } else {

        formatOptions.innerHTML = `
            <h3 class="bh-format-heading">Digital Book Purchase</h3>

            <p class="bh-format-description">
                Digital book purchase options will be available here.
            </p>

            <button type="button" class="bh-browse-books-link"
                onclick="goBackToFormats()">
                ← Back to book formats
            </button>
        `;
    }
}


function goBackToFormats() {

    const modal = document.querySelector(".bh-modal.active");

    if (!modal) return;

    const formatOptions = modal.querySelector(".bh-book-format-options");

    formatOptions.innerHTML = `
        <h3 class="bh-format-heading">Choose Your Book Format</h3>

        <div class="bh-format-options-grid">

            <div class="bh-format-card">
                <div class="bh-format-icon">📖</div>
                <h4>Physical Book</h4>
                <p>Rent a printed copy and enjoy reading your book.</p>
                <button type="button" class="bh-primary-btn bh-format-btn"
                    onclick="chooseBookFormat('PHYSICAL')">
                    Choose Physical Book
                </button>
            </div>

            <div class="bh-format-card">
                <div class="bh-format-icon">💻</div>
                <h4>Digital Book</h4>
                <p>Purchase a digital edition and access it online.</p>
                <button type="button" class="bh-primary-btn bh-format-btn"
                    onclick="chooseBookFormat('DIGITAL')">
                    Choose Digital Book
                </button>
            </div>

        </div>
    `;
}


function chooseDeliveryMethod(method) {

    const modal = document.querySelector(".bh-modal.active");

    if (!modal) return;

    const formatOptions = modal.querySelector(".bh-book-format-options");

    if (method === "DELIVERY") {

        formatOptions.innerHTML = `
            <h3 class="bh-format-heading">Home Delivery</h3>

            <p class="bh-format-description">
                Enter your details so the library can deliver your book.
            </p>

            <form class="bh-delivery-form" onsubmit="submitDelivery(event)">

                <div class="bh-form-grid">

                    <div class="bh-form-group">
                        <label>Full Name</label>
                        <input type="text" name="full_name"
                            placeholder="Enter your full name" required>
                    </div>

                    <div class="bh-form-group">
                        <label>Mobile Number</label>
                        <input type="tel" name="mobile"
                            placeholder="Enter mobile number"
                            pattern="[0-9]{10}" maxlength="10" required>
                    </div>

                    <div class="bh-form-group bh-full-width">
                        <label>House / Flat Number</label>
                        <input type="text" name="house"
                            placeholder="House or flat number" required>
                    </div>

                    <div class="bh-form-group bh-full-width">
                        <label>Street and Area</label>
                        <textarea name="street"
                            placeholder="Enter street and area"
                            rows="2" required></textarea>
                    </div>

                    <div class="bh-form-group">
                        <label>Preferred Delivery Date</label>
                        <input type="date" name="delivery_date" required>
                    </div>

                    <div class="bh-form-group">
                        <label>Preferred Delivery Time</label>
                        <select name="delivery_time" required>
                            <option value="">Choose a time</option>
                            <option value="09:00-12:00">9 AM – 12 PM</option>
                            <option value="12:00-15:00">12 PM – 3 PM</option>
                            <option value="15:00-18:00">3 PM – 6 PM</option>
                            <option value="18:00-21:00">6 PM – 9 PM</option>
                        </select>
                    </div>

                </div>

                <button type="submit" class="bh-primary-btn bh-delivery-submit">
                    Continue
                </button>

            </form>

            <button type="button" class="bh-browse-books-link"
                onclick="chooseBookFormat('PHYSICAL')">
                ← Back
            </button>
        `;

        const dateInput = formatOptions.querySelector(
            'input[name="delivery_date"]'
        );

        const today = new Date();

        const localToday = new Date(
            today.getTime() - today.getTimezoneOffset() * 60000
        ).toISOString().split("T")[0];

        dateInput.min = localToday;

    } else {

        formatOptions.innerHTML = `
            <h3 class="bh-format-heading">Self Pickup</h3>

            <p class="bh-format-description">
                Enter your details and choose when you would like to collect your book.
            </p>

            <div class="bh-format-card">
                <h4>Library Collection</h4>
                <p>The selected library's registered address will appear here.</p>
            </div>

            <form class="bh-delivery-form" onsubmit="submitPickup(event)">

                <div class="bh-form-grid">

                    <div class="bh-form-group">
                        <label>Full Name</label>
                        <input type="text" name="full_name"
                            placeholder="Enter your full name" required>
                    </div>

                    <div class="bh-form-group">
                        <label>Mobile Number</label>
                        <input type="tel" name="mobile"
                            placeholder="Enter mobile number"
                            pattern="[0-9]{10}" maxlength="10" required>
                    </div>

                    <div class="bh-form-group">
                        <label>Collection Date</label>
                        <input type="date" name="collection_date" required>
                    </div>

                    <div class="bh-form-group">
                        <label>Collection Time</label>
                        <select name="collection_time" required>
                            <option value="">Choose a time</option>
                            <option value="09:00-12:00">9 AM – 12 PM</option>
                            <option value="12:00-15:00">12 PM – 3 PM</option>
                            <option value="15:00-18:00">3 PM – 6 PM</option>
                            <option value="18:00-21:00">6 PM – 9 PM</option>
                        </select>
                    </div>

                </div>

                <button type="submit"
                    class="bh-primary-btn bh-delivery-submit">
                    Continue
                </button>

            </form>

            <button type="button" class="bh-browse-books-link"
                onclick="chooseBookFormat('PHYSICAL')">
                ← Back
            </button>
        `;

        const dateInput = formatOptions.querySelector(
            'input[name="collection_date"]'
        );

        const today = new Date();

        const localToday = new Date(
            today.getTime() - today.getTimezoneOffset() * 60000
        ).toISOString().split("T")[0];

        dateInput.min = localToday;
    }
}


function submitDelivery(event) {

    event.preventDefault();

    const form = event.target;

    const details = Object.fromEntries(
        new FormData(form).entries()
    );

    showRentalCheckout(details, "DELIVERY");
}


function submitPickup(event) {

    event.preventDefault();

    const form = event.target;

    const details = Object.fromEntries(
        new FormData(form).entries()
    );

    showRentalCheckout(details, "PICKUP");
}


function showRentalCheckout(details, method) {

    rentalCheckoutDetails = details;
    rentalFulfilmentMethod = method;

    const modal = document.querySelector(".bh-modal.active");

    if (!modal) return;

    const formatOptions = modal.querySelector(".bh-book-format-options");

    const selectedLibrary = modal.querySelector(
        ".bh-modal-library-card.selected"
    );

    const libraryName = selectedLibrary
        ? selectedLibrary.querySelector("h3, h4, strong")?.textContent.trim()
            || "Selected Library"
        : "Selected Library";

    const paymentMethod = method === "DELIVERY"
        ? "Pay on Delivery"
        : "Pay at Library";

    const fulfilmentDetails = method === "DELIVERY"
        ? `
            <p><strong>Address:</strong> ${escapeHTML(details.house)}, ${escapeHTML(details.street)}</p>
            <p><strong>Delivery Date:</strong> ${escapeHTML(details.delivery_date)}</p>
            <p><strong>Delivery Time:</strong> ${escapeHTML(details.delivery_time)}</p>
        `
        : `
            <p><strong>Collection Date:</strong> ${escapeHTML(details.collection_date)}</p>
            <p><strong>Collection Time:</strong> ${escapeHTML(details.collection_time)}</p>
        `;

    formatOptions.innerHTML = `
        <h3 class="bh-format-heading">Review Your Rental</h3>

        <p class="bh-format-description">
            Please review your details before confirming.
        </p>

        <div class="bh-format-card bh-checkout-card">

            <h4>Book Rental Details</h4>
            <p><strong>Library:</strong> ${escapeHTML(libraryName)}</p>
            <p><strong>Format:</strong> Physical Book</p>
            <p><strong>Fulfilment:</strong>
                ${method === "DELIVERY" ? "Home Delivery" : "Self Pickup"}
            </p>

            <div class="bh-checkout-divider"></div>

            <h4>Reader Details</h4>
            <p><strong>Name:</strong> ${escapeHTML(details.full_name)}</p>
            <p><strong>Mobile:</strong> ${escapeHTML(details.mobile)}</p>

            ${fulfilmentDetails}

            <div class="bh-checkout-divider"></div>

            <h4>Payment Method</h4>
            <p>${paymentMethod}</p>

            <p class="bh-checkout-note">
                Final rental amount and delivery charges will be confirmed
                using the selected library's actual pricing.
            </p>

        </div>

        <button type="button"
            class="bh-primary-btn bh-delivery-submit"
            onclick="confirmRental()">
            Confirm Rental
        </button>

        <button type="button"
            class="bh-browse-books-link"
            onclick="chooseDeliveryMethod('${method}')">
            ← Back to details
        </button>
    `;
}


function escapeHTML(value) {

    return String(value ?? "").replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[character]);
}


function confirmRental() {

    if (!rentalCheckoutDetails || !rentalFulfilmentMethod) {
        alert("Please complete your rental details first.");
        return;
    }

    const modal = document.querySelector(".bh-modal.active");

    if (!modal) return;

    const listingId = modal.dataset.selectedListingId;

    if (!listingId) {
        alert("Please select a library first.");
        return;
    }

    const details = rentalCheckoutDetails;
    const method = rentalFulfilmentMethod;

    const formData = new FormData();

    formData.append("listing_id", listingId);
    formData.append("fulfilment_method", method);
    formData.append("reader_name", details.full_name);
    formData.append("reader_mobile", details.mobile);

    formData.append(
        "delivery_address",
        method === "DELIVERY"
            ? `${details.house}, ${details.street}`
            : ""
    );

    formData.append(
        "requested_date",
        method === "DELIVERY"
            ? details.delivery_date
            : details.collection_date
    );

    formData.append(
        "requested_time_slot",
        method === "DELIVERY"
            ? details.delivery_time
            : details.collection_time
    );

    formData.append(
        "csrfmiddlewaretoken",
        getCookie("csrftoken")
    );

    const submitButton = document.querySelector(
        ".bh-checkout-card + button"
    );

    if (submitButton) {
        submitButton.disabled = true;
        submitButton.textContent = "Submitting...";
    }

    fetch("/books/rentals/create/", {
        method: "POST",
        body: formData,
        headers: {
            "X-Requested-With": "XMLHttpRequest"
        }
    })
    .then(response =>
        response.json().then(data => {
            if (!response.ok) {
                throw new Error(data.message || "Rental submission failed.");
            }
            return data;
        })
    )
    .then(data => {
        if (data.success) {
            alert(data.message);
            window.location.href = "/books/search/";
        } else {
            throw new Error(data.message || "Rental submission failed.");
        }
    })
    .catch(error => {
        console.error(error);
        alert(error.message || "Something went wrong. Please try again.");

        if (submitButton) {
            submitButton.disabled = false;
            submitButton.textContent = "Confirm Rental";
        }
    });
}


function getCookie(name) {

    const cookies = document.cookie.split(";");

    for (let cookie of cookies) {
        cookie = cookie.trim();

        if (cookie.startsWith(name + "=")) {
            return decodeURIComponent(
                cookie.substring(name.length + 1)
            );
        }
    }

    return null;
}