const checkbox = document.getElementById("random-gen");
const container = document.getElementById("length-container");
const slider = document.getElementById("length");
const value = document.getElementById("lengthValue");

checkbox.addEventListener("change", () => {
    container.style.display = checkbox.checked ? "block" : "none";
});

slider.addEventListener("input", () => {
    value.textContent = slider.value;
});