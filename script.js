let currentDate = new Date();
let selectedDay = null;

function generateCalendar() {

    const calendar = document.getElementById("calendar");
    calendar.innerHTML = "";

    const year = currentDate.getFullYear();
    const month = currentDate.getMonth();

    const today = new Date();

    let firstDay = new Date(year, month, 1).getDay();
    firstDay = (firstDay === 0) ? 6 : firstDay - 1;

    const daysInMonth = new Date(year, month + 1, 0).getDate();

    document.getElementById("monthYear").innerText =
        currentDate.toLocaleString("fr-FR", { month: "long", year: "numeric" });

    // Cases vides avant le 1er jour
    for (let i = 0; i < firstDay; i++) {
        calendar.innerHTML += `<div></div>`;
    }

    // Jours du mois
    for (let d = 1; d <= daysInMonth; d++) {

        let className = "day";

        if (
            d === today.getDate() &&
            month === today.getMonth() &&
            year === today.getFullYear()
        ) {
            className += " today";
        }

        calendar.innerHTML += `<div class="${className}" onclick="selectDay(${d})">${d}</div>`;
    }
}

function selectDay(day) {

    selectedDay = day;

    document.querySelectorAll(".day").forEach(d => d.classList.remove("selected"));

    const days = document.querySelectorAll(".day");

    days.forEach(d => {
        if (d.innerText == day) {
            d.classList.add("selected");
        }
    });

    showEvents(day);
}

function previousMonth() {
    currentDate.setMonth(currentDate.getMonth() - 1);
    generateCalendar();
}

function nextMonth() {
    currentDate.setMonth(currentDate.getMonth() + 1);
    generateCalendar();
}

async function showEvents(day) {

    const eventList = document.getElementById("eventList");
    eventList.innerHTML = "Chargement...";

    try {

        const response = await fetch("events.json");
        const events = await response.json();

        const year = currentDate.getFullYear();
        const month = currentDate.getMonth() + 1;

        const key = year + "-" + month + "-" + day;

        if (!events[key]) {
            eventList.innerHTML = "<p>Rien n'est prévu à ce jour.</p>";
            return;
        }

        eventList.innerHTML = "";

        events[key].forEach(event => {

            eventList.innerHTML += `
                <div class="event">
                    <h3>${event.title}</h3>
                    <img src="${event.image}">
                    <p>${event.description}</p>
                </div>
            `;
        });

    } catch (error) {
        eventList.innerHTML = "<p>Impossible de charger les événements.</p>";
        console.error(error);
    }
}

generateCalendar();