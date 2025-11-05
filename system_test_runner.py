# =====================================================================
# System Test Runner for Assignment 3
# Student: Chamath Mihindu Laddusinghe Badu
# Website: https://ecommerce-playground.lambdatest.io
# Tests: T004 (Login Valid), T005 (Login Invalid), T006 (Search)
# =====================================================================

import os
import time
import platform
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


BASE_URL = "https://ecommerce-playground.lambdatest.io"
LOGIN_URL = f"{BASE_URL}/index.php?route=account/login"
REPORT_FILE = "system_test_report.txt"


VALID_EMAIL = "chamath_test@gmail.com"     
VALID_PASSWORD = "Test@12345"         



def setup_driver():
    """Initialise Chrome WebDriver"""
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver


# TEST CASES 

def test_login_invalid(driver):
    case_id, title, func, ttype, priority = "T005", "User Login (Invalid Credentials)", "F2", "Negative", "High"
    print(f"\n Running {case_id} - {title} ...")
    result, notes = "FAILED", ""
    try:
        driver.get(LOGIN_URL)
        time.sleep(1)
        driver.find_element(By.ID, "input-email").send_keys(VALID_EMAIL)
        driver.find_element(By.ID, "input-password").send_keys("WrongPassword123")
        driver.find_element(By.CSS_SELECTOR, "input[type='submit'][value='Login']").click()
        time.sleep(2)
        alert = driver.find_element(By.CSS_SELECTOR, ".alert-danger").text
        if "No match for E-Mail Address and/or Password" in alert:
            result, notes = "PASSED", "Proper error message displayed for invalid credentials."
            print(f"{case_id} PASSED – {notes}")
        else:
            notes = "Unexpected alert text or element not found."
            print(f"{case_id} WARNING – {notes}")
    except Exception as e:
        notes = f"Exception: {e}"
        print(f"{case_id} FAILED – {notes}")
    return (case_id, title, func, ttype, priority, result, notes)


def test_search_functionality(driver):
    case_id, title, func, ttype, priority = "T006", "Product Search Functionality", "F3", "Functional", "Medium"
    print(f"\n Running {case_id} - {title} ...")
    result, notes = "FAILED", ""
    try:
        driver.get(BASE_URL)
        time.sleep(1)
        search_box = driver.find_element(By.NAME, "search")
        search_box.send_keys("iPhone")
        search_box.send_keys(Keys.RETURN)
        time.sleep(2)
        products = driver.find_elements(By.CSS_SELECTOR, ".product-thumb")
        if len(products) > 0:
            result, notes = "PASSED", f"{len(products)} products displayed for keyword 'iPhone'."
            print(f" {case_id} PASSED – {notes}")
        else:
            notes = "No search results were displayed."
            print(f" {case_id} WARNING – {notes}")
    except Exception as e:
        notes = f"Exception: {e}"
        print(f" {case_id} FAILED – {notes}")
    return (case_id, title, func, ttype, priority, result, notes)


def test_login_valid(driver):
    case_id, title, func, ttype, priority = "T004", "User Login (Valid Credentials)", "F2", "Positive", "High"
    print(f"\n Running {case_id} - {title} ...")
    if not VALID_EMAIL or not VALID_PASSWORD:
        print(f" {case_id} SKIPPED – No credentials provided.")
        return (case_id, title, func, ttype, priority, "SKIPPED", "Credentials not provided.")
    result, notes = "FAILED", ""
    try:
        driver.get(LOGIN_URL)
        time.sleep(1)
        driver.find_element(By.ID, "input-email").send_keys(VALID_EMAIL)
        driver.find_element(By.ID, "input-password").send_keys(VALID_PASSWORD)
        driver.find_element(By.CSS_SELECTOR, "input[type='submit'][value='Login']").click()
        time.sleep(2)
        if "account/account" in driver.current_url:
            result, notes = "PASSED", "User successfully logged in and redirected to My Account."
            print(f" {case_id} PASSED – {notes}")
        else:
            notes = "No redirect to account page."
            print(f" {case_id} WARNING – {notes}")
    except Exception as e:
        notes = f"Exception: {e}"
        print(f" {case_id} FAILED – {notes}")
    return (case_id, title, func, ttype, priority, result, notes)


#  MAIN SCRIPT #

def main():
    start_time = time.time()
    print("\n Starting System Test Suite for eCommerce Playground ...")

    driver = setup_driver()
    results = []

    try:
        results.append(test_login_invalid(driver))
        results.append(test_search_functionality(driver))
        results.append(test_login_valid(driver))
    finally:
        driver.quit()

    print("\n All tests completed. Generating report ...")
    end_time = time.time()

    # ---------------- GENERATE REPORT ---------------- #
    with open(REPORT_FILE, "w") as report:
        report.write("# System Test Report - Assignment 3\n")
        report.write("# Student: Chamath Mihindu Laddusinghe Badu\n")
        report.write(f"# Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        report.write("="*80 + "\n5. TEST ENVIRONMENTS AND TOOLS\n" + "="*80 + "\n")
        report.write(f"OS: {platform.system()} {platform.release()}\n")
        report.write("Browser: Chrome (auto-managed driver)\n")
        report.write("Automation: Selenium WebDriver 4.x\n")
        report.write("Headless: No\n\n")

        report.write("="*80 + "\n6. TEST CASES (T004, T005, T006)\n" + "="*80 + "\n\n")
        for r in results:
            cid, title, func, ttype, priority, status, notes = r
            report.write("-"*78 + f"\nTest Case ID: {cid}\n" + "-"*78 + "\n")
            report.write(f"Title: {title}\nFunction: {func}\nType: {ttype}\nPriority: {priority}\n")
            report.write(f"Status: {status}\nNotes: {notes}\n\n")

        total = len(results)
        passed = sum(1 for r in results if r[5] == "PASSED")
        failed = sum(1 for r in results if r[5] == "FAILED")
        skipped = sum(1 for r in results if r[5] == "SKIPPED")
        duration = round(end_time - start_time, 2)

        report.write("="*80 + "\nTEST RESULTS SUMMARY\n" + "="*80 + "\n")
        report.write(f"Total: {total} | Passed: {passed} | Failed: {failed} | Skipped: {skipped}\n")
        report.write(f"Execution Time: {duration} seconds\n\n")
        report.write("="*80 + "\nEND OF REPORT\n" + "="*80 + "\n")

    print(f" Report generated successfully: {REPORT_FILE}\n")


if __name__ == "__main__":
    main()
