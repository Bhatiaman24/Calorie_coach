// Animations using GSAP
window.onload = function () {
    gsap.from(".logo img", { opacity: 0, scale: 0, duration: 1.5 });
    gsap.from(".content h1", { opacity: 0, y: -50, duration: 1.5, delay: 1 });
    gsap.from(".content p", { opacity: 0, y: 50, duration: 1.5, delay: 1.5 });
    gsap.from("#get-started-btn", { opacity: 0, y: 50, duration: 1.5, delay: 2 });
};

// Button click animation
document.getElementById("get-started-btn").addEventListener("click", function() {
    alert("Let's start calculating your daily calorie intake!");
});