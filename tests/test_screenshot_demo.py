def test_failure_screenshot(page):
    
    page.set_content("""
        <html>
            <head>
                <title>Screenshot Demo</title>
            </head>

            <body>
                <h1>Welcome to Playwright</h1>
            </body>
        </html>
    """)

    # This assertion is intentionally incorrect
    assert page.title() == "Wrong Title"