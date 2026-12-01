
// Step 1: Select the form and result element

const form = document.getElementById("bookingForm");
const result = document.getElementById("result");


// Step 2: Listen for form submission

form.addEventListener("submit", async function(event) {

    // Prevent the page from refreshing
    event.preventDefault();

    // Show loading message
    result.innerHTML = "Making prediction...";

    // Step 3: Collect form data
    const formData = new FormData(form);

    const booking = Object.fromEntries(formData.entries());


    // Step 4: Convert numeric values from strings to numbers

    const numberFields = [
        "lead_time",
        "arrival_date_year",
        "arrival_date_week_number",
        "arrival_date_day_of_month",
        "stays_in_weekend_nights",
        "stays_in_week_nights",
        "adults",
        "children",
        "babies",
        "is_repeated_guest",
        "previous_cancellations",
        "previous_bookings_not_canceled",
        "booking_changes",
        "days_in_waiting_list",
        "adr",
        "required_car_parking_spaces",
        "total_of_special_requests"
    ];

    numberFields.forEach(function(field) {
        booking[field] = Number(booking[field]);
    });


    // Step 5: Send data to Flask

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/predict",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(booking)
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Prediction failed");
        }


        // Step 6: Display prediction

        result.innerHTML = `
            <h2>${data.result}</h2>

            <p>
                Cancellation Probability:
                ${data.cancellation_probability}%
            </p>

            <p>
                Decision Threshold:
                ${(data.threshold * 100).toFixed(2)}%
            </p>
        `;

    } catch(error) {

        result.innerHTML = `
            <p>Something went wrong: ${error.message}</p>
        `;

        console.error(error);
    }

});
