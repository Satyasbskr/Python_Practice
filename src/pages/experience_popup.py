from playwright.sync_api import Page, Locator, TimeoutError as PlaywrightTimeoutError


class ExperiencePopup:
    """Handles the intermittent 'Improving Your Experience' privacy notice modal."""

    TITLE = "Improving Your Experience"
    BODY_TEXT = "To provide and personalize our offerings, make recommendations, detect and prevent fraud,"

    def __init__(self, page: Page):
        self.page = page
        self.dialog: Locator = page.get_by_role("dialog", name=self.TITLE)
        self.close_btn: Locator = self.dialog.get_by_role("button", name="Close modal dialog")

    def is_displayed(self, timeout: int = 3000) -> bool:
        try:
            self.dialog.wait_for(state="visible", timeout=timeout)
        except PlaywrightTimeoutError:
            return False
        return self.BODY_TEXT in self.dialog.inner_text()

    def dismiss(self, timeout: int = 3000) -> bool:
        """Closes the popup if present. Safe to call unconditionally; never raises."""
        if not self.is_displayed(timeout=timeout):
            return False
        self.close_btn.click()
        self.dialog.wait_for(state="hidden", timeout=timeout)
        return True
