import requests
import os
from urllib.parse import urlparse
import hashlib

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Ask user for one or multiple URLs
    urls = input("Please enter one or more image URLs (separated by spaces): ").split()
    
    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)
    
    for url in urls:
        try:
            # Fetch the image with a timeout
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Raise exception for HTTP errors
            
            # Check headers for content type
            content_type = response.headers.get("Content-Type", "")
            if "image" not in content_type.lower():
                print(f"✗ Skipped (not an image): {url}")
                continue
            
            # Extract filename from URL
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            
            # If no filename, generate one
            if not filename:
                filename = "downloaded_image.jpg"
            
            # Avoid duplicates using hash of content
            file_hash = hashlib.md5(response.content).hexdigest()
            name, ext = os.path.splitext(filename)
            filename = f"{name}_{file_hash[:6]}{ext if ext else '.jpg'}"
            
            filepath = os.path.join("Fetched_Images", filename)
            
            # Save image in binary mode
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}\n")
            
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An unexpected error occurred for {url}: {e}")
    
    print("Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
