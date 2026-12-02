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

The public API key previously embedded in the browser source has been removed. To test the weather lookup locally, put your own OpenWeatherMap API key in the `API_KEY` constant in `Mini-Project-11 Weather Infromation App/weather.js`. Do not commit your key. For a deployed app, use a server-side proxy rather than shipping a private API key to the browser.

## Screenshot documentation

Real Chromium/Playwright screenshots were captured from the repository's actual `Portfolio.html` and `To-Do-List.html` source files. They show the current browser rendering and tested interaction states. Screenshot assets will be linked here once committed to this repository.

The portfolio exercise currently assigns fixed 100px widths to its content sections, causing narrow-column rendering on desktop. The to-do list's task counter remains at zero after adding tasks, even though the task rows appear. These are source-level issues observed during the browser check.

## Notes

This is a learning/practice repository. The projects are independent exercises rather than one combined application. External integrations, including weather lookup, need their own API/network checks before being described as fully tested.
