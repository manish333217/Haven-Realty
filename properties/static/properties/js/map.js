document.addEventListener("DOMContentLoaded", function () {

    // Find the HTML element where the property map will appear.
    const mapElement = document.getElementById("property-map");

    // Stop if the map element or Leaflet library is unavailable.
    if (!mapElement || typeof L === "undefined") {
        return;
    }

    // Read the property's latitude and longitude from HTML data attributes.
    const latValue = mapElement.dataset.lat;
    const lngValue = mapElement.dataset.lng;

    // Stop if the coordinates are missing.
    if (!latValue || !lngValue) {
        return;
    }

    // Convert coordinate values into numbers.
    const lat = Number(latValue);
    const lng = Number(lngValue);

    // Check whether the coordinates are valid geographic values.
    if (
        !Number.isFinite(lat) ||
        !Number.isFinite(lng) ||
        lat < -90 ||
        lat > 90 ||
        lng < -180 ||
        lng > 180
    ) {
        return;
    }

    // Create the map and center it on the property location.
    const map = L.map(mapElement).setView([lat, lng], 14);

    // Load OpenStreetMap tiles and display attribution.
    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
        attribution:
            '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
    }).addTo(map);

    // Add a marker to identify the property's location.
    L.marker([lat, lng]).addTo(map);

});