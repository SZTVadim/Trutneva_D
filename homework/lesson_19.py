from playwright.sync_api import Page, expect

LOGIN_URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
DASHBOARD_URL = "https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index"


def login(page: Page):
    page.goto(LOGIN_URL)
    page.get_by_placeholder("Username").fill("Admin")
    page.locator("input[name='password']").fill("admin123")
    page.locator(".oxd-button").click()
    expect(page).to_have_url(DASHBOARD_URL)


def test_dashboard_marked_elements(page: Page):
    login(page)

    # 1. Search
    expect(page.get_by_placeholder("Search")).to_be_visible()

    # 2. Боковая панель
    expect(page.locator(".oxd-sidepanel-body")).to_be_visible()

    # 3. Dashboard в меню
    expect(page.get_by_role("link", name="Dashboard")).to_be_visible()

    # 4. My Actions
    expect(page.get_by_text("My Actions")).to_be_visible()
    expect(page.get_by_text("(1) Pending Self Review")).to_be_visible()

    # 5. Upgrade
    expect(page.get_by_role("button", name="Upgrade")).to_be_visible()

    # 6. Профиль пользователя
    expect(page.locator(".oxd-userdropdown-tab")).to_be_visible()

    # 7. Employees on Leave Today
    expect(page.get_by_text("Employees on Leave Today")).to_be_visible()
    expect(page.locator(".bi-gear-fill").first).to_be_visible()

    # 8. Диаграмма Employee Distribution by Sub Unit
    expect(page.get_by_text("Employee Distribution by Sub Unit")).to_be_visible()
    expect(page.get_by_text("Engineering").first).to_be_visible()
