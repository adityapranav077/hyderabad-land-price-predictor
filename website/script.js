// Initialize Hyderabad map
var map = L.map('map').setView([17.3850, 78.4867], 11);

// Load free OpenStreetMap tiles
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; OpenStreetMap contributors'
}).addTo(map);

// Add Hyderabad marker
L.marker([17.3850, 78.4867])
    .addTo(map)
    .bindPopup("Hyderabad City")
    .openPopup();

// Allow users to select a location
map.on('click', function(e) {
    var lat = e.latlng.lat;
    var lng = e.latlng.lng;

    document.getElementById("location").innerText =
        "Selected land location";

    document.getElementById("coordinates").innerText =
        "Latitude: " + lat.toFixed(6) +
        " | Longitude: " + lng.toFixed(6);

    L.marker([lat, lng])
        .addTo(map)
        .bindPopup("Selected Location")
        .openPopup();
});

// Connect prediction button to Flask
document.getElementById("predictButton").addEventListener("click", async function() {

    var locality = document.getElementById("locality").value.trim();
    var area = document.getElementById("area").value;
    var metroDistance = document.getElementById("metro_distance").value;
    var roadWidth = document.getElementById("road_width").value;

    var result = document.getElementById("predictionResult");

    if (!locality || !area || !metroDistance || !roadWidth) {
        result.innerText = "Please fill in all fields.";
        return;
    }

    result.innerText = "Calculating prediction...";

    try {
        var response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                locality: locality,
                area: area,
                metro_distance: metroDistance,
                road_width: roadWidth
            })
        });

        var data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Prediction failed.");
        }

        result.innerText =
            "Estimated price per square yard: ₹" +
            data.predicted_price_per_sq_yard.toLocaleString("en-IN") +
            "\nEstimated total land price: ₹" +
            data.total_price.toLocaleString("en-IN");

    } catch (error) {
        result.innerText = "Error: " + error.message;
    }
});
