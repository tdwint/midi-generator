class MIDIGenerator:
    def __init__(self, tempo=120, resolution=480):
        self.tempo = tempo
        self.resolution = resolution
        self.tracks = []

    def add_track(self, track):
        self.tracks.append(track)

    def generate_midi(self, filename):
        from mido import Message, MidiFile, MidiTrack

        midi = MidiFile()
        for track in self.tracks:
            midi_track = MidiTrack()
            for msg in track:
                midi_track.append(Message(msg['type'], note=msg['note'], time=msg['time']))
            midi.tracks.append(midi_track)
        midi.save(filename)

    def set_tempo(self, tempo):
        self.tempo = tempo

    def set_resolution(self, resolution):
        self.resolution = resolution
