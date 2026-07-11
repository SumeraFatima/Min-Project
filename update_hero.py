import re

# Update index.html
html_path = r'C:\Users\sumer\.gemini\antigravity\scratch\fake_news_detector\templates\index.html'
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

new_illustration = '''<div class="hero-illustration">
                    <img src="{{ url_for('static', filename='images/hero_image.jpg') }}" alt="Fake News Detection Shield" class="hero-img">
                </div>'''

content = re.sub(r'<div class="hero-illustration">.*?</div>\s*</div>\s*</section>', f'{new_illustration}\n            </div>\n        </section>', content, flags=re.DOTALL)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

# Update style.css
css_path = r'C:\Users\sumer\.gemini\antigravity\scratch\fake_news_detector\static\css\style.css'
with open(css_path, 'r', encoding='utf-8') as f:
    css_content = f.read()

new_css = '''
/* Hero Image Styles */
.hero-img {
    max-width: 100%;
    height: auto;
    border-radius: 20px;
    box-shadow: 0 20px 50px rgba(11, 74, 217, 0.2);
    animation: float 6s ease-in-out infinite;
    border: 2px solid rgba(255, 255, 255, 0.1);
}
'''
if '.hero-img' not in css_content:
    with open(css_path, 'a', encoding='utf-8') as f:
        f.write(new_css)

print("HTML and CSS updated successfully.")
