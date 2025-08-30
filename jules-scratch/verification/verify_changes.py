from playwright.sync_api import sync_playwright, expect
import os

def run_verification(playwright):
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()

    # Get the absolute path to the HTML file
    file_path = os.path.abspath('DH-O/rosters/rosters.html')
    page.goto(f'file://{file_path}')

    # 1. Input username and fetch rosters
    page.locator('#usernameInput').fill('The_Oracle')
    page.locator('#fetchRostersButton').click()

    # 2. Wait for league select to be ready and select a league
    expect(page.locator('#leagueSelect')).to_be_enabled()
    expect(page.locator('#leagueSelect option').nth(1)).to_be_enabled(timeout=20000)
    page.locator('#leagueSelect').select_option(index=1)

    # 3. Wait for roster to load
    expect(page.locator('#rosterGrid .roster-column').first).to_be_visible(timeout=20000)

    # 4. Screenshot 1: Initial state
    header = page.locator('.app-header')
    header.screenshot(path='jules-scratch/verification/clear_buttons_initial.png')

    # 5. Click a filter and take screenshot 2
    page.locator('.filter-btn[data-position="QB"]').click()
    header.screenshot(path='jules-scratch/verification/clear_buttons_filter_active.png')

    # 6. Clear filter, select a second team, and take screenshot 3
    page.locator('#clearFiltersButton').click()
    # Click the second checkbox, since the first (user's team) is already selected
    page.locator('.team-compare-checkbox').nth(1).click()
    header.screenshot(path='jules-scratch/verification/clear_buttons_preview_active.png')

    browser.close()

with sync_playwright() as playwright:
    run_verification(playwright)
