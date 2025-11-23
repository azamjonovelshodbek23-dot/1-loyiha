from django import forms

from asosiy.models import *

class MashinaForm(forms.ModelForm):
    class Meta:
        model = Mashina
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super(MashinaForm, self).__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.update(
                {'class': 'form-control'}
            )