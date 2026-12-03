from django import forms


gc=[('MALE','male'),('FEMALE','female')]


class contactForm(forms.Form):
    name=forms.CharField()
    age=forms.IntegerField()
    gender=forms.ChoiceField(choices=gc,widget=forms.RadioSelect)
    password=forms.CharField(widget=forms.PasswordInput)
    address=forms.CharField(widget=forms.Textarea(attrs={'rows':5,'columns':5}))