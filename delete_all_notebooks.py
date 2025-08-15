from absl import app
from absl import logging
import time

from selenium.webdriver.common.by import By
import utils


def delete_notebooks(driver):
    """Delete all notebooks found in the NotebookLM interface.

    Args:
        driver: Selenium WebDriver instance
    """
    while True:
        dots_button = utils.wait_click_element(
            driver, By.CSS_SELECTOR, ".project-button-more"
        )
        if not dots_button:
            logging.info("No more Notebooks found, exiting...")
            break
        for i in range(2):
            delete_button = utils.wait_click_element(
                driver, By.XPATH, "//span[contains(text(), 'Delete')]"
            )


def main(argv):
    """Main function to orchestrate the notebook deletion process.

    Args:
        argv: Command line arguments (unused)

    Returns:
        bool: True when deletion process completes
    """
    del argv  # Unused.
    logging.set_verbosity(logging.INFO)

    driver = utils.create_driver()
    utils.open_notebooklm(driver)
    delete_notebooks(driver)

    utils.end_session(driver)
    return True


if __name__ == "__main__":
    app.run(main)
