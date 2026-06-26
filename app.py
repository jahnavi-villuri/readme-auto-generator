from flask import Flask, render_template, request, send_from_directory, flash, redirect, url_for
import os

app = Flask(__name__)
app.secret_key = "super_secret_key_for_viva_points"

# Define the path where the generated README will be saved
GENERATED_DIR = os.path.join(os.path.dirname(__file__), 'generated')
if not os.path.exists(GENERATED_DIR):
    os.makedirs(GENERATED_DIR)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Retrieve form data from the user
        title = request.form.get('title', 'Project Title')
        description = request.form.get('description', '')
        installation = request.form.get('installation', '')
        usage = request.form.get('usage', '')
        features = request.form.get('features', '')
        license_type = request.form.get('license', 'MIT')
        author = request.form.get('author', '')

        # FIX: Process bullet points cleanly outside of the f-string block
        feature_list = "No specific features listed."
        if features:
            parsed_features = [f"- {f.strip()}" for f in features.split(',') if f.strip()]
            feature_list = "\n".join(parsed_features)

        # Structure the Markdown layout safely using the pre-formatted feature_list variable
        markdown_content = f"""# {title}
{description}

## 🚀 Features
{feature_list if feature_list else 'No specific features listed.'}

## ⚙️ Installation
```bash
{installation if installation else '# No installation instructions provided.'}
```

## 📖 Usage
{usage if usage else 'No usage instructions provided.'}

## 👤 Author
{author if author else 'Not specified'}

## 📜 License
{license_type}
"""

        # Save the generated README
        readme_path = os.path.join(GENERATED_DIR, 'README.md')
        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)

        flash(f'README.md generated successfully!', 'success')
        return redirect(url_for('index'))

    return render_template('index.html')

@app.route('/download')
def download():
    readme_path = os.path.join(GENERATED_DIR, 'README.md')
    if os.path.exists(readme_path):
        return send_from_directory(GENERATED_DIR, 'README.md', as_attachment=True)
    else:
        flash('No README generated yet. Please generate one first.', 'error')
        return redirect(url_for('index'))

@app.route('/generated/<filename>')
def serve_file(filename):
    return send_from_directory(GENERATED_DIR, filename)

if __name__ == '__main__':
    app.run(debug=True)