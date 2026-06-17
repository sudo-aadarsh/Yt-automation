
import random

import undetected_chromedriver.v2 as uc

from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC

from selenium.common.exceptions import TimeoutException, NoSuchElementException

def generate_aliases(email, count):

    """

    Generates random Gmail aliases using the base email.

    """

    aliases = []

    base, domain = email.split("@")

    for _ in range(count):

        random_suffix = ''.join(random.choices("abcdefghijklmnopqrstuvwxyz1234567890", k=8))  # Random string

        aliases.append(f"{base}+{random_suffix}@{domain}")

    return aliases

def generate_random_username():

    """

    Generates a random username.

    """

    adjectives = ["Cool", "Mighty", "Silent", "Brave", "Stealthy", "Happy", "Dark"]

    nouns = ["Warrior", "Phoenix", "Tiger", "Fox", "Knight", "Shadow", "Eagle"]

    return f"{random.choice(adjectives)} {random.choice(nouns)}"

def watch_video(driver, video_url):

    """

    Watches a YouTube video for a random duration and simulates interactions.

    """

    driver.get(video_url)

    time.sleep(5)

    try:

        # Play the video

        play_button = driver.find_element(By.CLASS_NAME, "ytp-play-button")

        if play_button.get_attribute("aria-label") == "Play":

            play_button.click()

        print("Playing the video...")

        # Scroll to simulate human behavior

        for _ in range(random.randint(1, 3)):

            driver.execute_script("window.scrollBy(0, 500);")

            time.sleep(random.uniform(1, 3))

        # Random watch time between 30-60 seconds

        watch_time = random.randint(30, 60)

        print(f"Watching video for {watch_time} seconds...")

        time.sleep(watch_time)

    except NoSuchElementException:

        print("Error: Could not find play button or simulate video interaction.")

def like_video(driver):

    """

    Likes the video if possible.

    """

    try:

        like_button = WebDriverWait(driver, 10).until(

            EC.element_to_be_clickable((By.XPATH, '//button[@aria-label="Like this video"]'))

        )

        like_button.click()

        print("Video liked.")

    except TimeoutException:

        print("Like button not found or couldn't be clicked.")

def comment_on_video(driver, comment_text):

    """

    Posts a comment on the YouTube video.

    """

    try:

        # Scroll to the comment section

        driver.execute_script("window.scrollBy(0, document.documentElement.scrollHeight);")

        time.sleep(3)

        # Find and click the comment box

        comment_box = WebDriverWait(driver, 15).until(

            EC.element_to_be_clickable((By.XPATH, '//div[@id="placeholder-area"]'))

        )

        comment_box.click()

        print("Comment box clicked.")

        # Enter the comment

        comment_input = WebDriverWait(driver, 15).until(

            EC.presence_of_element_located((By.XPATH, '//div[@id="contenteditable-root"]'))

        )

        comment_input.send_keys(comment_text)

        print(f"Typed comment: {comment_text}")

        # Post the comment

        post_button = driver.find_element(By.XPATH, '//ytd-button-renderer[@id="submit-button"]')

        post_button.click()

        print("Comment posted.")

    except TimeoutException:

        print("Failed to post comment. Comment box may not be available.")

def handle_cookies_popup(driver):

    """

    Handles the cookies popup if it appears.

    """

    try:

        cookies_button = WebDriverWait(driver, 5).until(

            EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Accept")]'))

        )

        cookies_button.click()

        print("Accepted cookies.")

    except TimeoutException:

        print("No cookie prompt found.")

def main():

    # Your base Gmail address

    base_email = "saturo.gojo69036432@gmail.com"

    # Number of aliases to create

    alias_count = 50

    # List of YouTube video URLs

    video_urls = [

        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",  # Replace with real URLs

        "https://www.youtube.com/watch?v=oHg5SJYRHA0",

        "https://www.youtube.com/watch?v=kfVsfOSbJYc"

    ]

    # List of comments to randomly pick from

    comments = [

        "Amazing video! Loved it!",

        "Keep up the great work!",

        "This was really entertaining!",

        "Thank you for this content!",

        "Awesome stuff, can't wait for more!",

        "Great job! Subscribed for more."

    ]

    # Generate Gmail aliases

    aliases = generate_aliases(base_email, alias_count)
    print(f"Generated {len(aliases)} aliases.")

    # Setup undetected ChromeDriver
    driver = uc.Chrome()
    driver.maximize_window()

    try:
        for alias in aliases:
            # Select a random video and comment
            video_url = random.choice(video_urls)
            comment_text = random.choice(comments)

            # Generate a random username for the interaction
            username = generate_random_username()
            print(f"Using alias: {alias} | Username: {username}")

            # Watch the video
            watch_video(driver, video_url)

            # Like the video
            like_video(driver)

            # Post a comment
            comment_on_video(driver, comment_text)

            # Simulate a delay between interactions
            time.sleep(random.randint(20, 40))  # Wait 20-40 seconds

    finally:
        # Close the browser
        driver.quit()


if __name__ == "__main__":
    main()
