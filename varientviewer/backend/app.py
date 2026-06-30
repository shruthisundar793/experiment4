from flask import Flask,request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app) #this will allow cross-origin requests from the frontend running on a different port

@app.route("/")
def home():
    return "Backend is working"

@app.route("/upload", methods=["POST"])
def upload_vcf():
    file = request.files['file']

    variants = []

    for line in file:
        line = line.decode()

        if line.startswith("#"):
            continue

        parts = line.strip().split("\t")

        variant = {
            "chrom": parts[0],
            "pos": parts[1],
            "id": parts[2],
            "ref": parts[3],
            "alt": parts[4]
        }

        variants.append(variant)

    return jsonify(variants)

if __name__ == '__main__':
    app.run(port=5001, debug=True)
