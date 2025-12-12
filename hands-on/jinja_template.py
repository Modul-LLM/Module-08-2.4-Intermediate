from jinja2 import Template
from string import Template as StringTemplate

## template python
prompt_template_string = "Terjemahkan kalimat berikut ke dalam bahasa jawa sopan: {kalimat}"
## string template python
prompt_template_string_library = StringTemplate("Terjemahkan kalimat berikut ke dalam bahasa jawa sopan: $kalimat")
## template jinja
prompt_template_jinja = Template("Terjemahkan kalimat berikut ke dalam bahasa jawa sopan: {{kalimat}}")

INPUT_STR = "Pada hari minggu kuturut ayah ke kota"

## Memasukkan input ke template prompt untuk mendapatkan prompt yang siap digunakan
prompt_string = prompt_template_string.format(kalimat=INPUT_STR)
prompt_string_library = prompt_template_string_library.substitute({"kalimat": INPUT_STR})
prompt_jinja = prompt_template_jinja.render(kalimat=INPUT_STR)

print(f"python template string: {prompt_string}")
print(f"python template string (library): {prompt_string_library}")
print(f"jinja: {prompt_jinja}")