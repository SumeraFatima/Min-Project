import re

with open(r'C:\Users\sumer\.gemini\antigravity\scratch\fake_news_detector\templates\index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove faq, team, contact from nav-menu
content = re.sub(r'\s*<a href="#faq"[^>]*>.*?</a>', '', content)
content = re.sub(r'\s*<a href="#team"[^>]*>.*?</a>', '', content)
content = re.sub(r'\s*<a href="#contact"[^>]*>.*?</a>', '', content)

# 2. FakeNewsAI -> Truthtify
content = content.replace('FakeNews<span class="accent-text">AI</span>', 'Truth<span class="accent-text">tify</span>')
content = content.replace('FakeNewsAI', 'Truthtify')

# 3. Remove comparison section
content = re.sub(r'<!-- Comparison: Existing vs Proposed System -->\s*<section id="comparison".*?</section>', '', content, flags=re.DOTALL)

# 4. Remove sentence under Fake News Detection Center
content = content.replace('<p class="section-description">Choose a verification module below. Paste text, extract links, or inspect digital files.</p>', '')

# 5. Predict Authenticity -> Analyze News
content = content.replace('Predict Authenticity</button>', 'Analyze News</button>')

# 6. Remove FAQ, Team, Contact sections
content = re.sub(r'<!-- FAQ Section -->\s*<section id="faq".*?</section>', '', content, flags=re.DOTALL)
content = re.sub(r'<!-- Team Section -->\s*<section id="team".*?</section>', '', content, flags=re.DOTALL)
content = re.sub(r'<!-- Contact Section -->\s*<section id="contact".*?</section>', '', content, flags=re.DOTALL)

# 7. Remove links from footer
content = re.sub(r'\s*<li><a href="#faq">FAQ</a></li>', '', content)
content = re.sub(r'\s*<li><a href="#team">Team Details</a></li>', '', content)
content = re.sub(r'\s*<li><a href="#contact">Contact Support</a></li>', '', content)
content = re.sub(r'\s*<div class="footer-links">\s*<h4>Academic Links</h4>\s*<ul>\s*</ul>\s*</div>', '', content, flags=re.DOTALL)


with open(r'C:\Users\sumer\.gemini\antigravity\scratch\fake_news_detector\templates\index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updates completed successfully.")
