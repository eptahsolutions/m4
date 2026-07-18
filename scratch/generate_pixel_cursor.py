import os
from PIL import Image, ImageDraw

def generate_scissor_cursor():
    # Create a 32x32 transparent image
    img = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    black = (0, 0, 0, 255)
    gold = (197, 155, 39, 255) # Antique Gold colour #c59b27
    transparent = (0, 0, 0, 0)

    # 1. DRAW BLACK OUTLINE SHAPES (Thick)
    # Blades
    draw.line([(2, 2), (14, 14)], fill=black, width=4)
    draw.line([(2, 9), (14, 14)], fill=black, width=4)
    
    # Handle loops (outer black circle)
    draw.ellipse([14, 9, 24, 19], fill=black) # Left loop
    draw.ellipse([9, 14, 19, 24], fill=black) # Right loop

    # 2. DRAW GOLD FILL SHAPES (Thin)
    # Blades inner fill
    draw.line([(2, 2), (14, 14)], fill=gold, width=2)
    draw.line([(2, 9), (14, 14)], fill=gold, width=2)

    # Handle loops inner gold circle
    draw.ellipse([15, 10, 23, 18], fill=gold)
    draw.ellipse([10, 15, 18, 23], fill=gold)

    # 3. MASK OUT INNER LOOPS (Make them transparent holes)
    draw.ellipse([17, 12, 21, 16], fill=transparent)
    draw.ellipse([12, 17, 16, 21], fill=transparent)

    # 4. DRAW PIVOT PIN
    draw.ellipse([11, 11, 13, 13], fill=black)

    # Save the cursor image
    cursor_dir = r'c:\Users\kandi\Desktop\my projects\barber\static\images'
    os.makedirs(cursor_dir, exist_ok=True)
    
    # Save standard gold cursor
    gold_path = os.path.join(cursor_dir, 'cursor-scissor-gold.png')
    img.save(gold_path, "PNG")
    print(f"Gold pixelated scissor cursor generated at {gold_path}")

    # Save a hover version (e.g. vintage cream colored scissor with black border!)
    cream = (244, 239, 227, 255)
    img_cream = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    draw_c = ImageDraw.Draw(img_cream)

    # Draw black outline
    draw_c.line([(2, 2), (14, 14)], fill=black, width=4)
    draw_c.line([(2, 9), (14, 14)], fill=black, width=4)
    draw_c.ellipse([14, 9, 24, 19], fill=black)
    draw_c.ellipse([9, 14, 19, 24], fill=black)

    # Draw cream fill
    draw_c.line([(2, 2), (14, 14)], fill=cream, width=2)
    draw_c.line([(2, 9), (14, 14)], fill=cream, width=2)
    draw_c.ellipse([15, 10, 23, 18], fill=cream)
    draw_c.ellipse([10, 15, 18, 23], fill=cream)

    # Inner holes
    draw_c.ellipse([17, 12, 21, 16], fill=transparent)
    draw_c.ellipse([12, 17, 16, 21], fill=transparent)

    # Pivot pin
    draw_c.ellipse([11, 11, 13, 13], fill=black)

    cream_path = os.path.join(cursor_dir, 'cursor-scissor-cream.png')
    img_cream.save(cream_path, "PNG")
    print(f"Cream pixelated scissor cursor generated at {cream_path}")

if __name__ == '__main__':
    generate_scissor_cursor()
