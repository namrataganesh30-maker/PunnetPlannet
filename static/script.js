let bloodData = {};
let countryLookup = {};
let chart1 = null;
let chart2 = null;
let worldChart = null;

async function loadCSV() {
    const response = await fetch("/static/blood_data.csv");
    const text = await response.text();
    parseCSV(text);
    populateCountryList();
    loadWorldChart();
}

function parseCSV(data) {
    const rows = data.split("\n").slice(1);

    rows.forEach(row => {
        if (!row.trim()) return;

        const cols = row.split(",");

        const country = cols[0].trim();
        const lowerCountry = country.toLowerCase();

        bloodData[country] = {
            population: Number(cols[1]),
            values: cols.slice(2).map(Number)
        };

        countryLookup[lowerCountry] = country;
    });
}

function populateCountryList() {
    const datalist = document.getElementById("countryList");

    Object.keys(bloodData).forEach(country => {
        const option = document.createElement("option");
        option.value = country;
        datalist.appendChild(option);
    });
}

function createChart(canvasId, values, label) {
    return new Chart(document.getElementById(canvasId), {
        type: "pie",
        data: {
            labels: ["O+","A+","B+","AB+","O-","A-","B-","AB-"],
            datasets: [{
                data: values,
                backgroundColor: [
                    "#ff6384",
                    "#36a2eb",
                    "#ffce56",
                    "#4bc0c0",
                    "#9966ff",
                    "#ff9f40",
                    "#8dd1e1",
                    "#d4a6c8"
                ]
            }]
        },
        options: {
            responsive: true,
            plugins: {
                title: {
                    display: true,
                    text: label,
                    font: {
                        size: 20
                    }
                },
                legend: {
                    position: "bottom",
                    labels: {
                        font: {
                            size: 14
                        },
                        padding: 15
                    }
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return context.label + ": " + context.raw + "%";
                        }
                    }
                }
            }
        }
    });
}

function loadWorldChart() {
    const world = bloodData["World"];

    document.getElementById("worldPopulation").innerText =
        "Population: " + world.population.toLocaleString();

    worldChart = createChart("worldChart", world.values, "World");
}

function loadCountry(num) {
    const inputId = num === 1 ? "country1Input" : "country2Input";
    const chartId = num === 1 ? "chart1" : "chart2";
    const popId = num === 1 ? "pop1" : "pop2";

    const userInput = document.getElementById(inputId).value.trim().toLowerCase();

    const properName = countryLookup[userInput];

    if (!properName) {
        alert("Country not found. Check spelling.");
        return;
    }

    const country = bloodData[properName];

    document.getElementById(popId).innerText =
        "Population: " + country.population.toLocaleString();

    if (num === 1 && chart1) chart1.destroy();
    if (num === 2 && chart2) chart2.destroy();

    if (num === 1) {
        chart1 = createChart(chartId, country.values, properName);
    } else {
        chart2 = createChart(chartId, country.values, properName);
    }
}

loadCSV();