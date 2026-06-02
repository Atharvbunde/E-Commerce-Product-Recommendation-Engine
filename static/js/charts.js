new Chart(document.getElementById("categoryChart"), {
    type: "bar",
    data: {
        labels: categoryLabels,
        datasets: [{
            label: "Products",
            data: categoryValues
        }]
    }
});

new Chart(document.getElementById("popularChart"), {
    type: "bar",
    data: {
        labels: popularLabels,
        datasets: [{
            label: "Popularity Score",
            data: popularValues
        }]
    }
});
