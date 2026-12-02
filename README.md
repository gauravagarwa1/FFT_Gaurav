# FFT_Gaurav — Frontend and Web Development Practice

This repository contains standalone HTML, CSS and JavaScript exercises covering web layouts, small interactive pages, transitions and animations.

## Projects

- **Portfolio exercise** — HTML/CSS page with home, about, qualification, skills and project sections. Source: [Portfolio.html](Portfolio.html).
- **To-do list** — add, edit, delete, filter, complete and clear completed tasks. Source: [To-Do-List.html](To-Do-List.html).
- **Weather information app** — city lookup interface that requests weather data from an external API. Source: [Weather Information App](Mini-Project-11%20Weather%20Infromation%20App/weather.html).
- **Transition and animation exercise** — hover transitions, keyframe animations, a spinner, rotating shapes and a sliding block. Source: [Transition_Animation.html](Transition_Animation.html).
- **Other HTML/CSS practice** — login forms, layouts, grids, event pages and responsive design exercises.

## Run locally

Most exercises are standalone HTML files. Open the relevant file in a browser, keeping related CSS and JavaScript files in their original relative paths.

For the weather app, open the HTML file from its project folder. Live results depend on the API configuration in `weather.js` and a working network/API account. Do not publish API keys in a public repository; use a server-side proxy or a restricted key instead.

## Screenshot documentation

A local Chromium/Playwright capture was made from the repository's actual `Portfolio.html` and `To-Do-List.html` source files. The captures demonstrate the current browser rendering and interaction states. The screenshot assets are not yet committed in this repository, so no broken image links are included here.

The portfolio exercise currently assigns fixed 100px widths to its content sections, causing narrow-column rendering on desktop. The to-do list's task counter remains at zero after adding tasks, even though the task rows appear. These are source-level issues visible during the browser check.

## Notes

This is a learning/practice repository. The projects are independent exercises rather than one combined application. External integrations, including weather lookup, need their own API/network checks before being described as fully tested.
