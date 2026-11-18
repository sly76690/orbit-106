"""NIGHT TAPES: an additional embedded bank of dark 1980s synth sounds, with ready-to-play sequences.
Every sound and sequence is original (no patch, theme or melody copied). Usage: python3 tools/night_tapes.py"""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from midnight_signals import COMMON, PAD, BASS, BRASS, LEAD

ROOT = Path(__file__).resolve().parents[1]
BANK = "NIGHT TAPES"
# Sequenced plucks: short envelopes, a filter that snaps shut, an echo on the beat.
PLUCK = dict(attack=.002, decay=.32, sustain=0, release=.25, fattack=.001, fdecay=.22, fsustain=.05, frelease=.22,
    cutoff=700, env=.55, resonance=.3, chorusMode=1, chorus=.3, delayMix=.14, delaySync=5, delayFeedback=.32,
    reverbType=2, reverbMix=.18, arpGate=.5)
# Sequence text: steps separated by ';', notes by ','; r = rest. The lowest held key transposes from the first step.
SOUNDS = [
 ("SEQ - Basement Arp", PLUCK, dict(jupiterMix=1, osc2Shape=1, osc2Width=.35, detune=8, cutoff=620, resonance=.35, env=.6,
    arpTempo=108, arpDivision=2, rate=.07, lfoFilter=.35, lfoShape=0),
  "45;52;57;60;64;60;57;52;45;52;57;60;65;60;57;52;41;48;53;57;60;57;53;48;43;50;55;59;62;59;55;50",
  "Arpège qui tourne en boucle dans le noir ; PLAY, puis une touche pour transposer."),
 ("SEQ - Flicker Lights", PLUCK, dict(gain=1.0, jupiterMix=.6, wave=1, width=.3, pwm=.25, osc1Shape=1, cutoff=1400, env=.45, decay=.55, release=.4,
    arpTempo=96, arpDivision=1, delaySync=5, delayMix=.2, delayFeedback=.42, reverbMix=.22),
  "69;r;72;76;r;74;72;r;69;r;67;69;r;64;r;r",
  "Notes isolées qui clignotent dans l'écho pointé ; laisser respirer."),
 ("SEQ - Tape Loop Bass", BASS, dict(gain=.9, jupiterMix=1, osc2Shape=1, osc2Width=.3, cutoff=360, resonance=.35, env=.5,
    fdecay=.16, sustain=.5, release=.08, voiceDrive=.4, arpTempo=116, arpDivision=2, arpGate=.55, delayMix=0),
  "40;40;52;40;40;50;40;47;40;40;52;40;43;45;47;50",
  "Basse en doubles croches, l'octave qui saute ; une touche grave la déplace."),
 ("SEQ - Cold Radio", PLUCK, dict(gain=.9, jupiterMix=1, oscSync=1, osc2Tune=12, oscLayer=.75, osc1Octave=3, cutoff=2400, resonance=.15, env=.3,
    envPitch=7, decay=.5, release=.4, arpTempo=100, arpDivision=2, delaySync=6, delayMix=.18, reverbMix=.24),
  "76;r;79;r;83;r;79;76;r;74;r;71;r;74;76;r",
  "Petites cloches synchronisées, comme un signal capté de loin."),
 ("SEQ - Woods At Night", PAD, dict(jupiterMix=.7, attack=.02, decay=1.0, sustain=.5, release=1.2, fattack=.03, fdecay=.8,
    fsustain=.3, frelease=1.0, cutoff=900, env=.35, arpTempo=84, arpDivision=1, arpGate=.85, reverbMix=.28, reverbType=2),
  "57,60,64;r;r;57,60,64;r;55,59,62;r;r;53,57,60;r;r;53,57,60;r;55,59,62;r;r",
  "Accords posés qui avancent lentement dans la forêt ; PLAY et écouter."),
 ("SEQ - Pulse Chase", BASS, dict(gain=.9, jupiterMix=.5, wave=1, sub=.8, osc1Shape=1, osc2Shape=4, cutoff=420, resonance=.3,
    env=.55, fdecay=.14, sustain=.4, release=.07, voiceDrive=.5, fxDrive=.06, arpTempo=128, arpDivision=2, arpGate=.45,
    delaySync=9, delayMix=.06, delayFeedback=.2),
  "38;50;38;45;38;50;38;48;36;48;36;43;36;48;36;46",
  "Poursuite pulsée à 128 ; transposer d'une touche à chaque mesure."),
 ("PAD - Static Snow", PAD, dict(jupiterMix=.3, wave=1, pwm=.5, noise=.08, cutoff=1000, env=.2, chorusMode=2, chorus=.5,
    rate=.25, attack=1.4, release=4.0, reverbType=2, reverbMix=.26),
  None, "Nappe DCO pulsée avec un voile de souffle, comme une télé restée allumée."),
 ("PAD - Empty Arcade", PAD, dict(jupiterMix=1, detune=12, filterRoute=4, filterBlend=.35, cutoff=800, env=.25,
    filterBType=1, slopeB=0, cutoffB=2400, resonanceB=.3, envB=.15, rate=.11, lfoFilter=.25, reverbMix=.24),
  None, "Scies désaccordées sur deux filtres ; accords mineurs tenus."),
 ("PAD - Long Hallway", PAD, dict(jupiterMix=1, osc2Octave=2, oscLayer=.4, detune=6, cutoff=480, resonance=.25, env=.3,
    attack=2.0, fattack=3.0, release=5.0, frelease=5.0, age=.6, reverbType=2, reverbSize=.9, reverbMix=.3, atFilter=.4),
  None, "Nappe sombre avec l'octave grave ; notes longues, pression pour ouvrir."),
 ("PAD - Frozen Pond", PAD, dict(jupiterMix=.8, osc1Shape=1, vco1Width=.3, osc2Shape=1, osc2Width=.42, vcoPwm=.35,
    hpfFreq=.55, cutoff=2600, env=.15, delaySync=5, delayMix=.15, delayFeedback=.4, reverbMix=.24),
  None, "Nappe claire et fine, le grave coupé ; dans l'aigu, avec l'écho."),
 ("BASS - Cassette Bass", BASS, dict(gain=.9, jupiterMix=.2, wave=1, width=.35, sub=.9, cutoff=320, resonance=.3, env=.45,
    fdecay=.2, voiceDrive=.35),
  None, "Basse DCO pulsée et ronde ; croches régulières."),
 ("BASS - Low Hum", BASS, dict(gain=.95, jupiterMix=1, osc1Shape=3, osc2Shape=2, oscLayer=.3, cutoff=240, resonance=.1, env=.1,
    sustain=.95, release=.3, fdecay=.6, legato=1, portamento=.05, voiceDrive=.15),
  None, "Grondement grave et continu ; notes longues sous les nappes."),
 ("LEAD - Walkie Talkie", LEAD, dict(oscSync=1, osc2Tune=7, oscLayer=.7, hpfFreq=.6, cutoff=2000, resonance=.35, env=.25,
    delaySync=6, delayMix=.18, reverbMix=.16),
  None, "Lead nasal et grésillant, le grave coupé ; phrases courtes."),
 ("LEAD - Bike Ride", LEAD, dict(osc1Shape=0, osc2Shape=0, detune=9, oscLayer=.5, cutoff=1600, env=.25, portamento=.08,
    delaySync=5, delayMix=.16, reverbMix=.2),
  None, "Deux scies et un glide ; mélodie qui file la nuit, molette pour le vibrato."),
 ("BRASS - VHS Brass", BRASS, dict(jupiterMix=.9, detune=11, cutoff=1200, env=.4, age=.6, chorusMode=2, chorus=.3,
    reverbType=0, reverbMix=.2),
  None, "Cuivres larges et un peu usés, comme une bande trop écoutée ; accords."),
 ("BRASS - Night Keys", BRASS, dict(jupiterMix=.5, wave=1, width=.4, osc1Shape=1, vco1Width=.4, attack=.004, decay=1.2,
    sustain=.25, release=.6, fattack=.002, fdecay=.7, fsustain=.15, cutoff=1500, env=.35, chorusMode=1, chorus=.35, reverbMix=.18),
  None, "Clavier pulsé à l'attaque nette ; accords piqués."),
]

