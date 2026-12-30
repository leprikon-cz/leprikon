from django.forms.widgets import CheckboxInput, CheckboxSelectMultiple, RadioSelect, Select
from djangocms_text.widgets import TextEditorWidget


class FormMixin(object):
    required_css_class = "required"
    use_get = False

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields:
            widget = self.fields[f].widget
            # add form-control/form-select to classes
            classes = set(widget.attrs.get("class", "").split())
            if isinstance(widget, (CheckboxInput, RadioSelect, CheckboxSelectMultiple)):
                pass
            elif isinstance(widget, Select):
                classes.add("form-select")
            else:
                classes.add("form-control")
            widget.attrs["class"] = " ".join(classes)
            # add data-type
            if "data-type" not in widget.attrs:
                widget.attrs["data-type"] = self.fields[f].__class__.__name__
            # prevent built-in HTML5 validation on hidden textarea field
            field = self.fields[f]
            if isinstance(field.widget, TextEditorWidget):
                field.required = False
