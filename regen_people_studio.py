from google import genai
from google.genai import types

client = genai.Client(api_key='AIzaSyCP_wD7ORGxXzgNRXogP_ZoCC_nt7UiBdc')

people_base = '/Users/miaro/claude/job/portfolio/brand_sites/obscura/images/people'
studio_base = '/Users/miaro/claude/job/portfolio/brand_sites/obscura/images/studio'

PORTRAIT_TECH = (
    "Camera: ~85mm portrait lens, natural studio daylight from a tall side window (cool soft "
    "Nordic / Seoul afternoon light), shallow-to-medium depth of field, the subject tack-sharp with "
    "the studio interior softly defocused behind. Photography style: refined editorial architect "
    "headshot in the spirit of portraits by Annie Leibovitz for Architectural Record, Brigitte "
    "Lacombe, or Iwan Baan's portrait work — restrained, intelligent, contemplative. Subtle film "
    "grain, magazine-grade. NO heavy retouching, natural skin texture preserved. "
    "STRICTLY: NO text, NO logos, NO signage, NO watermark, NO Pinterest UI icons, NO fashion "
    "glamour, NO heavy makeup, NO commercial smile — just a calm composed expression. "
)

ARCH_TECH_HORIZ = (
    "Camera: HORIZONTAL 16:9 cinematic landscape composition, ~24-35mm architectural framing, "
    "eye-level. Natural light only. Magazine-grade architectural editorial style (Iwan Baan, "
    "Helene Binet coded). Subtle film grain. "
    "STRICTLY: NO text, NO logos, NO signage, NO watermark, NO Pinterest UI icons, NO HDR, NO renders. "
)

PALETTE_RULES_ARCH = (
    "Strict palette: pure white plaster, exposed concrete in cool gray, pale oak timber, dark "
    "steel, glass. Absolutely NO bright colors, NO red, NO blue, NO yellow, NO golden tones, NO "
    "marble, NO glossy polished surfaces. Strictly muted natural materials only. "
)

