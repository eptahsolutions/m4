import os
from PIL import Image, ImageDraw

def make_logo_transparent_and_square():
    # Force copy the original from the conversation backup first to ensure a clean start
    backup_path = r'C:\Users\kandi\.gemini\antigravity\brain\0e343abd-65be-4092-a4de-fc6427c51ed6\media__1784217092872.jpg'
    image_path = r'c:\Users\kandi\Desktop\my projects\barber\static\images\logo.png'

    if not os.path.exists(backup_path):
        print(f"Error: Original backup not found at {backup_path}")
        return

    # Load original image
    img = Image.open(backup_path).convert("RGBA")
    width, height = img.size
    print(f"Original image size: {width}x{height}")

    # Crop to a perfect square centered on the width
    side = min(width, height)
    left_crop = (width - side) / 2
    top_crop = (height - side) / 2
    right_crop = left_crop + side
    bottom_crop = top_crop + side

    img_square = img.crop((left_crop, top_crop, right_crop, bottom_crop))
    print(f"Cropped to square size: {side}x{side}")

    # Create a circular mask for the square image
    mask = Image.new("L", (side, side), 0)
    draw = ImageDraw.Draw(mask)

    # Use 97% of the radius to cut off the outer white ring cleanly
    center = side / 2
    radius = (side / 2) * 0.970

    left = center - radius
    top = center - radius
    right = center + radius
    bottom = center + radius
    draw.ellipse([left, top, right, bottom], fill=255)

    # Apply mask as alpha channel
    output = Image.new("RGBA", (side, side))
    output.paste(img_square, (0, 0), mask=mask)

    # Save over the project logo
    output.save(image_path, "PNG")
    print("Logo successfully cropped to square and made transparent!")

if __name__ == '__main__':
    make_logo_transparent_and_square()
