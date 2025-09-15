from django import forms

class DataForm(forms.Form):
    name = forms.CharField(label = 'Your Name', max_length=100)
    email = forms.EmailField(label = 'Your Email')
    phone = forms.CharField(label = 'Your Phone No', max_length=15, required=False, help_text='enter the phone')

#isme sab ek saath check ho jayege mtlb ek baar likh kr sabke liye error generate kr skte h
    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        phone = cleaned_data.get('phone')

        if not email and not phone:
            raise forms.ValidationError('provide any one')
        if email and phone:
            raise forms.ValidationError('provide only one')
        return cleaned_data
    
 #custom validation error mtlb jisme error khud se likha
 #single field ke liye hogi. mtlb sbke liye alag alag likhna parega
 #isme individual ke liye error generate hoga

    # def clean_email(self):
    #     email = self.cleaned_data.get('email')
    #     if email and not email.endswith('@gmail.com'):
    #         raise forms.ValidationError
    #     return email
        
class OtpForm(forms.Form):
    otp = forms.IntegerField(label='Enter OTP', required=False, min_value=100000, max_value=999999, help_text='enter the otp')