from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=True)
    message = forms.CharField(widget=forms.Textarea)
    
    # ModelForm version (when you have a Model)
    # class Meta:
    #     model = Contact
    #     fields = ['name', 'email', 'message']