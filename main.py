import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Prompt the user for an image URL
    url = input("Please enter an image URL to fetch: ").strip()

    # Create the "Fetched_Images" directory if it doesn't exist
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    try:
        # Fetch the image
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # Will raise HTTPError for bad responses

        # Extract filename from the URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename present, generate one
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Build the full save path
        filepath = os.path.join(folder, filename)

        # Save the image in binary mode
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f" Image successfully saved at: {filepath}")

    except requests.exceptions.MissingSchema:
        print(" Invalid URL. Please include http:// or https://")
    except requests.exceptions.HTTPError as e:
        print(f" HTTP error occurred: {e}")
    except requests.exceptions.ConnectionError:
        print(" Connection failed. Please check your internet.")
    except requests.exceptions.Timeout:
        print(" The request timed out. Try again later.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()