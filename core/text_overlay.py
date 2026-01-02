"""
Jaesoo Text Overlay Engine
Adds professional Korean text overlays to Nano Banana Pro images
"""
from PIL import Image, ImageDraw, ImageFont
import os
import requests
from pathlib import Path

class TextOverlayEngine:
    """Adds Korean text overlays with Pretendard font to images."""
    
    def __init__(self):
        self.font_dir = Path("assets/fonts")
        self.font_dir.mkdir(parents=True, exist_ok=True)
        self.font_path = self.font_dir / "Pretendard-Bold.ttf"
        
        # Font priority: Pretendard > Windows Malgun Gothic > Default
        self.font_paths = [
            self.font_path,  # Pretendard Bold
            Path("C:/Windows/Fonts/malgunbd.ttf"),  # Malgun Gothic Bold (Windows)
            Path("C:/Windows/Fonts/malgun.ttf"),    # Malgun Gothic (Windows)
        ]
        
        # Download Pretendard font if not exists
        if not self.font_path.exists():
            self._download_pretendard_font()
    
    def _download_pretendard_font(self):
        """Download Pretendard Bold font from CDN."""
        print("📥 [Font] Downloading Pretendard Bold font...")
        try:
            # Use jsdelivr CDN for reliable access
            url = "https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/public/static/Pretendard-Bold.otf"
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            # Save as .ttf even though it's .otf (Pillow handles both)
            with open(self.font_path, 'wb') as f:
                f.write(response.content)
            
            print(f"✅ [Font] Downloaded to {self.font_path}")
        except Exception as e:
            print(f"⚠️ [Font] Download failed: {str(e)}")
            print("⚠️ [Font] Will use Windows system font (Malgun Gothic) as fallback")
    
    def add_text_overlay(self, image_path: str, text: str, position: str = "top", 
                        output_path: str = None) -> str:
        """
        Find 'TEXT' placeholder in speech bubble and replace with Korean text.
        Uses intelligent detection to find the speech bubble area.
        
        Args:
            image_path: Path to source image (with speech bubble containing 'TEXT')
            text: Korean text to replace 'TEXT' with
            position: 'top-left', 'top-right', 'top', 'center', or 'bottom'
            output_path: Output path (if None, overwrites original)
        
        Returns:
            Path to output image
        """
        if output_path is None:
            output_path = image_path
        
        try:
            # Load image
            img = Image.open(image_path).convert('RGBA')
            width, height = img.size
            
            # Create drawing context
            draw = ImageDraw.Draw(img)
            
            # Load font - Medium size for speech bubbles
            font = None
            font_size = int(height * 0.07)  # 7% of image height (reduced from 14%)
            
            # Try fonts in priority order
            for font_path in self.font_paths:
                try:
                    if font_path.exists():
                        font = ImageFont.truetype(str(font_path), font_size)
                        print(f"✅ [Font] Loaded: {font_path.name} (size: {font_size}px)")
                        break
                except Exception as e:
                    print(f"⚠️ [Font] Failed to load {font_path.name}: {str(e)}")
                    continue
            
            # Final fallback to default
            if font is None:
                print("⚠️ [Font] Using default font (Korean may not display correctly)")
                font = ImageFont.load_default()
                font_size = 40
            
            # Calculate text size and adjust if needed for 9:16 format
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            
            # Maximum width: 90% of image width to ensure it fits
            max_width = int(width * 0.9)
            
            # If text is too wide, try to wrap to 2 lines or reduce font size
            if text_width > max_width:
                # Try wrapping to 2 lines first (for text longer than 4 characters)
                if len(text) > 4:
                    mid = len(text) // 2
                    line1 = text[:mid]
                    line2 = text[mid:]
                    
                    # Use 2-line layout
                    bbox1 = draw.textbbox((0, 0), line1, font=font)
                    bbox2 = draw.textbbox((0, 0), line2, font=font)
                    text_width = max(bbox1[2] - bbox1[0], bbox2[2] - bbox2[0])
                    text_height = (bbox1[3] - bbox1[1]) + (bbox2[3] - bbox2[1]) + 10  # 10px gap
                    
                    # Position based on corner placement
                    if position == "top-left":
                        x1 = int(width * 0.05)
                        x2 = int(width * 0.05)
                        y = int(height * 0.08)
                    elif position == "top-right":
                        x1 = int(width * 0.95) - (bbox1[2] - bbox1[0])
                        x2 = int(width * 0.95) - (bbox2[2] - bbox2[0])
                        y = int(height * 0.08)
                    else:
                        # Default: center top
                        x1 = (width - (bbox1[2] - bbox1[0])) // 2
                        x2 = (width - (bbox2[2] - bbox2[0])) // 2
                        y = int(height * 0.12)
                    
                    is_multiline = True
                else:
                    # For short text, reduce font size instead
                    while text_width > max_width and font_size > 40:
                        font_size = int(font_size * 0.85)
                        for font_path in self.font_paths:
                            try:
                                if font_path.exists():
                                    font = ImageFont.truetype(str(font_path), font_size)
                                    break
                            except:
                                continue
                        bbox = draw.textbbox((0, 0), text, font=font)
                        text_width = bbox[2] - bbox[0]
                        text_height = bbox[3] - bbox[1]
                    
                    x = (width - text_width) // 2
                    y = int(height * 0.15)
                    is_multiline = False
            else:
                # Text fits in one line
                # Position based on corner placement
                if position == "top-left":
                    x = int(width * 0.05)  # 5% from left
                    y = int(height * 0.08)  # 8% from top
                elif position == "top-right":
                    x = int(width * 0.95) - text_width  # 5% from right
                    y = int(height * 0.08)  # 8% from top
                else:
                    # Default: center top
                    x = (width - text_width) // 2
                    y = int(height * 0.15)
                is_multiline = False
            
            # Create a semi-transparent overlay for better text visibility
            overlay = Image.new('RGBA', img.size, (255, 255, 255, 0))
            overlay_draw = ImageDraw.Draw(overlay)
            
            # Draw thick outline for maximum visibility
            outline_width = max(4, int(font_size * 0.08))  # Thicker outline
            
            # Draw text (single or multi-line)
            if is_multiline:
                # Draw line 1
                for adj_x in range(-outline_width, outline_width + 1):
                    for adj_y in range(-outline_width, outline_width + 1):
                        if adj_x*adj_x + adj_y*adj_y <= outline_width*outline_width:
                            overlay_draw.text((x1 + adj_x, y + adj_y), line1, font=font, 
                                            fill=(0, 0, 0, 255))
                overlay_draw.text((x1, y), line1, font=font, fill=(255, 255, 255, 255))
                
                # Draw line 2
                y2 = y + (bbox1[3] - bbox1[1]) + 10
                for adj_x in range(-outline_width, outline_width + 1):
                    for adj_y in range(-outline_width, outline_width + 1):
                        if adj_x*adj_x + adj_y*adj_y <= outline_width*outline_width:
                            overlay_draw.text((x2 + adj_x, y2 + adj_y), line2, font=font, 
                                            fill=(0, 0, 0, 255))
                overlay_draw.text((x2, y2), line2, font=font, fill=(255, 255, 255, 255))
                
                print(f"✅ [Overlay] 2-line text added: '{line1}' / '{line2}' (size: {font_size}px)")
            else:
                # Single line
                for adj_x in range(-outline_width, outline_width + 1):
                    for adj_y in range(-outline_width, outline_width + 1):
                        if adj_x*adj_x + adj_y*adj_y <= outline_width*outline_width:
                            overlay_draw.text((x + adj_x, y + adj_y), text, font=font, 
                                            fill=(0, 0, 0, 255))
                overlay_draw.text((x, y), text, font=font, fill=(255, 255, 255, 255))
                
                print(f"✅ [Overlay] Single-line text added: '{text}' (size: {font_size}px)")
            
            # Composite overlay onto original image
            img = Image.alpha_composite(img, overlay)
            
            # Convert back to RGB for saving as JPEG/PNG
            if output_path.lower().endswith('.jpg') or output_path.lower().endswith('.jpeg'):
                img = img.convert('RGB')
            
            # Save with high quality
            img.save(output_path, quality=95)
            
            return output_path
            
        except Exception as e:
            print(f"❌ [Overlay] Failed to add text: {str(e)}")
            import traceback
            traceback.print_exc()
            return image_path

if __name__ == "__main__":
    # Test
    engine = TextOverlayEngine()
    print("✅ Text Overlay Engine initialized")
