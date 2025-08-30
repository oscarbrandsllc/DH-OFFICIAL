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
    # Wait for options to be populated
    expect(page.locator('#leagueSelect option').nth(1)).to_be_enabled(timeout=20000)
    page.locator('#leagueSelect').select_option(index=1)

    # 3. Wait for roster to load
    roster_grid = page.locator('#rosterGrid')
    expect(roster_grid.locator('.roster-column').first).to_be_visible(timeout=20000)

    # 4. Take a screenshot of the roster grid
    roster_grid.screenshot(path='jules-scratch/verification/verification_grid.png')

    browser.close()

with sync_playwright() as playwright:
    run_verification(playwright)
