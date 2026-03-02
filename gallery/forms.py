from django import forms
from .models import Memory
from PIL import Image

class MemoryForm(forms.ModelForm):
    class Meta:
        model = Memory
        fields = ['image', 'caption', 'is_public']

    # ✅ Field-specific validation
    def clean_image(self):
        image = self.cleaned_data.get('image')

        if not image:
            raise forms.ValidationError("No image uploaded.")

        # Check file size (max 5MB)
        if image.size > 5*1024*1024:
            raise forms.ValidationError("Image file too large (max 5MB).")

        # Check file extension
        ext = image.name.split('.')[-1].lower()
        if ext not in ['jpg', 'jpeg', 'png', 'gif', 'bmp', 'webp']:
            raise forms.ValidationError("Unsupported file extension.")

        # Verify image integrity
        try:
            img = Image.open(image)
            img.verify()
        except Exception:
            raise forms.ValidationError("Invalid or corrupted image file.")

        return image