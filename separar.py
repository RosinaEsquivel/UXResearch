import re

with open('UX Research & Interview Guide.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Extraer y guardar CSS
style_match = re.search(r'<style>(.*?)</style>', content, re.DOTALL)
if style_match:
    css_content = style_match.group(1).strip()
    with open('style.css', 'w', encoding='utf-8') as f:
        f.write(css_content + '\n')
    # Reemplazar el bloque <style> por la etiqueta <link>
    content = re.sub(r'<style>.*?</style>', '<link rel="stylesheet" href="style.css">', content, flags=re.DOTALL)

# Extraer y guardar JS
script_match = re.search(r'<script>(.*?)</script>', content, re.DOTALL)
if script_match:
    js_content = script_match.group(1).strip()
    with open('script.js', 'w', encoding='utf-8') as f:
        f.write(js_content + '\n')
    # Reemplazar el bloque <script> por la etiqueta externa
    content = re.sub(r'<script>.*?</script>', '<script src="script.js"></script>', content, flags=re.DOTALL)

# Guardar el HTML limpio
with open('UX Research & Interview Guide.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("¡Listo! El archivo ha sido separado en HTML, CSS y JS exitosamente.")
