import asyncio
import edge_tts
from pypdf import PdfReader


PDF_FILE = "Lorem.pdf"       
OUTPUT_FILE = "audiobook.mp3"  
VOICE = "en-GB-RyanNeural"     


def extract_text_from_pdf(pdf_path):
    reader = PdfReader(pdf_path)
    full_text = ""
    
    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            full_text += text + " "
            
    clean_text = full_text.replace('\n', ' ').strip()
    return clean_text


async def text_to_speech(text, output_file, voice):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_file)
    

if __name__ == "__main__":
    text_content = extract_text_from_pdf(PDF_FILE)
    
    if text_content:
        asyncio.run(text_to_speech(text_content, OUTPUT_FILE, VOICE))