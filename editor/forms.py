from django import forms

from .models import Campaign, Project


class CampaignForm(forms.ModelForm):
    class Meta:
        model = Campaign
        fields = ('name', 'subject', 'audience', 'goal')
        widgets = {'goal': forms.Textarea(attrs={'rows': 3})}


class ProjectForm(forms.ModelForm):
    ratios = forms.MultipleChoiceField(label='Proporções', choices=[(x, x) for x in ('9:16', '4:5', '1:1', '16:9')], widget=forms.CheckboxSelectMultiple)

    class Meta:
        model = Project
        fields = ('name', 'kind', 'channels', 'ratios')
        widgets = {'channels': forms.CheckboxSelectMultiple}
