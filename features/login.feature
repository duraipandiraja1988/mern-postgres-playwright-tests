Feature: Login functionality
  As a registered user
  I want to log in to Task Manager
  So that I can manage my tasks

  Background:
    Given I am on the login page

  @smoke
  Scenario: Successful login with valid credentials
    When I enter valid email and password
    And I click the login button
    Then I should see the task manager page

  @regression
  Scenario: Login fails with invalid credentials
    When I enter email "wrong@example.com" and password "wrong-password"
    And I click the login button
    Then I should see a login error message
