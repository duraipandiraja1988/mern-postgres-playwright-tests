from behave import given, then, when

from pages.login_page import LoginPage
from pages.tasks_page import TasksPage
from utils.config import Config


@given("I am on the login page")
def step_open_login(context):
    context.login_page = LoginPage(context.page)
    context.login_page.open()


@given("I am logged in with valid credentials")
def step_logged_in(context):
    context.login_page = LoginPage(context.page)
    context.login_page.open()
    context.login_page.login()
    context.login_page.assert_login_successful()
    context.tasks_page = TasksPage(context.page)


@when("I enter valid email and password")
def step_valid_credentials(context):
    context.login_page.email_input.fill(Config.EMAIL)
    context.login_page.password_input.fill(Config.PASSWORD)


@when('I enter email "{email}" and password "{password}"')
def step_credentials(context, email, password):
    context.login_page.email_input.fill(email)
    context.login_page.password_input.fill(password)


@when("I click the login button")
def step_click_login(context):
    context.login_page.login_button.click()


@then("I should see the task manager page")
def step_assert_logged_in(context):
    context.login_page.assert_login_successful()


@then("I should see a login error message")
def step_assert_login_error(context):
    context.login_page.assert_login_failed()
