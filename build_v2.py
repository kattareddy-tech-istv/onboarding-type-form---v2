"""Build the Cast Onboarding Typeform V2 definitions from the live V1 definition.

Usage: python3 -I build_v2.py LIVE_JSON OUT_DIR

Outputs:
  v2_draft_create.json  body for POST /forms        (new draft copy, no ids)
  v2_live_update.json   body for PUT  /forms/{id}   (keeps ids of current fields)
  v2_change_report.txt  what changed and what stayed the same
"""
import copy
import json
import sys

LIVE, OUT = sys.argv[1], sys.argv[2]
live = json.load(open(LIVE, encoding="utf-8"))

R_GROUP_PERSONAL = "0a829c4f-57ad-4c68-991b-6a63900cd858"
R_COMPANY = "dc787bbe-872d-47bd-b698-7ac0aaabc77f"
R_DOB = "88bc9485-22cb-4c73-af7b-e4c8b2c2d419"
R_GROUP_SOCIAL = "359527f0-9837-4a6c-b297-d934dd1feb0a"
R_SOCIAL_OPTIONAL = {
    "61a5f68e-6ffc-433e-bcbe-012e50592a59",  # Instagram
    "f1c43a40-133c-445e-92d2-0b388636d08c",  # Facebook
    "d9ad4618-09da-4a80-aca7-646a54c3fa8e",  # LinkedIn
    "fa1fb33c-e119-41a0-8c9a-01c2dedd0b1d",  # TikTok
    "c6706fda-2cf4-49fa-8a59-4867d53d7e44",  # X / Twitter
}
R_SOCIAL_OTHERS = "61c8c766-1c66-44c0-99f3-ca3a3aa88cc5"
R_TAKEAWAYS = "2fce8c0d-85be-4593-aa75-8e604da04f1b"   # Q25
R_OLD_REEL = "social_reel_interview_direction"          # removed, replaced by S4
R_VISUAL = "06743df9-947c-4d49-bd83-54762367d1e4"      # Q27


def choice_field(ref, title, labels, multi=False, other=False, desc=None, vmin=None, vmax=None):
    props = {
        "randomize": False,
        "allow_multiple_selection": multi,
        "allow_other_choice": other,
        "vertical_alignment": True,
        "choices": [{"ref": f"{ref}_{i + 1}", "label": lab} for i, lab in enumerate(labels)],
    }
    if desc:
        props["description"] = desc
    val = {"required": True}
    if vmin is not None:
        val["min_selection"] = vmin
    if vmax is not None:
        val["max_selection"] = vmax
    return {"title": title, "ref": ref, "properties": props, "validations": val, "type": "multiple_choice"}


def text_field(ref, title, desc=None):
    props = {"description": desc} if desc else {}
    return {"title": title, "ref": ref, "properties": props, "validations": {"required": False}, "type": "short_text"}


