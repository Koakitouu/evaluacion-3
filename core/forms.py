from django import forms
from .models import Reserva

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['rut_alumno']
        widgets = {
            'rut_alumno': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese RUT (con guion)'
            })
        }
        labels = {
            'rut_alumno': 'RUT del Alumno'
        }

    def clean_rut_alumno(self):
        rut = self.cleaned_data['rut_alumno']
        if len(rut) < 8 or '-' not in rut:
            raise forms.ValidationError("Formato inválido. Use: 11111111-1")
        return rut