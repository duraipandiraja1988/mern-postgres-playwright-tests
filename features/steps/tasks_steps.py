import time

from behave import given, then, when
from playwright.sync_api import expect


def _unique(context, title):
    if not hasattr(context, "task_titles"):
        context.task_titles = {}
    if title not in context.task_titles:
        context.task_titles[title] = f"{title} {int(time.time())}"
    return context.task_titles[title]


@given('I have added a task "{title}"')
def step_task_exists(context, title):
    context.tasks_page.add_task(_unique(context, title))


@when('I add a task "{title}"')
def step_add_task(context, title):
    context.tasks_page.add_task(_unique(context, title))


@when('I complete the task "{title}"')
def step_complete_task(context, title):
    context.tasks_page.complete_task(_unique(context, title))


@when('I delete the task "{title}"')
def step_delete_task(context, title):
    context.tasks_page.delete_task(_unique(context, title))


@then('the task "{title}" should be visible')
def step_task_visible(context, title):
    expect(context.page.get_by_text(_unique(context, title))).to_be_visible()


@then('the task "{title}" should not be visible')
def step_task_hidden(context, title):
    expect(context.page.get_by_text(_unique(context, title))).to_be_hidden()


@then('the task "{title}" should be marked completed')
def step_task_completed(context, title):
    context.tasks_page.assert_task_completed(_unique(context, title))