S1 = choice_field(
    "social_active_platforms",
    "Which social media platforms do you actively post on (or plan to post on)?",
    ["Instagram", "LinkedIn", "Facebook", "TikTok", "YouTube / Shorts", "X (Twitter)",
     "None — not actively posting anywhere yet"],
    multi=True, other=True,
    desc="Select all that apply — skip accounts you rarely use or only browse.",
)
YOUTUBE = text_field("social_link_youtube", "YouTube")
INTRO = {
    "title": "Quick Social Content Preferences",
    "ref": "social_section_intro",
    "properties": {
        "description": "These quick questions help our team tailor any social clips, graphics, or promotional "
                       "content we create from your shoot so it fits your style (about 1 minute).",
        "button_text": "Continue",
        "hide_marks": True,
    },
    "type": "statement",
}
S2 = choice_field(
    "social_brand_focus",
    "For your social media content, how much of the focus should be on you personally vs. your business?",
    ["Personal Brand Primary — Lead primarily with me, my story, and my perspective, with my business in a supporting role.",
     "Balanced Blend — Equal spotlight on me as the face/voice and on what my business does.",
     "Business Primary — Keep me as the voice/spokesperson, with the main spotlight on my company and what we do."],
)
S3 = choice_field(
    "social_voice_flavor",
    "Which 1–2 styles feel most like your natural personality on camera?",
    ["Calm & Authoritative — Composed, steady, grounded presence",
     "Warm & Relatable — Friendly, empathetic, encouraging energy",
     "Practical & No-Fluff — Clear, down-to-earth, cuts straight to the point",
     "Lighthearted & Witty — Dry humor, clever, easygoing playfulness",
     "Expressive & Quirky — Animated, unconventional, big personality, unapologetically different",
     "Driven & Motivational — Upbeat, inspiring, high-conviction energy"],
    multi=True, vmin=1, vmax=2,
)
S4 = choice_field(
    "social_editorial_boldness",
    "When we turn what you share on camera into social clips and posts, how bold or attention-grabbing "
    "are you comfortable with us making the headlines and hooks?",
    ["Measured & Straightforward — Clear, grounded framing focused on helpful insights and real stories, without edgy or provocative hooks.",
     "Direct & Opinionated — A clear, confident point of view that isn't afraid to take a stand or push back on conventional thinking.",
     "Bold & Unapologetic — Punchy, attention-grabbing framing with strong, high-conviction takes meant to stand out and spark conversation."],
    desc="Everything stays within Inside Success TV brand standards — this simply tells us how far we can sharpen the framing.",
)
S5 = choice_field(
    "social_cta_comfort",
    "For your social media content, how much direct promotion (like inviting people to message you, "
    "book a call, or visit your website) are you comfortable with?",
    ["Story & Insights Only (Minimal/No Pitch) — Focus almost entirely on story, perspective, and expertise; let people reach out on their own.",
     "Balanced (Mostly Insights + Light Invites) — Lead with story and insights, with occasional soft invites to connect or learn more.",
     "Action-Oriented (Regular Invites) — Regularly include clear invites (messages, consultations, offers, or website visits) alongside story and insights."],
    desc="Social content naturally blends story and insights — this tells us how often to include direct invites to work with you.",
)
S6 = choice_field(
    "social_clip_pacing",
    "What pacing feel do you generally prefer for short video clips?",
    ["Calm & Unhurried — Relaxed, steady pacing, minimal captions, room for points to land",
     "Balanced — Moderate pacing, clean captions, steady momentum",
     "Fast & Punchy — Quick cuts, bolder captions, faster-moving openings"],
)
S7 = text_field(
    "social_creator_inspiration",
    "Optional: Name 1–2 people or brands whose social media style you like (and a few words on why, if you'd like).",
    desc="Just a directional reference to give our team a feel for the style you gravitate toward — "
         "we'll still keep everything authentic to you. (e.g., \"Sara Blakely — warm and funny,\" "
         "\"Dr. Peter Attia — calm and credible,\" \"Alex Hormozi — direct teaching.\")",
)
S8 = text_field(
    "social_style_avoid",
    "Optional: What do you NOT want your social media content to look, sound, or feel like?",
)
Q27_LABELS = [
    "Clean & Modern Minimalist — crisp layouts, uncluttered, contemporary",
    "Executive & Refined — polished, authoritative, editorial / high-end feel",
    "Warm & Approachable — inviting, organic, human, light feel",
    "Bold & High-Impact — strong typography, high contrast, vibrant and eye-catching",
    "Creative & Expressive — artistic, distinctive, non-corporate",
    "Rugged & Grounded — earthy, textured, hands-on, authentic",
]

