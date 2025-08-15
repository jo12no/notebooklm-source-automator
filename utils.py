from absl import app
from absl import logging
import undetected_chromedriver as uc
import time
import os

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains

import config


def create_driver():
    """Create and configure a Chrome WebDriver instance.

    Returns:
        WebDriver or False: Chrome WebDriver instance if successful, False on error
    """
    try:
        options = uc.ChromeOptions()
        options.add_argument(f"--user-data-dir={config.User.USER_DATA_DIR}")
        options.add_argument(f"--profile-directory={config.User.PROFILE_DIRECTORY}")

        driver = uc.Chrome(options=options)

        return driver
    except Exception as e:
        logging.error(f"Error creating driver: {e}")
        return False


def wait_click_element(driver, locator_type, target):
    """Wait for an element to be present and click it.

    Args:
        driver: Selenium WebDriver instance
        locator_type: Selenium locator type (XPATH, CLASS_NAME, ID, etc.)
        target (str): The locator string to find the element

    Returns:
        bool: True if element was found and clicked, False otherwise
    """
    # locator_type = XPATH, CLASS_NAME or ID
    try:
        element = WebDriverWait(driver, config.Constants.ELEMENT_TIMEOUT).until(
            EC.presence_of_element_located((locator_type, target))
        )
    except Exception as e:
        logging.error(f"Error finding element {target}: {e}")
        return False

    ActionChains(driver).move_to_element(element).click().perform()
    time.sleep(1)
    return True


def open_notebooklm(driver):
    """Navigate to the NotebookLM website.

    Args:
        driver: Selenium WebDriver instance
    """
    logging.info("Navigating to NotebookLM")
    driver.get("https://notebooklm.google.com/?pli=1")


def end_session(driver):
    """End the browser session and log the final URL.

    Args:
        driver: Selenium WebDriver instance
    """
    time.sleep(2)
    logging.info(f"Notebook URL: {driver.current_url}")
    driver.quit()
    logging.info("Success - session closed.")
