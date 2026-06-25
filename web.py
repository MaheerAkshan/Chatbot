from flask import Flask,render_template,request 
import pypdf
import os
from openai import OpenAI

app = Flask(__name__)
@app.route('/',methods=['GET','POST'])
def home():
    output = ""
    reply=""
    if request.method == 'POST':
        user=request.form.get("user")
        file = request.files['file']
        pdf_reader=pypdf.PdfReader(file)
        text=""
        for page in pdf_reader.pages:
            text += page.extract_text()
        output=text
        client = OpenAI(base_url="https://router.huggingface.co/v1",api_key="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",)
        completion = client.chat.completions.create(model="deepseek-ai/DeepSeek-R1",
        messages=[
        {
            "role": "user",
            "content":f"document information {output},user query {user}."
        }
        ],max_tokens=50
        )
        reply = completion.choices[0].message
    
    return render_template('index.html',output=reply)

if __name__ == '__main__':
    app.run()
    