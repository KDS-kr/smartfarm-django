from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class CustomUserCreationForm(UserCreationForm):
    username = forms.CharField(
        label="아이디",
        help_text="2만자 이내로 입력하세요. 어차피 못외우잖아요.",
        widget=forms.TextInput(attrs={
            "class": "form-input",
            "placeholder": "아이디를 입력하세요"
        })
    )

    password1 = forms.CharField(
        label="비밀번호",
        help_text="주민번호 입력해도 됩니다. (잘쓸게요)",
        widget=forms.PasswordInput(attrs={
            "class": "form-input",
            "placeholder": "비밀번호를 입력하세요"
        })
    )

    password2 = forms.CharField(
        label="비밀번호 확인",
        help_text="위에서 입력한 비밀번호를 다시 입력하세요.",
        widget=forms.PasswordInput(attrs={
            "class": "form-input",
            "placeholder": "비밀번호를 다시 입력하세요"
        })
    )

    class Meta:
        model = User
        fields = ("username", "password1", "password2")