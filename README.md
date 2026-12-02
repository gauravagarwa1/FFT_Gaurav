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

These are Chromium/Playwright captures rendered from the repository's actual standalone HTML pages. The five malformed section-width declarations in the portfolio page have been corrected to `width: 100%`.

**Portfolio home**

![Portfolio home page](docs/screenshots/01-portfolio-home.png)

**Portfolio project section**

![Portfolio projects section](docs/screenshots/02-portfolio-projects.png)

**To-do list with sample tasks**

![To-do list active state](docs/screenshots/03-todo-list-active.png)

**To-do list pending filter**

![To-do list pending filter](docs/screenshots/04-todo-list-pending.png)

**Weather app interface**

![Weather application input screen](docs/screenshots/05-weather-app.png)

The weather screenshot shows the idle interface only. Live API lookup was not tested after the hard-coded API key was removed; configure your own key locally before testing it.

**Transition and animation exercise**

![Transition and animation exercise](docs/screenshots/06-transition-animation.png)

The to-do list currently updates its rows, but its total-task counter still displays zero after adding tasks. That issue is visible in the browser capture and remains to be fixed.

## Notes

This is a learning/practice repository. The projects are independent exercises rather than one combined application. The weather API flow has not been re-tested against a live key after the exposed key was removed.
