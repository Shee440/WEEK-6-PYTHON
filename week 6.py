import requests
import os
from urllib.parse import urlparse
from pathlib import Path

def create_image_directory():
    """Create the Fetched_Images directory if it doesn't exist"""
    directory = "Fetched_Images"
    os.makedirs(directory, exist_ok=True)
    return directory

def extract_filename(url):
    """Extract filename from URL or generate a default one"""
    parsed_url = urlparse(url)
    path = parsed_url.path
    
    if path and '/' in path:
        filename = path.split('/')[-1]
        if '.' in filename:
            return filename
    return "downloaded_image.jpg"

def download_image(url, save_directory):
    """Download image from URL and save to directory"""
    try:
        print(f"🌐 Connecting to {url}...")
        
        # Set a respectful user-agent header
        headers = {
            'User-Agent': 'UbuntuImageFetcher/1.0 (Community Image Collector)'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raise exception for HTTP errors
        
        # Check if content is actually an image
        content_type = response.headers.get('content-type', '')
        if not content_type.startswith('image/'):
            return "❌ The URL does not point to an image file."
        
        # Get filename and create save path
        filename = extract_filename(url)
        save_path = os.path.join(save_directory, filename)
        
        # Ensure unique filename if file already exists
        counter = 1
        base_name, extension = os.path.splitext(filename)
        while os.path.exists(save_path):
            new_filename = f"{base_name}_{counter}{extension}"
            save_path = os.path.join(save_directory, new_filename)
            counter += 1
        
        # Save the image
        with open(save_path, 'wb') as file:
            file.write(response.content)
        
        file_size = len(response.content) / 1024  # Convert to KB
        return f"✅ Success! Image saved as '{os.path.basename(save_path)}' ({file_size:.1f} KB)"
        
    except requests.exceptions.RequestException as e:
        return f"❌ Connection error: {str(e)}"
    except Exception as e:
        return f"❌ Unexpected error: {str(e)}"

def main():
    """Main function to run the Ubuntu-inspired image fetcher"""
    print("=" * 50)
    print("   🌍 Ubuntu-Inspired Image Fetcher")
    print("   'I am because we are'")
    print("=" * 50)
    print("This tool respects the web community by:")
    print("• Using proper headers")
    print("• Handling errors gracefully")
    print("• Organizing images for sharing")
    print("• Respecting server resources")
    print()
    
    # Create directory for fetched images
    save_directory = create_image_directory()
    print(f"📁 Images will be saved to: {os.path.abspath(save_directory)}")
    print()
    
    while True:
        # Get URL from user
        url = input("Please enter the image URL (or 'quit' to exit): ").strip()
        
        if url.lower() in ['quit', 'exit', 'q']:
            print("👋 Thank you for using the Ubuntu Image Fetcher!")
            break
        
        if not url:
            print("⚠️  Please enter a valid URL.")
            continue
        
        # Download the image
        result = download_image(url, save_directory)
        print(result)
        print()

if __name__ == "__main__":
    main()