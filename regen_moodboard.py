from google import genai
from google.genai import types

client = genai.Client(api_key='AIzaSyCP_wD7ORGxXzgNRXogP_ZoCC_nt7UiBdc')

base = '/Users/miaro/claude/job/portfolio/brand_sites/obscura/images/moodboard'

PALETTE_RULES = (
    "Strict architectural palette: pure white plaster, exposed concrete in cool gray (NOT yellow-tinted), "
    "natural Jeju basalt stone (dark volcanic gray-black), pale oak and Nordic birch timber, warm stone "
    "beige, polished concrete floor, dark steel mullions, glass. Absolutely NO bright colors, NO saturated "
    "red, NO saturated blue, NO yellow, NO golden tones, NO marble, NO glossy polished surfaces, NO neon. "
    "Strictly muted natural materials only. "
)

ARCH_TECH = (
    "Camera: HORIZONTAL 16:9 cinematic landscape composition, ~24-35mm architectural framing, "
    "eye-level or slightly low angle, deep depth of field with the entire scene tack-sharp, "
    "shot in the style of high-end architectural photography (Iwan Baan, Helene Binet, Rasmus Hjortshoj "
    "coded — natural materials, decisive light, restrained composition). Natural light only, no "
    "artificial fill. Subtle film grain, magazine-grade architectural editorial — like a feature in "
    "Domus, El Croquis, or Wallpaper*. "
    "STRICTLY: NO PEOPLE, NO HUMAN FIGURES, NO HANDS, NO text, NO logos, NO signage, NO watermark, "
    "NO Pinterest UI icons, NO furniture clutter, NO renders (must look like real photography), NO HDR. "
    "Pure architecture-first composition. "
)

images = [
    {
        "path": f"{base}/mood_01_jeju_pavilion.jpg",
        "prompt": (
            "OBSCURA Architects — Jeju Stone Pavilion (project 01, completed 2024). "
            "Hero exterior shot in late afternoon golden hour. "
            "A contemporary minimalist pavilion sited on the volcanic basalt landscape of Jeju island, "
            "South Korea. The building is a single low-slung horizontal volume — a long rectangular bar "
            "approximately 3-4m tall, with walls clad in STACKED NATURAL JEJU BASALT STONE (dark volcanic "
            "gray-black color, rough textural surface, visible coursing of hand-stacked volcanic rock — "
            "the signature material of Jeju vernacular architecture). "
            "The roof is a deep cantilevered slab in EXPOSED PALE CONCRETE extending 2-3m beyond the wall "
            "line, casting a strong horizontal shadow across the facade. "
            "A long horizontal slit window runs along the upper portion of the basalt wall (approximately "
            "60cm tall, spanning most of the elevation), revealing a faint sliver of warm interior glow. "
            "Centered in the facade: a tall vertical opening (about 3m tall, 1.5m wide) reveals a glimpse "
            "of a sunken interior courtyard with a single mature pine tree silhouetted against the back "
            "wall. "
            "Foreground: low Jeju grasses (pampas-grass-like silvery beige, subtle), small volcanic rock "
            "outcroppings naturally placed across rough volcanic ground. "
            "Background: low rolling volcanic terrain, Mt. Hallasan a distant faint silhouette on horizon, "
            "late afternoon sky in soft muted peach with high cloud wisps (NOT saturated, very gentle). "
            "Long raking shadows from the late afternoon sun cross the basalt facade diagonally. "
            "The mood is quiet, monumental, slow — Snohetta meets Tadao Ando in a Jeju vernacular setting. "
            + PALETTE_RULES + ARCH_TECH
        ),
    },
    {
        "path": f"{base}/mood_02_copenhagen_library.jpg",
        "prompt": (
            "OBSCURA Architects — Public Library, Copenhagen (project 05, completed 2020). "
            "Hero interior shot — main reading hall during a soft cool Nordic afternoon. "
            "A generous double-height reading hall in a contemporary public library. "
            "Architecture: walls are EXPOSED BOARD-FORMED CONCRETE (cool gray, with the subtle horizontal "
            "lines of timber formwork visible — board marks giving it warmth and texture). "
            "The ceiling is a high coffered timber structure in PALE OAK with deep beams (approximately "
            "40cm deep) running across the room in parallel rhythm, casting subtle shadow lines. "
            "The far wall is fully glazed — TALL FLOOR-TO-CEILING VERTICAL WINDOWS (slim dark steel "
            "mullions, approximately 5m tall) revealing a grove of bare birch trees outside, with soft "
            "cool overcast Nordic daylight filtering in (gentle even illumination, no harsh shadows). "
            "On the left wall: floor-to-ceiling integrated bookshelves in PALE OAK, fully filled with "
            "hardcover books (spines facing out, mostly muted earth-tone bindings — sage, ivory, ochre, "
            "slate, NO bright primary colors). "
            "Across the polished concrete floor: long communal reading tables in PALE OAK with simple "
            "linear LED pendant downlights hanging at regular intervals (currently dim, secondary to the "
            "daylight). "
            "Foreground center: a single empty wooden Wegner-style chair pulled slightly out from the "
            "table at an angle, suggesting recent presence. "
            "The floor is POLISHED CONCRETE in cool light gray, with subtle reflections of the windows. "
            "The mood is hushed, civic, generous — Nordic public architecture by Snohetta and Schmidt "
            "Hammer Lassen. " + PALETTE_RULES + ARCH_TECH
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

print(f"\n무드보드 {total}컷 생성 완료.")
