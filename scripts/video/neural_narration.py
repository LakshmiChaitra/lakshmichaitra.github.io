"""Generate approved narration using edge-tts; requires internet, no API key.
Only reviewed, publicly shareable project narration is sent to the speech service.
"""
import asyncio,sys
from pathlib import Path
import edge_tts

async def main():
 text=Path(sys.argv[1]).read_text()
 voice=sys.argv[3] if len(sys.argv)>3 else 'en-IN-NeerjaExpressiveNeural'
 await asyncio.wait_for(edge_tts.Communicate(text,voice,rate='-4%').save(sys.argv[2]),45)

if __name__=='__main__':asyncio.run(main())
