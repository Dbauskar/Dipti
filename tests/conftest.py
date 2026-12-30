
import os
import re
import base64

from pathlib import Path

import pytest

from playwright.sync_api import sync_playwright
from pytest_html import extras as html_extras
from pytest_metadata.plugin import metadata_key

from config.settings import Settings


# ==================================================
# FIXTURE 1: Playwright Instance
# ==================================================

@pytest.fixture(scope="session")
def playwright_instance():

    with sync_playwright() as playwright:
        yield playwright


# ==================================================
# FIXTURE 2: Browser
# ==================================================

@pytest.fixture(scope="session")
def browser(playwright_instance):

    browser_type = getattr(
        playwright_instance,
        Settings.BROWSER
    )

    browser = browser_type.launch(
        headless=Settings.HEADLESS,
        slow_mo=1000
    )

    yield browser

    browser.close()


# ==================================================
# FIXTURE 3: Page
# ==================================================

@pytest.fixture(scope="function")
def page(browser):

    context = browser.new_context(
        viewport={"width": 1920, "height": 1080}
    )

    page = context.new_page()

    page.set_default_timeout(Settings.TIMEOUT)

    yield page

    context.close()


# ==================================================
# PYTEST SESSION HOOKS
# ==================================================

def pytest_sessionstart(session):

    print("\n[HOOK] Pytest session started")


def pytest_runtest_setup(item):

    print(f"\n[HOOK] Setup phase: {item.nodeid}")


def pytest_runtest_teardown(item, nextitem):

    print(f"\n[HOOK] Teardown phase: {item.nodeid}")


def pytest_sessionfinish(session, exitstatus):

    print(
        f"\n[HOOK] Pytest session finished. "
        f"Exit status: {exitstatus}"
    )


# ==================================================
# HTML REPORT TITLE
# ==================================================

def pytest_html_report_title(report):

    report.title = "SauceDemo Automation Execution Report"


# ==================================================
# HTML REPORT ENVIRONMENT METADATA
# ==================================================

def pytest_configure(config):

    metadata = config.stash[metadata_key]

    metadata["Application"] = "SauceDemo"

    metadata["Application URL"] = Settings.BASE_URL

    metadata["Browser"] = Settings.BROWSER

    metadata["Headless Mode"] = str(Settings.HEADLESS)

    metadata["Framework"] = "Playwright + Pytest"


# ==================================================
# CUSTOM HTML REPORT SUMMARY
# ==================================================

def pytest_html_results_summary(
    prefix,
    summary,
    postfix
):

    prefix.extend([
        "<p><strong>Project:</strong> SauceDemo Automation</p>",
        "<p><strong>Framework:</strong> Playwright with Python</p>",
        "<p><strong>Reporting:</strong> pytest-html</p>"
    ])


# ==================================================
# FAILURE SCREENSHOT AND HTML ATTACHMENT HOOK
# ==================================================

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield

    report = outcome.get_result()

    # Process only actual test execution failures
    if report.when == "call" and report.failed:

        # Retrieve page fixture
        page = item.funcargs.get("page")

        # Get existing report attachments
        report_extras = getattr(
            report,
            "extras",
            []
        )

        # Attach test identifier
        report_extras.append(
            html_extras.text(
                item.nodeid,
                name="Test Identifier"
            )
        )

        # Attach failure details
        report_extras.append(
            html_extras.text(
                str(report.longrepr),
                name="Failure Details"
            )
        )

        if page is not None:

            # Attach current browser URL
            report_extras.append(
                html_extras.text(
                    page.url,
                    name="Failed Page URL"
                )
            )

            # Create screenshot directory
            screenshot_dir = (
                Path("reports") / "screenshots"
            )

            screenshot_dir.mkdir(
                parents=True,
                exist_ok=True
            )

            # Generate safe test filename
            test_name = re.sub(
                r"[^A-Za-z0-9_.-]+",
                "_",
                item.nodeid
            )

            # Identify current xdist worker
            worker_id = os.getenv(
                "PYTEST_XDIST_WORKER",
                "master"
            )

            # Generate worker-specific screenshot path
            screenshot_path = (
                screenshot_dir /
                f"{worker_id}_{test_name}.png"
            )

            try:

                # Capture screenshot
                screenshot_bytes = page.screenshot(
                    path=str(screenshot_path),
                    full_page=True
                )

                # Convert screenshot bytes to Base64
                screenshot_base64 = (
                    base64.b64encode(
                        screenshot_bytes
                    ).decode("ascii")
                )

                # Attach screenshot to HTML report
                report_extras.append(
                    html_extras.png(
                        screenshot_base64,
                        name="Failure Screenshot"
                    )
                )

            except Exception as exc:

                report_extras.append(
                    html_extras.text(
                        str(exc),
                        name="Screenshot Capture Error"
                    )
                )

        # Save attachments to report
        setattr(report, "extras", report_extras)
