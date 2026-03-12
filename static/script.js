document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("siwesForm");

  if (form) {
    form.addEventListener("submit", function (e) {
      // Simple validation: Ensure phone number is mostly digits
      const phoneInput = document.getElementById("phone").value;
      const phoneRegex = /^[0-9+\-\s()]{10,15}$/;

      if (!phoneRegex.test(phoneInput)) {
        e.preventDefault();
        alert("Please enter a valid phone number.");
        return;
      }

      // Change button text to indicate processing
      const submitBtn = document.querySelector(".btn-submit");
      submitBtn.textContent = "Submitting...";
      submitBtn.style.opacity = "0.8";
      submitBtn.style.pointerEvents = "none"; // Prevent double clicking
    });
  }
});
