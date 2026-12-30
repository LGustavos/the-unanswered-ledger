"""Local CLI for episode scaffolding, validation, and basic FFmpeg rendering."""
from __future__ import annotations
import argparse, csv, json, shutil, subprocess, sys
from pathlib import Path

def template(slug: str) -> dict[str, str]:
    base = Path("episodes") / slug
    return {
      str(base/"brief.md"): f"# Episode brief: {slug}\n\n## Central question\nTODO\n\n## Scope and exclusions\nTODO\n\n## Audience promise\nTODO\n",
      str(base/"research/sources.md"): "# Source register\n\nRecord title, author/institution, date, URL, type, inspected content, limitations, and access date.\n",
      str(base/"research/research-notes.md"): "# Research notes\n\n## Chronology\nTODO\n\n## Competing explanations\nTODO\n\n## Gaps and contradictions\nTODO\n",
      str(base/"research/claims.csv"): "claim_id,claim,status,source_ids,confidence,notes\n",
      str(base/"script/outline.md"): "# Story outline\n\nTODO\n",
      str(base/"script/narration.md"): "# Narration\n\nTODO — write only after research and claim review.\n",
      str(base/"production/shot-list.csv"): "asset_id,script_section,duration_seconds,visual_description,source_or_prompt,rights_status,attribution,authenticity_label,notes\n",
      str(base/"production/timeline.example.json"): json.dumps({"narration":"production/audio/narration.wav","width":1920,"height":1080,"fps":30,"scenes":[{"image":"production/visuals/shot-001.jpg","duration":8,"caption":""}]},indent=2)+"\n",
      str(base/"publishing/metadata.md"): "# YouTube package\n\n## Title options\nTODO\n\n## Description\nTODO\n\n## Chapters\nTODO\n\n## Credits and sources\nTODO\n\n## Thumbnail brief\nTODO\n",
      str(base/"publishing/review-checklist.md"): "# Human review checklist\n\n- [ ] Claims checked against sources\n- [ ] Disputed claims qualified\n- [ ] No invented quotations or scenes\n- [ ] Visual rights and attribution checked\n- [ ] AI reconstructions labeled\n- [ ] Audio licenses checked\n- [ ] Full video watched end to end\n- [ ] Thumbnail and metadata accurate\n- [ ] Final human approval recorded\n",
      str(base/"production/audio/.gitkeep"):"", str(base/"production/visuals/.gitkeep"):"", str(base/"output/.gitkeep"):""
    }

def init_episode(slug: str) -> int:
    if not slug or any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_" for c in slug):
        print("Invalid slug. Use letters, numbers, hyphens, or underscores.",file=sys.stderr); return 2
    created=0
    for name,content in template(slug).items():
        p=Path(name)
        if p.exists(): print(f"Skip existing: {p}"); continue
        p.parent.mkdir(parents=True,exist_ok=True); p.write_text(content,encoding="utf-8"); created+=1
    print(f"Workspace ready: episodes/{slug} ({created} files created)"); return 0

def check_episode(path: Path) -> int:
    errors=[]; warnings=[]
    if not path.is_dir(): print(f"ERROR: directory not found: {path}"); return 2
    for rel in ["brief.md","research/sources.md","research/claims.csv","script/narration.md","production/shot-list.csv","publishing/review-checklist.md"]:
        if not (path/rel).is_file(): errors.append(f"Missing {rel}")
    claims=path/"research/claims.csv"
    if claims.exists():
        try:
            with claims.open(encoding="utf-8",newline="") as f: rows=list(csv.DictReader(f))
            for n,row in enumerate(rows,2):
                if not row.get("claim_id") or not row.get("claim"): errors.append(f"claims.csv row {n}: claim_id and claim required")
                status=(row.get("status") or "").lower()
                if status in {"verified","supported"} and not row.get("source_ids"): errors.append(f"{row.get('claim_id')} has no source_ids")
                if status in {"unverified","unknown"}: warnings.append(f"{row.get('claim_id')} is unverified")
        except Exception as exc: errors.append(f"Could not read claims.csv: {exc}")
    narration=path/"script/narration.md"
    if narration.exists() and "TODO" in narration.read_text(encoding="utf-8"): warnings.append("Narration contains TODO markers")
    if not (path/"publishing/fact-check-report.md").exists(): warnings.append("No fact-check report found")
    for x in errors: print("ERROR:",x)
    for x in warnings: print("WARNING:",x)
    if not errors and not warnings: print("PASS: basic structure checks passed")
    print(f"Summary: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0

def render_episode(path: Path) -> int:
    timeline=path/"production/timeline.json"
    if not timeline.exists(): print("Missing timeline.json; copy timeline.example.json and update asset paths."); return 2
    if not shutil.which("ffmpeg"): print("FFmpeg not found on PATH."); return 2
    try: data=json.loads(timeline.read_text(encoding="utf-8"))
    except Exception as exc: print(f"Invalid timeline JSON: {exc}"); return 2
    narration=path/data.get("narration",""); scenes=data.get("scenes",[])
    if not narration.is_file(): print(f"Missing narration: {narration}"); return 2
    if not scenes: print("Timeline has no scenes."); return 2
    for scene in scenes:
        asset=path/scene.get("image","")
        if not asset.is_file(): print(f"Missing visual: {asset}"); return 2
        if float(scene.get("duration",0))<=0: print("Scene durations must be positive."); return 2
    out=path/"output"; out.mkdir(parents=True,exist_ok=True); concat=out/"ffmpeg-concat.txt"
    lines=[]
    for s in scenes:
        p=(path/s["image"]).resolve().as_posix().replace("'","'\\''")
        lines += [f"file '{p}'",f"duration {float(s['duration']):.3f}"]
    last=(path/scenes[-1]["image"]).resolve().as_posix().replace("'","'\\''"); lines.append(f"file '{last}'")
    concat.write_text("\n".join(lines)+"\n",encoding="utf-8")
    w,h,fps=int(data.get("width",1920)),int(data.get("height",1080)),int(data.get("fps",30))
    silent=out/"picture.mp4"; final=out/"episode.mp4"
    commands=[["ffmpeg","-y","-f","concat","-safe","0","-i",str(concat),"-vf",f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,format=yuv420p","-r",str(fps),"-an","-c:v","libx264","-pix_fmt","yuv420p",str(silent)],["ffmpeg","-y","-i",str(silent),"-i",str(narration),"-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",str(final)]]
    for cmd in commands:
        if subprocess.run(cmd).returncode: print("FFmpeg render failed."); return 1
    print(f"Rendered: {final}"); print("Basic still-image assembly only: review pacing, audio, captions, and rights manually."); return 0

def main() -> None:
    p=argparse.ArgumentParser(prog="ledger"); sub=p.add_subparsers(dest="command",required=True)
    a=sub.add_parser("init-episode"); a.add_argument("slug")
    b=sub.add_parser("check"); b.add_argument("path",type=Path)
    c=sub.add_parser("render"); c.add_argument("path",type=Path)
    x=p.parse_args(); code=init_episode(x.slug) if x.command=="init-episode" else check_episode(x.path) if x.command=="check" else render_episode(x.path)
    raise SystemExit(code)

if __name__=="__main__": main()
