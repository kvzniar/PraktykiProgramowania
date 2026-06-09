import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By


class TestCase(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Safari()

    def tearDown(self):
        self.driver.close()


class InputTesting(TestCase):

    BLOG_URL = (
        "https://web.usos.pwr.edu.pl/kontroler.php"
        "?_action=logowaniecas/index"
    )
    INPUT_NAME = "username"
    CLEAR_BUTTON_NAME = "clear"  # nazwa/id przycisku

    def test_input_value(self):
        self.driver.get(self.BLOG_URL)

        try:
            login_box = self.driver.find_element(by=By.NAME, value=self.INPUT_NAME)
        except Exception:
            self.fail("Login input not found!")

        login_box.send_keys("your_username")
        input_value = login_box.get_attribute("value")
        self.assertEqual("your_username", input_value)

    def test_clear_button(self):
        self.driver.get(self.BLOG_URL)

        try:
            login_box = self.driver.find_element(by=By.NAME, value=self.INPUT_NAME)
        except Exception:
            self.fail("Login input not found!")

        # wpisz cos w pole
        login_box.send_keys("your_username")

        # z
        try:
            button = self.driver.find_element(by=By.NAME, value=self.CLEAR_BUTTON_NAME)
        except Exception:
            self.fail("Clear button not found!")

        button.click()

        #czy pole jest puste po kliknieciu
        input_value = login_box.get_attribute("value")
        self.assertEqual("", input_value)


if __name__ == "__main__":
    unittest.main()
