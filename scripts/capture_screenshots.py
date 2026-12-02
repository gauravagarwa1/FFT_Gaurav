from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "screenshots"
OUTPUT.mkdir(parents=True, exist_ok=True)

PORTFOLIO = ROOT / "Portfolio.html"
TODO = ROOT / "To-Do-List.html"
WEATHER = ROOT / "Mini-Project-11 Weather Infromation App" / "weather.html"
TRANSITIONS = ROOT / "Transition_Animation.html"

LOCAL_STORAGE_SHIM = """
const saved = new Map();
Object.defineProperty(window, "localStorage", {
  configurable: true,
  value: {
    getItem: (key) => saved.has(key) ? saved.get(key) : null,
    setItem: (key, value) => saved.set(key, String(value)),
    removeItem: (key) => saved.delete(key),
    clear: () => saved.clear(),
  },
});
"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)

    page.goto(PORTFOLIO.as_uri(), wait_until="domcontentloaded")
    page.screenshot(path=str(OUTPUT / "01-portfolio-home.png"), full_page=True)
    page.locator("#project-link").screenshot(path=str(OUTPUT / "02-portfolio-projects.png"))

    page.add_init_script(LOCAL_STORAGE_SHIM)
    page.goto(TODO.as_uri(), wait_until="domcontentloaded")
    page.locator("#task").fill("Review JavaScript fundamentals")
    page.get_by_role("button", name="Add").click()
    page.locator("#task").fill("Practice SQL joins")
    page.get_by_role("button", name="Add").click()
    page.locator("#taskList li input[type=checkbox]").first.check()
    page.screenshot(path=str(OUTPUT / "03-todo-list-active.png"), full_page=True)
    page.get_by_role("button", name="Pending").click()
    page.screenshot(path=str(OUTPUT / "04-todo-list-pending.png"), full_page=True)

    page.goto(WEATHER.as_uri(), wait_until="domcontentloaded")
    page.screenshot(path=str(OUTPUT / "05-weather-app.png"), full_page=True)

    page.goto(TRANSITIONS.as_uri(), wait_until="domcontentloaded")
    page.screenshot(path=str(OUTPUT / "06-transition-animation.png"), full_page=True)

    browser.close()

print("Captured six screenshots from the repository's actual standalone HTML exercises.")
