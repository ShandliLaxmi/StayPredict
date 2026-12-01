
const contactForm = document.getElementById("contactForm");
const contactResult = document.getElementById("contactResult");

contactForm.addEventListener("submit", function(event) {

    event.preventDefault();

    const name = document.getElementById("name").value;

    contactResult.textContent =
        `Thank you, ${name}! Your message has been received.`;

    contactForm.reset();
});
