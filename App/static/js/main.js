// filepath: d:\self learn python\Flask Learning\App\static\js\main.js
document.addEventListener('DOMContentLoaded', function() {
    // Your JavaScript code here
    console.log('Dashboard loaded');
    
    // Example: Add click handlers to navbar items
    const navLinks = document.querySelectorAll('.navbar a');
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            console.log('Clicked:', this.textContent);
        });
    });
});