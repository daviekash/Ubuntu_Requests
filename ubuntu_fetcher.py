import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extract filename from URL or generate one if missing"""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    if not filename:  # If URL doesn’t end with a filename
        filename = "downloaded_image.jpg"
    return filename

def is_duplicate(content, directory):
    """Check if file with same content already exists"""
    file_hash = hashlib.md5(content).hexdigest()
    for fname in os.listdir(directory):
        with open(os.path.join(directory, fname), "rb") as f:
            existing_hash = hashlib.md5(f.read()).hexdigest()
            if existing_hash == file_hash:
                return True
    return False

def fetch_image(url, directory="Fetched_Images"):
    """Fetch and save an image from the given URL"""
    try:
        # Create directory if it doesn't exist
        os.makedirs(directory, exist_ok=True)
        
        # Fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Handle HTTP errors
        
        # Check content type
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: {url} (not an image)")
            return
        
        # Extract filename
        filename = get_filename_from_url(url)
        filepath = os.path.join(directory, filename)
        
        # Prevent duplicate download
        if is_duplicate(response.content, directory):
            print(f"✗ Duplicate image skipped: {filename}")
            return
        
        # Save the image
        with open(filepath, "wb") as f:
            f.write(response.content)
        
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Support multiple URLs separated by spaces
    urls = input("Please enter one or more image URLs (separated by space): ").split()
    
    for url in urls:
        fetch_image(url)
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
