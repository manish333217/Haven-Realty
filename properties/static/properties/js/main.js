document.addEventListener("DOMContentLoaded", function () {

    // Find all HTML elements that contain the data-confirm attribute.
    const confirmElements = document.querySelectorAll("[data-confirm]");

    // Add a confirmation event to each matching element.
    confirmElements.forEach(function (element) {

        // Listen for clicks on buttons and links.
        element.addEventListener("click", function (event) {

            // Display a confirmation message before continuing.
            const message = element.dataset.confirm || "Are you sure?";

            // Cancel the default action when the user selects Cancel.
            if (!window.confirm(message)) {
                event.preventDefault();
            }

        });

    });

});