log = []
fields = copy.deepcopy(live["fields"])
out = []
for f in fields:
    ref = f["ref"]
    if ref == R_OLD_REEL:
        log.append("REMOVED  social_reel_interview_direction (id eLMFZi0jq4nL), replaced by S4")
        continue
    if ref == R_GROUP_PERSONAL:
        for c in f["properties"]["fields"]:
            if c["ref"] == R_COMPANY:
                c["validations"]["required"] = True
                c["title"] = "*Company Name* (If you operate under your own name, enter your name here.)"
                log.append("CHANGED  Q10 Company Name: optional -> required, helper added in the title")
    if ref == R_GROUP_SOCIAL:
        d = f["properties"]["description"]
        f["properties"]["description"] = d.replace(" (list n/a if not applicable)", "")
        assert "n/a" not in f["properties"]["description"]
        log.append("CHANGED  Q13 group description: '(list n/a if not applicable)' removed")
        kids = []
        for c in f["properties"]["fields"]:
            if c["ref"] in R_SOCIAL_OPTIONAL:
                c["validations"]["required"] = False
                log.append(f"CHANGED  {c['title']} link: required -> optional")
            if c["ref"] == R_SOCIAL_OTHERS:
                kids.append(copy.deepcopy(YOUTUBE))
                log.append("ADDED    social_link_youtube (YouTube link, optional) before 'Others'")
            kids.append(c)
        f["properties"]["fields"] = kids
        out.append(copy.deepcopy(S1))
        log.append("ADDED    S1 social_active_platforms, after Date of Birth and before Social Media Links")
    if ref == R_VISUAL:
        f["title"] = "What visual look and feel do you want for your episode thumbnail, poster, and social graphics?"
        f["properties"]["description"] = "Guides fonts, layouts, and visual mood (separate from how you speak on camera)."
        f["properties"]["allow_multiple_selection"] = True
        f["properties"]["choices"] = [{"ref": f"visual_style_{i + 1}", "label": lab} for i, lab in enumerate(Q27_LABELS)]
        f["validations"] = {"required": True, "min_selection": 1, "max_selection": 2}
        log.append("CHANGED  Q27: new question text, 6 styles, select 1-2, optional -> required (same ref)")
    out.append(f)
    if ref == R_TAKEAWAYS:
        for new in (INTRO, S2, S3, S4, S5, S6, S7, S8):
            out.append(copy.deepcopy(new))
            log.append(f"ADDED    {new['ref']}")


def strip_ids(node):
    if isinstance(node, dict):
        return {k: strip_ids(v) for k, v in node.items() if k != "id"}
    if isinstance(node, list):
        return [strip_ids(v) for v in node]
    return node


base = {k: copy.deepcopy(v) for k, v in live.items() if k not in ("id", "_links", "fields")}

update = dict(base, fields=out)                      # ids of current fields are kept
draft = strip_ids(dict(base, fields=out))
draft["title"] = "DRAFT V2 - Inside Success TV - Mini OB Form (do not send to cast)"
draft["settings"]["is_public"] = True                # a preview link needs a public form


def refs(fs, acc=None):
    acc = [] if acc is None else acc
    for x in fs:
        acc.append(x["ref"])
        refs(x.get("properties", {}).get("fields", []), acc)
    return acc


old, new = refs(live["fields"]), refs(out)
kept = [r for r in old if r in new]
gone = [r for r in old if r not in new]
added = [r for r in new if r not in old]
assert gone == [R_OLD_REEL], gone
assert len(new) == len(set(new)), "duplicate refs"
assert len(added) == 10, added

# every untouched field must be byte-identical to the live definition
flat_old = {}
flat_new = {}


def flatten(fs, acc):
    for x in fs:
        y = {k: v for k, v in x.items()}
        kids = y.get("properties", {}).get("fields")
        if kids is not None:
            y = copy.deepcopy(y)
            y["properties"]["fields"] = [k["ref"] for k in kids]
            flatten(kids, acc)
        acc[x["ref"]] = y


flatten(live["fields"], flat_old)
flatten(out, flat_new)
touched = {R_COMPANY, R_GROUP_SOCIAL, R_VISUAL} | R_SOCIAL_OPTIONAL
identical = [r for r in kept if flat_old[r] == flat_new[r]]
differ = [r for r in kept if flat_old[r] != flat_new[r]]
assert set(differ) == touched, set(differ) ^ touched
assert update["logic"] == live["logic"]

json.dump(draft, open(f"{OUT}/v2_draft_create.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
json.dump(update, open(f"{OUT}/v2_live_update.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

rep = []
rep.append(f"Source form: {live['id']}  \"{live['title']}\"")
rep.append(f"Fields in V1: {len(old)}   Fields in V2: {len(new)}")
rep.append(f"Kept refs: {len(kept)}   Identical to V1: {len(identical)}   Changed: {len(differ)}   Added: {len(added)}   Removed: {len(gone)}")
rep.append("Jump logic (headshot -> PR email): identical to V1")
rep.append("")
rep.extend(log)
rep.append("")
rep.append("New refs: " + ", ".join(added))
open(f"{OUT}/v2_change_report.txt", "w", encoding="utf-8").write("\n".join(rep) + "\n")
print("\n".join(rep))
