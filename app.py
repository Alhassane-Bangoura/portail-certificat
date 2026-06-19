import os
# pyrefly: ignore [missing-import]
from flask import Flask, render_template, request, send_file
from certificate_generator import generate_certificate

app = Flask(__name__)

# Ensure required directories exist
os.makedirs('static/fonts', exist_ok=True)
os.makedirs('generated', exist_ok=True)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    name = request.form.get('name', '').strip()
    if not name:
        return "Nom du participant requis", 400
    
    try:
        # Generate the PDF
        output_pdf_path = generate_certificate(name)
        
        # Send the generated PDF file to the user
        return send_file(
            output_pdf_path,
            as_attachment=True,
            download_name=f"Certificat_{name.replace(' ', '_')}.pdf",
            mimetype='application/pdf'
        )
    except FileNotFoundError as fnfe:
        print(f"Error generating certificate: {fnfe}")
        return str(fnfe), 404
    except Exception as e:
        print(f"Error generating certificate: {e}")
        return f"Une erreur s'est produite lors de la génération du certificat: {str(e)}", 500

if __name__ == '__main__':
    # Use the PORT environment variable if available (e.g. on Render)
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
