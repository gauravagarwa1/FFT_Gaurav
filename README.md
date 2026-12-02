# FFT_Gaurav — Frontend and Web Development Practice

This repository contains standalone HTML, CSS and JavaScript exercises covering web layouts, small interactive pages, transitions and animations.

## Projects

- **Portfolio exercise** — HTML/CSS page with home, about, qualification, skills and project sections. Source: [Portfolio.html](Portfolio.html).
- **To-do list** — add, edit, delete, filter, complete and clear completed tasks. Source: [To-Do-List.html](To-Do-List.html).
- **Weather information app** — city lookup interface that requests current weather from OpenWeatherMap. Source: [Weather Information App](Mini-Project-11%20Weather%20Infromation%20App/weather.html).
- **Transition and animation exercise** — hover transitions, keyframe animations, a spinner, rotating shapes and a sliding block. Source: [Transition_Animation.html](Transition_Animation.html).
- **Other HTML/CSS practice** — login forms, layouts, grids, event pages and responsive design exercises.

## Run locally

Most exercises are standalone HTML files. Open the relevant file in a browser, keeping related CSS and JavaScript files in their original relative paths.

### Weather app configuration

The previously hard-coded public API key has been removed from the browser source. To test live weather lookup locally, replace the placeholder `YOUR_OPENWEATHERMAP_API_KEY` in `Mini-Project-11 Weather Infromation App/weather.js` with your own key. Do not commit the key. For a deployed app, use a server-side proxy instead of shipping a private API credential to the browser.

## Browser screenshots

These are real Chromium/Playwright captures made from this repository's HTML source. The portfolio shots show the existing page layout as currently implemented; the narrow content width is visible and has not been hidden or retouched.

![Portfolio home page](docs/screenshots/01-portfolio-home-actual.webp)

![Portfolio projects section](docs/screenshots/02-portfolio-projects-actual.webp)

The to-do list screenshots show two added tasks and the pending-filter state. The capture was made with an in-page local-storage shim so the standalone HTML could run in an isolated browser document; persistence across reloads was not tested.

![To-do list with tasks](docs/screenshots/03-todo-list-active-actual.webp)

![To-do list pending filter](docs/screenshots/04-todo-list-pending-filter-actual.webp)

## Notes

This is a learning/practice repository. The projects are independent exercises rather than one combined application. The weather API flow has not been re-tested against a live key after the exposed key was removed.
