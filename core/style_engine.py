import os

from google import genai
from google.genai import types

class KAestheticTransformer:
    """
    Jaesoo Visual Engine: Cute Korean Style (K-Aesthetic) Transformer.
    Includes Premium Gemini 3.0 Pro Image generation with 9:16 aspect ratio.
    """
    
    def __init__(self, premium_config=None):
        self.premium_config = premium_config or {"enabled": False}
        if self.premium_config.get("enabled"):
            self.client = genai.Client(api_key=self.premium_config.get("api_key"))
            
        self.style_name = "Cute Korean"
        self.aspect_ratio = "9:16" # Vertical for Shorts

    def transform_style(self, prompt: str, output_path: str):
        """
        Generates a 9:16 masterpiece based on the prompt.
        """
        if self.premium_config.get("enabled"):
            return self._generate_via_gemini_image(prompt, output_path)

        print(f"🧬 [Bio-Visual] Mocking 9:16 generation for: {prompt[:30]}...")
        # Mock file creation
        with open(output_path, "w") as f:
            f.write("MOCK_IMAGE_9_16")
        return output_path

    def _generate_via_gemini_image(self, prompt: str, output_path: str):
        """Premium Tier: Nano Banana Pro (Gemini 3 Pro Image) with Fallback."""
        print(f"💎 [Premium] Activating Nano Banana Pro Engine...")
        
        # Priority 1: Nano Banana Pro (Gemini 3 Pro Image) - Superior quality
        # Priority 2: Nano Banana (Gemini 2.5 Flash Image) - Fallback
        models = [
            ('gemini-3-pro-image-preview', 'Nano Banana Pro'),
            ('gemini-2.5-flash-image', 'Nano Banana')
        ]
        
        for model_id, model_name in models:
            try:
                print(f"🎨 [Visual Sync] Generating with {model_name} ({model_id})...")
                
                # CONFIRMED WORKING METHOD: Use generate_content for image models
                response = self.client.models.generate_content(
                    model=model_id,
                    contents=f"{prompt}, IMPORTANT: 9:16 vertical aspect ratio (portrait orientation), 1080x1920 resolution, YouTube Shorts format, masterpiece quality, high detail"
                )
                
                # Extract image from response.candidates[0].content.parts[0].inline_data
                if response and hasattr(response, 'candidates') and response.candidates:
                    candidate = response.candidates[0]
                    if hasattr(candidate, 'content') and candidate.content.parts:
                        for part in candidate.content.parts:
                            if hasattr(part, 'inline_data') and part.inline_data:
                                # Save binary image data
                                image_data = part.inline_data.data
                                mime_type = part.inline_data.mime_type
                                
                                # Determine file extension from MIME type
                                if 'png' in mime_type:
                                    output_path = output_path.replace('.jpg', '.png')
                                elif 'jpeg' in mime_type or 'jpg' in mime_type:
                                    output_path = output_path.replace('.png', '.jpg')
                                
                                with open(output_path, 'wb') as f:
                                    f.write(image_data)
                                
                                print(f"🎼 [Masterpiece] {model_name} 9:16 Image saved ({len(image_data)} bytes) -> {output_path}")
                                return output_path
                
                print(f"⚠️ [Warning] No image data from {model_name}")
                    
            except Exception as e:
                print(f"⚠️ [Sync Note] {model_name} bypass: {str(e)[:150]}")
                continue
        
        print("❌ [Fatal] All image generation engines failed.")
        return None

if __name__ == "__main__":
    transformer = KAestheticTransformer()
    # Example usage:
    # transformer.transform_style("raw_photo.jpg", "k_style_photo.jpg")
