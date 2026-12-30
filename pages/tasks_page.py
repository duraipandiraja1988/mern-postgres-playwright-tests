from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class TasksPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.new_task_input = page.get_by_test_id("new-task-input")
        self.add_task_button = page.get_by_test_id("add-task-button")
        self.task_items = page.get_by_test_id("task-item")
        self.logout_button = page.get_by_test_id("logout-button")

    def add_task(self, title: str) -> None:
        self.new_task_input.fill(title)
        self.add_task_button.click()
        expect(self.page.get_by_text(title)).to_be_visible()

    def task_row(self, title: str):
        return self.task_items.filter(has_text=title)

    def complete_task(self, title: str) -> None:
        self.task_row(title).get_by_test_id("task-checkbox").check()

    def delete_task(self, title: str) -> None:
        self.task_row(title).get_by_test_id("delete-task-button").click()
        expect(self.page.get_by_text(title)).to_be_hidden()

    def assert_task_completed(self, title: str) -> None:
        expect(self.task_row(title).get_by_test_id("task-checkbox")).to_be_checked()

    def logout(self) -> None:
        self.logout_button.click()
