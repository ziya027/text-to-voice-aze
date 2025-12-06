import asyncio
from edge_tts import Communicate
import os



text = """
istənilən mətni əlavə edə bilərsiniz.
"""

async def speak_azerbaijani(text, rate="+10%", pitch="+10Hz"):
    communicate = Communicate(text, voice="az-AZ-BabekNeural", rate=rate, pitch=pitch)
    await communicate.save("az_ses.mp3")
    os.system("start az_ses.mp3")

# Asinxron funksiyanı işə sal
asyncio.run(speak_azerbaijani(text))