images = [
    # ---------- FOUNDERS (3:4 vertical portraits) ----------
    {
        "path": f"{people_base}/founder_han.jpg",
        "prompt": (
            "Editorial architect portrait — VERTICAL 3:4 portrait composition. "
            "Subject: Han Jin-hee (한진희), a refined Korean female architect, mid-50s. "
            "Appearance: shoulder-length straight hair worn down or in a soft low chignon, with "
            "subtle threads of natural silver visible at the temples (NOT fully gray, just subtle "
            "salt-and-pepper). Calm intelligent face with subtly defined features, slightly weathered "
            "with the quietness of a thinking person, no heavy makeup (just neutral skin tone, "
            "perhaps a touch of natural lip), small simple silver hoop earrings or none at all. "
            "Wearing a CHARCOAL DARK GRAY MERINO TURTLENECK SWEATER (fine knit, simple, no logos), "
            "or a simple dark navy linen collared shirt. "
            "Posture: standing or seated, slightly turned three-quarter to the camera, hands resting "
            "on a pale oak worktable in front of her (a corner of an architectural model and a "
            "rolled trace paper visible at the bottom edge of the frame). Looking at the camera with "
            "a calm contemplative expression — not smiling, not stern, just present. "
            "Setting: the OBSCURA Seoul studio interior — softly defocused white plaster wall behind "
            "her with a single architectural section drawing pinned to it (abstract dark line work, "
            "no readable text), a glimpse of a tall pale oak shelf with material samples visible at "
            "the right edge of the frame. Soft cool Seoul afternoon daylight from a window at "
            "camera-left, casting gentle directional light across her face. "
            "VERTICAL 3:4 portrait. " + PORTRAIT_TECH
        ),
    },
    {
        "path": f"{people_base}/founder_mikkel.jpg",
        "prompt": (
            "Editorial architect portrait — VERTICAL 3:4 portrait composition. "
            "Subject: Mikkel Sorensen, a refined Danish male architect, mid-50s. "
            "Appearance: short close-cropped salt-and-pepper hair (mostly silver gray with a few "
            "darker strands remaining), short well-trimmed silver-gray beard, weathered intelligent "
            "Scandinavian face with kind blue-gray eyes, subtle forehead lines from years of squinting "
            "at sites. No glasses (or very thin minimalist round black acetate frames — choose one). "
            "Wearing a DARK CHARCOAL FINE WOOL CREWNECK SWEATER (simple, no logos, slightly textured "
            "merino) over a slim white collared linen shirt with the collar visible. "
            "Posture: standing slightly turned three-quarter to camera, one hand casually resting "
            "in a trouser pocket, the other resting on the back of a Wegner-style pale oak chair. "
            "Looking at the camera with a calm contemplative expression — not smiling, just composed. "
            "Setting: the OBSCURA Copenhagen studio interior — softly defocused exposed board-formed "
            "concrete wall behind him with a tall vertical window letting in cool overcast Nordic "
            "daylight at camera-right. A glimpse of a pale oak worktable with rolled drawings and "
            "a small physical scale model at the left edge of the frame. "
            "VERTICAL 3:4 portrait. " + PORTRAIT_TECH
        ),
    },

    # ---------- PARTNERS (1:1 square headshots) ----------
    {
        "path": f"{people_base}/partner_park.jpg",
        "prompt": (
            "Editorial architect headshot — SQUARE 1:1 composition. "
            "Subject: Park Min-jung (박민정), a Korean female architect, late 40s, partner-level "
            "senior. "
            "Appearance: chin-length straight bob with a side part, fully natural dark brown hair, "
            "intelligent calm face, no heavy makeup. Small thin gold-rimmed glasses. "
            "Wearing a SIMPLE BLACK FINE WOOL CREWNECK SWEATER (no logos, no patterns). "
            "Posture: head and shoulders, three-quarter turn, looking calmly at camera. "
            "Setting: softly defocused concrete wall background with subtle texture, soft cool side "
            "light from camera-left. "
            "SQUARE 1:1. " + PORTRAIT_TECH
        ),
    },
    {
        "path": f"{people_base}/partner_lund.jpg",
        "prompt": (
            "Editorial architect headshot — SQUARE 1:1 composition. "
            "Subject: Andreas Lund, a Danish male architect, mid-40s, partner-level senior. "
            "Appearance: short medium-brown hair, neatly cut, a few subtle gray strands at temples, "
            "clean-shaven or very light scruff, kind intelligent Scandinavian face, blue eyes. "
            "Wearing a DARK NAVY MERINO CREWNECK SWEATER. "
            "Posture: head and shoulders, three-quarter turn, calm composed expression. "
            "Setting: softly defocused pale oak wood-paneled background, soft cool Nordic side light "
            "from camera-left. "
            "SQUARE 1:1. " + PORTRAIT_TECH
        ),
    },
    {
        "path": f"{people_base}/partner_lee.jpg",
        "prompt": (
            "Editorial architect headshot — SQUARE 1:1 composition. "
            "Subject: Lee Hye-rim (이혜림), a Korean female architect, mid-30s, partner-level "
            "associate. "
            "Appearance: long straight dark hair pulled back in a low ponytail, refined intelligent "
            "face, subtle natural makeup, small simple stud earrings. "
            "Wearing a CHARCOAL GRAY FINE-KNIT TURTLENECK. "
            "Posture: head and shoulders, three-quarter turn, calm thoughtful expression. "
            "Setting: softly defocused white plaster wall background, soft directional cool side "
            "light. "
            "SQUARE 1:1. " + PORTRAIT_TECH
        ),
    },
    {
        "path": f"{people_base}/partner_christensen.jpg",
        "prompt": (
            "Editorial architect headshot — SQUARE 1:1 composition. "
            "Subject: Sofie Christensen, a Danish female architect, mid-30s, partner-level "
            "associate. "
            "Appearance: shoulder-length straight blonde hair (natural light wheat blonde, NOT "
            "platinum) pulled half back behind one ear, refined Scandinavian face, no heavy makeup. "
            "Wearing a SIMPLE BLACK SILK BLOUSE or a CHARCOAL MERINO CREWNECK. "
            "Posture: head and shoulders, three-quarter turn, calm composed expression. "
            "Setting: softly defocused exposed concrete wall background, soft cool Nordic side "
            "light from camera-left. "
            "SQUARE 1:1. " + PORTRAIT_TECH
        ),
    },

    # ---------- TEAM GROUP SHOT (16:9) ----------
    {
        "path": f"{people_base}/team_group.jpg",
        "prompt": (
            "Wide editorial architectural-studio scene. HORIZONTAL 16:9. "
            "An ATMOSPHERIC, slightly defocused view of the OBSCURA Seoul studio at work. "
            "View: a wide shot of an open-plan architecture studio interior — long pale oak "
            "worktables stretching down the length of the room, on each table architectural "
            "drawings, scale models, samples, laptops, rolled trace papers. "
            "Walls: exposed board-formed pale concrete (cool gray), with a few large architectural "
            "drawings pinned at intervals (visible only as abstract dark line work, NO readable "
            "text). High pale oak coffered ceiling with deep rhythmic beams. Tall vertical windows "
            "at the far end of the room flood the space with soft cool Seoul afternoon daylight, "
            "creating a luminous depth-of-field falloff. "
            "Around the tables: SIX TO EIGHT ARCHITECTS at work — visible in the scene from various "
            "angles, BUT all of them are SHOWN ONLY FROM ANGLES THAT DO NOT SHOW THEIR FACES "
            "(seen from behind, or in profile so far that the face is in deep shadow, or hunched "
            "over a model so the head is bowed). The figures are intentionally environmental — they "
            "are part of the studio's atmosphere, not individual portraits. Some are seated at "
            "tables, some standing by a model, some at a wall reviewing pinned drawings. "
            "All are wearing muted dark/neutral clothing (charcoal, black, navy, dark olive — NO "
            "bright colors). "
            "Light: cool soft afternoon daylight, slightly silvery, with subtle bounce off the "
            "concrete walls. The mood is hushed, methodical, focused — the studio in the quiet "
            "hour of late afternoon. "
            "Composition: wide architectural framing, slightly low angle, deep depth of field with "
            "the foreground table sharp and the figures in middle distance softly defocused. "
            + PALETTE_RULES_ARCH + ARCH_TECH_HORIZ
        ),
    },

    # ---------- STUDIO ADDITIONAL (16:9) ----------
    {
        "path": f"{studio_base}/studio_workspace.jpg",
        "prompt": (
            "OBSCURA Architects — studio interior overview. HORIZONTAL 16:9. "
            "View: a wide architectural shot of the OBSCURA Seoul studio space at work, EMPTY of "
            "people. The view captures a long perspective down the length of the studio. Long pale "
            "oak worktables stretch the depth of the room (about 12m), each set with rolled trace "
            "papers, sharpened pencils in simple ceramic cups, small physical models in white "
            "chipboard, and laptop computers (closed). "
            "Walls: exposed board-formed pale concrete on the long walls, a single LONG PIN-UP WALL "
            "on the right covered with architectural drawings (abstract dark line work — sections, "
            "elevations, plans, NO readable text), spaced in a careful editorial layout. "
            "Ceiling: high pale oak coffered ceiling with deep parallel beams. "
            "Far end: a TALL FLOOR-TO-CEILING WINDOW (about 4m tall) flooding the room with cool "
            "Seoul afternoon daylight. "
            "Floor: polished concrete in cool light gray. "
            "Furniture: pale oak worktables, simple Wegner-style oak chairs, no clutter. "
            "Mood: hushed, methodical, restrained — the studio at rest, with all signs of recent "
            "work in place but no figures present. "
            + PALETTE_RULES_ARCH + ARCH_TECH_HORIZ
        ),
    },
    {
        "path": f"{studio_base}/studio_models.jpg",
        "prompt": (
            "OBSCURA Architects — studio detail, model-making bench. HORIZONTAL 16:9. "
            "View: a tightly cropped detail shot of a long PALE OAK WORKBENCH with three or four "
            "physical architectural SCALE MODELS arranged on top, EMPTY of people. "
            "The models are at different scales (1:200, 1:100, 1:50), constructed in raw chipboard, "
            "balsa wood, and small slabs of cast plaster. They show buildings as pure volumetric "
            "studies — long horizontal pavilions, tall narrow towers, courtyard houses — NO figures "
            "or trees inside the models, just architecture-only studies. The largest model "
            "(centerpiece) is a 1:50 study of a long horizontal stone pavilion with a deep "
            "cantilevered slab, clearly the JEJU STONE PAVILION study model. "
            "Surrounding the models on the table: a few rolled tracing papers, a sharp pencil, a "
            "small precise architectural scale ruler, a tiny X-Acto blade resting on a cutting mat, "
            "a brass weight holding a corner of paper. "
            "Wall behind: white plaster, with a single architectural section drawing pinned at the "
            "left edge of the frame (NO readable text). "
            "Light: soft cool Seoul afternoon daylight raking gently from a window at camera-left, "
            "casting subtle shadows from the models onto the oak surface. "
            "Composition: HORIZONTAL 16:9, ~50mm framing, slight three-quarter angle on the table. "
            "Mood: scholarly, methodical, the architect's room of studies. "
            + PALETTE_RULES_ARCH + ARCH_TECH_HORIZ
        ),
    },

    # ---------- CONTACT OFFICE EXTERIORS (16:9) ----------
    {
        "path": f"{studio_base}/office_seoul.jpg",
        "prompt": (
            "OBSCURA Architects — Seoul HQ exterior. HORIZONTAL 16:9. "
            "View: the entrance facade of OBSCURA's Seoul studio in Seongsu-dong's repurposed "
            "industrial district. A 3-story converted RED BRICK WAREHOUSE (1970s industrial "
            "vernacular, hand-laid coursing visible, slightly weathered) with a quietly modern "
            "intervention by OBSCURA: at the ground floor, the warehouse's original concrete bay "
            "has been opened up into a TALL DOUBLE-HEIGHT GLASS ENTRY (slim dark steel mullions "
            "frame full-height glazing, about 3m wide x 5m tall), revealing a glimpse of the "
            "studio's pale oak interior beyond. "
            "Above the entry, a SMALL DISCREET HORIZONTAL DARK STEEL PLATE is mounted to the brick "
            "(the studio's identifier — but NO readable text, just an abstract dark plate). "
            "Surroundings: the cobbled Seongsu street with a single mature ginkgo tree to the right, "
            "a glimpse of an adjacent renovated warehouse building. Cool overcast Seoul afternoon "
            "light. "
            "Composition: ground-level three-quarter view of the entrance, slightly low angle. "
            "Mood: quietly contemporary against industrial heritage. "
            + PALETTE_RULES_ARCH + ARCH_TECH_HORIZ
        ),
    },
    {
        "path": f"{studio_base}/office_copenhagen.jpg",
        "prompt": (
            "OBSCURA Architects — Copenhagen studio exterior. HORIZONTAL 16:9. "
            "View: the facade of OBSCURA's Copenhagen office in the Vesterbro district. A 4-story "
            "early 20th-century building with classic Vesterbro-coded character: slightly weathered "
            "PALE PLASTER FACADE (warm off-white, NOT bright), slim painted dark steel window "
            "frames, traditional vertical PALE BIRCH double-paned windows. "
            "At the ground floor: a quiet contemporary OBSCURA-designed shopfront — full-height "
            "glazing in slim DARK STEEL frames, revealing a glimpse of the studio's interior with "
            "a long pale oak worktable visible beyond. The historic building above is preserved; "
            "only the ground-floor entry is contemporary. "
            "Above the entry, a SMALL DISCREET HORIZONTAL DARK STEEL IDENTIFIER PLATE is mounted "
            "to the plaster (NO readable text). "
            "Surroundings: a quiet Vesterbro street, a few bicycles parked along the curb, a single "
            "mature linden tree on the sidewalk, cool overcast Copenhagen daylight, slightly cool "
            "blue-gray tonality. "
            "Composition: three-quarter view of the entrance facade, eye-level. "
            "Mood: modest, refined, the maison's quiet European outpost. "
            + PALETTE_RULES_ARCH + ARCH_TECH_HORIZ
        ),
    },
]

total = len(images)
for i, item in enumerate(images, 1):
    fname = item['path'].split('/')[-1]
    print(f"[{i}/{total}] {fname} 생성 중...")
    response = client.models.generate_content(
        model='gemini-3-pro-image-preview',
        contents=item['prompt'],
        config=types.GenerateContentConfig(
            response_modalities=['TEXT', 'IMAGE']
        )
    )
    saved = False
    for part in response.candidates[0].content.parts:
        if part.inline_data:
            with open(item['path'], 'wb') as f:
                f.write(part.inline_data.data)
            print(f"     ✓ 저장: {fname}")
            saved = True
            break
    if not saved:
        print(f"     ✗ 이미지 없음: {fname}")

print(f"\nPeople + Studio + Contact {total}컷 생성 완료.")
