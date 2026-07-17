import pytest


def test_sample_home_page(pages):
    """Sample test: Go to home page and check Sign In button is visible"""
    pages["home"].go_to_home(pages["base_url"])
    pages["home"].click_sign_in_top_nav()
    assert pages["home"].welcome_sign_in_btn.is_visible(), "Welcome Sign In button should be visible"
