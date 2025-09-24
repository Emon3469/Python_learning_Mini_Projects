from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time

try:
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://www.linkedin.com/login")

    # Wait for login elements to be present
    wait = WebDriverWait(driver, 10)
    
    username = wait.until(EC.presence_of_element_located((By.ID, "username")))
    password = driver.find_element(By.ID, "password")
    username.send_keys("Enter your linkedin email")
    password.send_keys("Enter your password here")

    login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
    login_button.click()
    
    # Wait for login to complete and redirect to homepage
    time.sleep(5)

    # Try multiple selectors for the search box as LinkedIn updates their UI frequently
    search_selectors = [
        "input[placeholder*='Search']",
        ".search-global-typeahead__input",
        "input[aria-label*='Search']",
        ".search-typeahead-v2__input",
        "input[data-test-global-typeahead-search-input]",
        ".global-nav__primary-search-input"
    ]
    
    search_box = None
    for selector in search_selectors:
        try:
            search_box = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))
            print(f"Found search box with selector: {selector}")
            break
        except TimeoutException:
            continue
    
    if not search_box:
        print("Could not find search box with any known selector. LinkedIn may have updated their UI.")
        driver.quit()
        exit()

    search_box.clear()
    search_box.send_keys("Software Engineer")
    search_box.send_keys(Keys.RETURN)
    time.sleep(5)

    try:
        # Try multiple selectors for the People tab
        people_selectors = [
            "//button[contains(text(), 'People')]",
            "//a[contains(text(), 'People')]",
            "//button[contains(., 'People')]",
            "//li[@data-test-reusables-search-vertical='PEOPLE']//button",
            "//button[contains(@aria-label, 'People')]"
        ]
        
        people_tab = None
        for selector in people_selectors:
            try:
                people_tab = wait.until(EC.element_to_be_clickable((By.XPATH, selector)))
                break
            except TimeoutException:
                continue
        
        if people_tab:
            people_tab.click()
            print("Navigated to the 'People' section successfully.")
            time.sleep(5)
        else:
            print("Could not find People tab. Continuing with current results...")
            
    except Exception as e:
        print(f"Error navigating to the 'People' section: {e}")
        print("Continuing with current search results...")

    try:
        connection_count = 0
        max_connections = 50  # Limit to avoid being flagged
        
        while connection_count < max_connections:
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(3)

            # Try multiple selectors for Connect buttons
            connect_selectors = [
                "//button[.//span[contains(text(), 'Connect')]]",
                "//button[contains(@aria-label, 'Connect')]",
                "//button[contains(text(), 'Connect')]",
                "//button[.//span[contains(@class, 'artdeco-button__text') and text()='Connect']]"
            ]
            
            connect_buttons = []
            for selector in connect_selectors:
                try:
                    buttons = driver.find_elements(By.XPATH, selector)
                    if buttons:
                        connect_buttons = buttons
                        break
                except:
                    continue

            if not connect_buttons:
                print("No 'Connect' buttons found on the current page.")
                break
            
            for button in connect_buttons[:5]:  # Limit to 5 connections per scroll
                try:
                    if connection_count >= max_connections:
                        break
                        
                    driver.execute_script("arguments[0].scrollIntoView(true);", button)
                    time.sleep(1)
                     
                    try:
                        button.click()
                    except:
                        driver.execute_script("arguments[0].click();", button)

                    time.sleep(2)

                    try:
                        # Try multiple selectors for "Send without a note" button
                        send_selectors = [
                            "//button[contains(text(), 'Send without a note')]",
                            "//button[.//span[contains(text(), 'Send without a note')]]",
                            "//button[@aria-label='Send without a note']",
                            "//button[contains(@data-test, 'send-without-note')]"
                        ]
                        
                        send_button = None
                        for selector in send_selectors:
                            try:
                                send_button = WebDriverWait(driver, 3).until(EC.element_to_be_clickable((By.XPATH, selector)))
                                break
                            except TimeoutException:
                                continue
                        
                        if send_button:
                            send_button.click()
                            connection_count += 1
                            print(f"Connection request #{connection_count} sent successfully.")
                            time.sleep(2)
                        else:
                            # Try to close any modal that might have appeared
                            try:
                                close_button = driver.find_element(By.XPATH, "//button[@aria-label='Dismiss']")
                                close_button.click()
                            except:
                                pass
                            
                    except Exception as send_error:
                        print(f"Error sending connection request: {send_error}")
                        # Try to close any modal
                        try:
                            close_button = driver.find_element(By.XPATH, "//button[@aria-label='Dismiss']")
                            close_button.click()
                        except:
                            pass
                            
                except Exception as button_error:
                    print(f"Error clicking 'Connect' button: {button_error}")

            if connection_count >= max_connections:
                print(f"Reached maximum connection limit of {max_connections}")
                break

    except KeyboardInterrupt: 
        print("Script stopped by user.")
    except Exception as e:
        print(f"An error occurred: {e}")
        
finally:
    driver.quit()
    print("Browser closed successfully.")

