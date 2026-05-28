// Console message
console.log("Website Loaded Successfully");

// Welcome alert
window.onload = function () {
    console.log("Page is ready!");
};

// Function for button click
function showMessage() {
    document.getElementById("demo").innerHTML =
        "Button Clicked Successfully 🎉";
}

// Current Time Function
function showTime() {
    let time = new Date();
    document.getElementById("time").innerHTML =
        time.toLocaleTimeString();
}