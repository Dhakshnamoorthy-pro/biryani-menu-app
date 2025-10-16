const button = document.getElementById('surpriseBtn');
const text = document.getElementById('surpriseText');

const dishes = [
    "Try Chicken Biryani today!",
    "Mutton Biryani is a must-try!",
    "Veg Biryani is healthy and tasty!",
    "Paneer Biryani for a cheesy delight!"
];

button.addEventListener('click', () => {
    const randomDish = dishes[Math.floor(Math.random() * dishes.length)];
    text.textContent = randomDish;
});
