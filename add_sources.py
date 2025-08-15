# include a flag to optionally use the standard chromedriver, w/ force login
# option to add add to existing notebook
from absl import app
from absl import logging
import time

from urllib.parse import urlparse

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import utils
import config

from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains


def check_login_status(driver):
    """Check if user is logged in by examining the page title."""
    title = driver.title.lower()
    return "sign in" not in title


def handle_login_flow(driver):
    """Handle the login flow if user is not logged in."""
    if check_login_status(driver):
        logging.info("User is already logged in.")
        return True

    logging.warning("User is not logged in. Please log in to continue.")
    logging.info("Waiting for login... Please log in in the browser window.")

    max_wait_time = 300  # 5 minutes
    wait_interval = 5  # Check every 5 seconds
    elapsed_time = 0

    while elapsed_time < max_wait_time:
        time.sleep(wait_interval)
        elapsed_time += wait_interval

        if check_login_status(driver):
            logging.info("Login detected! Continuing with the script.")
            time.sleep(10)
            return True

        logging.info(
            f"Still waiting for login... ({elapsed_time}/{max_wait_time}s elapsed)"
        )

    logging.error("Login timeout reached. Exiting script.")
    driver.quit()
    return False


def find_create_button(driver):
    """Find and click the create button on the NotebookLM interface.

    Args:
        driver: Selenium WebDriver instance

    Returns:
        bool: True if create button was found and clicked successfully, False otherwise
    """
    create_new_button = utils.wait_click_element(
        driver, By.CLASS_NAME, "create-new-label"
    )

    if not create_new_button:  # no existing dashboards
        try:
            create_new_button = utils.wait_click_element(
                driver, By.CLASS_NAME, "create-button"
            )
        except Exception as e:
            logging.error(f"Unable to find create button: {e}")
            driver.quit()
            return False
    return True


def process_sources():
    """Read and process sources from the configured file.

    Returns:
        set: A set of valid URL sources from the file
    """
    sources = set()
    with open(config.Constants.FILE_PATH) as f:
        for i, source in enumerate(f.readlines()):
            try:
                logging.info(f"Ingested: #{i+1} | {source.strip()}")
                if i + 1 == config.Constants.SOURCE_CAP:
                    logging.warning(
                        f"More than {config.Constants.SOURCE_CAP} sources: Exiting."
                    )
                    break
                if source.strip() and is_url(source.strip()):
                    sources.add(source.strip())
                else:
                    logging.warning(f"Couldn't process {source}")
            except Exception as e:
                logging.error(f"Error processing source: {e}")
    return sources


def is_url(source):
    """Validate if a string is a properly formatted URL.

    Args:
        source (str): The string to validate as a URL

    Returns:
        bool: True if the string is a valid URL, False otherwise
    """
    try:
        u = urlparse(source)
        return u.scheme in {"http", "https"} and bool(u.netloc)
    except Exception:
        logging.warning(f"Error adding URL, check formatting: {source}")
        return False


def add_source(driver, source):
    """Add a source URL to the NotebookLM notebook.

    Args:
        driver: Selenium WebDriver instance
        source (str): The URL to add as a source

    Returns:
        bool: True if source was added successfully, False otherwise
    """
    try:
        if "youtube.com/watch" in source:
            youtube_chip = utils.wait_click_element(
                driver, By.XPATH, "//mat-chip[contains(., 'YouTube')]"
            )

            if not youtube_chip:
                logging.error(f"Failed to find YouTube chip for {source}")
                return False

            text_field = WebDriverWait(driver, config.Constants.ELEMENT_TIMEOUT).until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "input.mat-mdc-input-element")
                )  # Wait for element to be clickable instead of just present
            )
        else:
            website_chip = utils.wait_click_element(
                driver, By.XPATH, "//mat-chip[contains(., 'Website')]"
            )
            if not website_chip:
                logging.error(f"Failed to find Website chip for {source}")
                return False

            text_field = WebDriverWait(driver, config.Constants.ELEMENT_TIMEOUT).until(
                EC.element_to_be_clickable(
                    (By.CLASS_NAME, "mat-mdc-input-element")
                )  # Wait for element to be clickable instead of just present
            )

        # Wait a bit longer for the input field to appear
        time.sleep(2)

    except Exception as e:
        logging.error(f"Error finding elements for {source}: {e}")
        return False

    text_field.send_keys(source)

    insert_button = utils.wait_click_element(
        driver, By.XPATH, "//span[contains(text(), 'Insert')]"
    )
    add_source_button = utils.wait_click_element(
        driver, By.CSS_SELECTOR, ".add-source-button"
    )

    time.sleep(4)
    return True


def main(argv):
    """Main function to orchestrate the source addition process.

    Args:
        argv: Command line arguments (unused)

    Returns:
        bool: True if all sources were processed successfully, False otherwise
    """
    del argv  # Unused.
    logging.set_verbosity(logging.INFO)

    driver = utils.create_driver()
    utils.open_notebooklm(driver)

    # Check login status and handle login if needed
    if not handle_login_flow(driver):
        return False

    find_create_button(driver)

    sources = process_sources()
    for source in sources:
        logging.info(f"Adding: {source}")
        add_source(driver, source)
        logging.info(f"Added: {source}")

    logging.info("All sources added! Exiting...")
    utils.end_session(driver)
    return True


if __name__ == "__main__":
    app.run(main)