def generate():
    folder = ROOT/'Presets'/'NightTapes'
    folder.mkdir(parents=True, exist_ok=True)
    for name, family, settings, sequence, _ in SOUNDS:
        values = COMMON | family | settings
        attributes = dict(stateVersion='5', program='0', modified='0', soundName=name, bank=BANK)
        if sequence: attributes['sequence'] = sequence
        root = ET.Element('OrbitState', **attributes)
        for key, value in sorted(values.items()): ET.SubElement(root, 'PARAM', id=key, value=str(float(value)))
        ET.indent(root, space='  ')
        ET.ElementTree(root).write(folder/(name+'.orbitpreset'), encoding='utf-8', xml_declaration=True)
    text = ['# Night Tapes', '', '16 sons originaux dans l’esprit des synthés sombres des années 80, dont 6 avec leur séquence prête à jouer.',
            'Aucun patch, thème ou mélodie existant n’est copié.', '',
            'Ouvrir l’afficheur du preset, section **NIGHT TAPES**. Sur les sons SEQ : PLAY dans SEQUENCER, puis une touche pour transposer.', '',
            '| Son | Jeu conseillé |', '|---|---|']
    for name, _, _, _, description in SOUNDS: text.append(f'| {name} | {description} |')
    (folder/'README.md').write_text('\n'.join(text)+'\n')
    print(f'{len(SOUNDS)} presets written to {folder}')

if __name__ == '__main__': generate()
