# FFT_Gaurav — Frontend and Web Development Practice

This repository contains standalone HTML, CSS and JavaScript exercises covering web layouts, small interactive pages, transitions and animations.

## Browser screenshots

Screenshots below were captured from the repository's page markup in Chromium at desktop and mobile viewport sizes. They document the current rendering, including layout issues that are present in the source.

### Portfolio exercise

![Portfolio home page](docs/screenshots/01-portfolio-home.jpg)

![Portfolio projects section](docs/screenshots/02-portfolio-projects.jpg)

Source: [Portfolio.html](Portfolio.html)

**Observation:** The current CSS assigns fixed 100px widths to the portfolio sections, so the page content appears as a narrow column on a desktop viewport. The screenshots intentionally show the source as it currently renders.

### To-do list interaction

![To-do list with two tasks, one completed](docs/screenshots/03-todo-list-demo.jpg)

Source: [To-Do-List.html](To-Do-List.html)

The capture was taken after adding two tasks and marking “Review Java arrays” complete. The displayed task count is two. The page stores its list in browser local storage.

### Weather information app

![Weather app initial state](docs/screenshots/04-weather-app-idle.jpg)

![Weather app mobile layout](docs/screenshots/06-weather-app-mobile.jpg)

Source: [Weather Information App](Mini-Project-11%20Weather%20Infromation%20App/weather.html)

These are initial-state captures only. No city lookup was submitted and no live weather data is shown. A working API/network connection is required to demonstrate weather results.

### CSS transitions and animations

![Transition and animation exercise](docs/screenshots/05-transition-animation.jpg)

Source: [Transition_Animation.html](Transition_Animation.html)

The screenshot records one frame of the animation page after it had been running briefly.

## Projects in this repository

- **Portfolio exercise:** HTML/CSS page with home, about, qualification, skills and project sections.
- **To-do list:** add, edit, delete, filter, complete and clear completed tasks.
- **Weather information app:** city lookup interface that requests weather data from an external API.
- **Transition and animation exercise:** hover transitions, keyframe animations, a spinner, rotating shapes and a sliding block.
- **Other HTML/CSS practice:** login forms, layouts, grids, event pages and responsive design exercises.

## Run locally

Most exercises are standalone HTML files. Open the relevant file in a browser, keeping related CSS and JavaScript files in their original relative paths.

For the weather app, open the HTML file from its project folder. Live results depend on the API configuration in `weather.js` and a working network/API account. Do not publish API keys in a public repository; use an environment-backed proxy or a restricted key instead.

## Notes

This is a learning/practice repository. The projects are independent exercises rather than one combined application. The screenshots are visual documentation of current source behaviour, not a claim that every external integration has been tested.
