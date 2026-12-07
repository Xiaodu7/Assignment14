from playwright.sync_api import expect


def test_dashboard_requires_login(page, fastapi_server):
    base_url = fastapi_server.rstrip("/")
    page.goto(f"{base_url}/dashboard")

    expect(page).to_have_url(f"{base_url}/login")
    expect(page.locator("#loginForm")).to_be_visible()


def test_calculation_workflow(page, fastapi_server):
    from uuid import uuid4

    base = fastapi_server.rstrip("/")
    username = f"ui_{uuid4().hex[:10]}"
    password = "SecurePass123!"

    # Create a fresh account, then log in through the browser.
    registration = page.request.post(f"{base}/auth/register", data={
        "first_name": "Test",
        "last_name": "User",
        "email": f"{username}@example.com",
        "username": username,
        "password": password,
        "confirm_password": password,
    })
    assert registration.status == 201, registration.text()

    page.goto(f"{base}/login")
    page.locator("#username").fill(username)
    page.locator("#password").fill(password)
    page.locator("#loginForm [type=submit]").click()
    expect(page).to_have_url(f"{base}/dashboard")

    numbers = page.locator("#calcInputs")
    calculate = page.get_by_role("button", name="Calculate", exact=True)
    history = page.locator("#calculationsTable")

    # Invalid input
    numbers.fill("8")
    calculate.click()
    expect(page.locator("#errorMessage")).to_contain_text("at least two")

    # Add, browse, and read
    numbers.fill("8,2")
    calculate.click()
    expect(history.get_by_role("cell", name="10", exact=True)).to_be_visible()
    history.get_by_role("link", name="View").click()
    expect(page.locator("#calcDetails")).to_contain_text("8, 2")

    # Edit, then reload to verify the saved result
    page.locator("#editLink").click()
    expect(numbers).to_have_value("8, 2")
    numbers.fill("8,5")
    page.locator("#editCalculationForm [type=submit]").click()
    expect(page.locator("#calcDetails")).to_contain_text("8, 5")
    page.goto(f"{base}/dashboard")
    expect(history.get_by_role("cell", name="13", exact=True)).to_be_visible()

    # Delete and confirm the record stays deleted after a refresh
    page.once("dialog", lambda dialog: dialog.accept())
    history.get_by_role("button", name="Delete").click()
    expect(history).to_contain_text("No calculations found")
    page.reload()
    expect(history).to_contain_text("No calculations found")

    # Simulate a server error and verify the message shown to the user
    page.route("**/calculations", lambda route: route.fulfill(
        status=503, json={"detail": "Service temporarily unavailable"}
    ))
    numbers.fill("3,4")
    calculate.click()
    expect(page.locator("#errorMessage")).to_have_text(
        "Service temporarily unavailable"
    )
