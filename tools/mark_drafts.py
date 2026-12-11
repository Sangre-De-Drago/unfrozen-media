"""Work the handle @unfrozen.music into finished draft videos (run by .github/workflows/mark-drafts.yml).
marks/requests/<batch>.json: {"items": [{"file": "drafts/<folder>/<key>.mp4", "dur": s, "tr": [[a, b], ...], "bl": [[a, b], ...]}]} - the seconds in which the small
half-transparent @unfrozen.music stands in the upper right (tr) or the lower left (bl): it changes corner with every scene and gives way to the closing
BY @unfrozen.music, as the render kit does at encoding (figkit.handle_mark).  The overlays: tools/mark/tr_30.png, bl_30.png (1080 x 1920, RGBA).
Each video is encoded once more with the settings of the kit's final (x264 crf 17, 30 fps, BT.709); the sound is copied.  marks/done/<batch>.json lists what was done."""
import json, os, subprocess, sys
def en(sp): return '+'.join('between(t,%.3f,%.3f)' % (a, b) for a, b in sp) or '0'
def mark(it):
    f = it['file']; tmp = f[:-4] + '_mark.mp4'
    fg = "[0:v][1:v]overlay=0:0:enable='%s'[m1];[m1][2:v]overlay=0:0:enable='%s'[v]" % (en(it['tr']), en(it['bl']))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-loop', '1', '-i', 'tools/mark/tr_30.png', '-loop', '1', '-i', 'tools/mark/bl_30.png', '-filter_complex', fg, '-map', '[v]', '-map', '0:a',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-maxrate', '9M', '-bufsize', '13M', '-profile:v', 'high', '-level', '4.2', '-pix_fmt', 'yuv420p', '-r', '30', '-g', '60',
                    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'copy', '-t', '%.3f' % it['dur'], '-map_metadata', '-1', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, f)
for b in sys.argv[1:]:
    req = json.load(open('marks/requests/%s.json' % b)); done = []
    for it in req['items']:
        if not os.path.exists(it['file']): done.append(dict(file=it['file'], error='missing')); continue
        try: mark(it); done.append(dict(file=it['file'], ok=True))
        except Exception as e: done.append(dict(file=it['file'], error=str(e)))
        print(it['file'], done[-1], flush=True)
    os.makedirs('marks/done', exist_ok=True); json.dump(done, open('marks/done/%s.json' % b, 'w'), indent=1)
