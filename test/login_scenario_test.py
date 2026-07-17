import os
import pytest


@pytest.mark.positive
@pytest.mark.login
def test_successful_login(pages):
    """UI-001 - Successful login with valid credentials"""
    username = os.getenv("USERNAME")
    password = os.getenv("PASSWORD")

    pages["home"].go_to_home(pages["base_url"])
    pages["home"].click_sign_in_top_nav()
    pages["home"].click_welcome_sign_in()
    pages["signin"].fill_email(username)
    pages["signin"].fill_password(password)
    pages["signin"].ensure_remember_me_selected()
    pages["signin"].click_sign_in()

    pages["signin"].account_nav_btn.wait_for(state="visible", timeout=10000)
    assert pages["signin"].is_signed_in(), "Account nav button should be visible after successful login"


@pytest.mark.negative
@pytest.mark.login
def test_login_with_wrong_password(pages):
    """UI-002 - Login attempt with valid email and incorrect password shows error"""
    username = os.getenv("USERNAME")

    pages["home"].go_to_home(pages["base_url"])
    pages["home"].click_sign_in_top_nav()
    pages["home"].click_welcome_sign_in()
    pages["signin"].fill_email(username)
    pages["signin"].fill_password(os.getenv("INCORRECT_PASSWORD", "WrongPassword!99"))
    pages["signin"].ensure_remember_me_selected()
    pages["signin"].click_sign_in()

    pages["signin"].error_message.wait_for(state="visible", timeout=5000)
    assert pages["signin"].is_login_error_displayed(), "Error message should be visible for invalid credentials"


@pytest.mark.negative
@pytest.mark.login
def test_login_with_valid_email_only(pages):
    """UI-003 - Login attempt with valid email but no password shows password-required validation"""
    username = os.getenv("USERNAME")

    pages["home"].go_to_home(pages["base_url"])
    pages["home"].click_sign_in_top_nav()
    pages["home"].click_welcome_sign_in()
    pages["signin"].fill_email(username)
    pages["signin"].click_sign_in()

    pages["signin"].password_required_error.wait_for(state="visible", timeout=5000)
    assert pages["signin"].is_password_required_error_displayed(), \
        "Password required validation error should be visible when password is omitted"
