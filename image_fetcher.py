import requests

# Ask the user for the image URL
url = input("Enter the image URL: ")

# Add headers to avoid being blocked (some sites reject requests without a User-Agent)
headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

try:
    # Fetch the image with headers
    response = requests.get(url, headers=headers)
    response.raise_for_status()  # Raise error for bad status codes

    # Ask the user for the filename
    filename = input("Enter the filename to save as (e.g., myimage.png): ")

    # Save the image
    with open(filename, "wb") as f:
        f.write(response.content)

    print(f"✅ Image downloaded successfully as '{filename}'")

except requests.exceptions.RequestException as e:
    print(f"⚠️ Error fetching image: {e}")

