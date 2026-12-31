"""Northgate Trading tests. K01 to K05 each target one fault from docs/CASE_FACTS.md."""
import pytest
from playwright.sync_api import Page, expect


def test_k00_dashboard_opens(page: Page):
    page.goto("/")
    expect(page.get_by_role("heading", name="Northgate Trading")).to_be_visible()
    expect(page.get_by_test_id("trading")).to_have_text("Closed")


def test_k01_every_server_is_updated(page: Page):
    # 1. Open the dashboard: "/"
    # 2. Click the button "Deploy version 2.0"
    # 3. Check that all 8 "version" cells say 2.0
    page.goto("/")
    page.get_by_role("button", name="Deploy version 2.0").click()
    expect(page.get_by_test_id("version")).to_have_text(["2.0"] * 8)


@pytest.mark.parametrize("number", range(1, 9))
def test_k02_order_stops_at_its_size(page: Page, number):
    # This runs 8 times, once for each server.
    # 1. Open the dashboard, deploy version 2.0, and click "Open trading"
    # 2. In "Choose server", select f"Server {number}"
    # 3. Fill Shares with 100 and click "Send order"
    # 4. Check that the "bought" cell says 100
    page.goto("/")
    page.get_by_role("button", name="Deploy version 2.0").click()
    page.get_by_role("button", name="Open trading").click()
    page.get_by_label("Choose server").select_option(f"Server {number}")
    page.get_by_label("Shares").fill("100")
    page.get_by_role("button", name="Send order").click()
    expect(page.get_by_test_id("bought")).to_have_text("100")


def test_k03_old_program_never_runs(page: Page):
    # 1. Open the dashboard, deploy version 2.0, and click "Open trading"
    # 2. Click "Remove version 2.0"
    # 3. Send an order for 100 shares on Server 1
    # 4. Check that an alert says the order was refused
    # 5. Check that the page lists no orders
    page.goto("/")
    page.get_by_role("button", name="Deploy version 2.0").click()
    page.get_by_role("button", name="Open trading").click()
    page.get_by_role("button", name="Remove version 2.0").click()
    page.get_by_label("Choose server").select_option("Server 1")
    page.get_by_label("Shares").fill("100")
    page.get_by_role("button", name="Send order").click()
    expect(page.get_by_role("alert")).to_contain_text("Order refused")
    expect(page.get_by_test_id("order")).to_have_count(0)


def test_k04_warning_blocks_trading(page: Page):
    # 1. Open the dashboard and do NOT deploy
    # 2. Click "Open trading"
    # 3. Check that an alert says "Old program found"
    # 4. Check that trading is still Closed
    page.goto("/")
    page.get_by_role("button", name="Open trading").click()
    expect(page.get_by_role("alert")).to_contain_text("Old program found")
    expect(page.get_by_test_id("trading")).to_have_text("Closed")


def test_k05_trading_stops_at_the_limit(page: Page):
    # 1. Open the dashboard, deploy version 2.0, and click "Open trading"
    # 2. Send an order for 50000 shares on Server 1 (50,000 x $50 = $2,500,000)
    # 3. Check that the position is $2,000,000, not more
    # 4. Check that trading is Stopped
    page.goto("/")
    page.get_by_role("button", name="Deploy version 2.0").click()
    page.get_by_role("button", name="Open trading").click()
    page.get_by_label("Choose server").select_option("Server 1")
    page.get_by_label("Shares").fill("50000")
    page.get_by_role("button", name="Send order").click()
    expect(page.get_by_test_id("position")).to_have_text("$2,000,000")
    expect(page.get_by_test_id("trading")).to_have_text("Stopped")
