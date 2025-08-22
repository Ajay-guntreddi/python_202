from gtts import gTTS
import pypdf

# Define path to the PDF
pdf_path = "C:\\Users\\ajayg\\Downloads\\syallbus.pdf"

# Open the PDF in binary read mode
with open(pdf_path, 'rb') as pdf_file:
    pdf_reader = pypdf.PdfReader(pdf_file)
    
    # Extract text from all pages
    text = ""
    for page in pdf_reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

# Check if text was extracted
if not text.strip():
    raise ValueError("No text found in the PDF!")

# Convert the text to speech
tts = gTTS(text=text, lang='en')
tts.save("output_audio.mp3")
print("Audio file saved as output_audio.mp3")
