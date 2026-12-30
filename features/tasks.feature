Feature: Task management
  As a logged-in user
  I want to manage my tasks
  So that I can track my work

  Background:
    Given I am logged in with valid credentials

  @smoke
  Scenario: Add a new task
    When I add a task "BDD smoke task"
    Then the task "BDD smoke task" should be visible

  @regression
  Scenario: Complete and delete a task
    Given I have added a task "BDD regression task"
    When I complete the task "BDD regression task"
    Then the task "BDD regression task" should be marked completed
    When I delete the task "BDD regression task"
    Then the task "BDD regression task" should not be visible
