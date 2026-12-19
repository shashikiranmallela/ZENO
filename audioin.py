import wave,io,collections
class Segment:
    def __init__(self):
        self.buffer=collections.deque(maxlen=9);self.frames=[];self.on=self.off=self.count=0
    def feed(self,data,talk):
        if not self.frames:
            self.buffer.append(data)
            self.on=self.on+1 if talk else 0
            if self.on>=3:self.frames=list(self.buffer);self.count=self.on
            return
        self.frames.append(data);self.count+=int(talk);self.off=0 if talk else self.off+1
        if self.off<12 and len(self.frames)<500:return
        frames,count=self.frames,self.count
        self.__init__()
        if count<7:return
        out=io.BytesIO()
        with wave.open(out,'wb') as f:
            f.setnchannels(1);f.setsampwidth(2);f.setframerate(16000);f.writeframes(b''.join(frames))
        return out.getvalue()
def listen(stop,submit,status,meter,device):
    import sounddevice as sd,webrtcvad,audioop
    try:
        rate=int(sd.query_devices(device,'input')['default_samplerate'])
        size=round(rate*.03);seg=Segment();vad=webrtcvad.Vad(2);state=None;buf=b''
        with sd.RawInputStream(device=device,channels=1,samplerate=rate,dtype='int16',blocksize=size) as stream:
            status('Listening · cloud speech')
            while not stop.is_set():
                frame,overflow=stream.read(size)
                if overflow:seg=Segment();buf=b'';state=None;continue
                x,state=audioop.ratecv(bytes(frame),2,1,rate,16000,state)
                buf+=x
                while len(buf)>=960:
                    data,buf=buf[:960],buf[960:]
                    rms=audioop.rms(data,2);meter(min(100,rms//28))
                    wav=seg.feed(data,vad.is_speech(data,16000) and rms>105)
                    if wav and not stop.is_set():submit(wav)
    except Exception as e:stop.set();status('Microphone error · '+str(e)[:110])
