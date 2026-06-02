from google import genai
from google.genai import types

client = genai.Client(api_key='AIzaSyCP_wD7ORGxXzgNRXogP_ZoCC_nt7UiBdc')

base = '/Users/miaro/claude/job/portfolio/brand_sites/obscura/images/jeju'

PALETTE_RULES = (
    "Strict architectural palette: pure white plaster, exposed pale concrete (cool gray, NOT yellow), "
    "natural Jeju basalt stone (dark volcanic gray-black, hand-stacked, rough texture), pale oak timber, "
    "dark steel mullions, glass. Absolutely NO bright colors, NO saturated red or blue, NO yellow, NO "
    "golden tones, NO marble, NO glossy polished surfaces. Strictly muted natural materials only. "
)

ARCH_TECH = (
    "Camera: HORIZONTAL 16:9 cinematic landscape composition, ~24-35mm architectural framing, "
    "eye-level or slightly low angle, deep depth of field, shot in the style of high-end architectural "
    "photography (Iwan Baan, Helene Binet, Rasmus Hjortshoj coded). Natural light only, no artificial "
    "fill. Subtle film grain, magazine-grade architectural editorial. "
    "STRICTLY: NO PEOPLE, NO HUMAN FIGURES, NO HANDS, NO text, NO logos, NO signage, NO watermark, "
    "NO Pinterest UI icons, NO renders (must look like real photography), NO HDR. "
)

CONTEXT = (
    "Project: OBSCURA Architects — Jeju Stone Pavilion (completed 2024). A contemporary minimalist "
    "pavilion sited on the volcanic basalt landscape of Jeju island, South Korea. Walls of stacked "
    "natural Jeju basalt stone (dark volcanic gray-black, rough textural surface, visible coursing of "
    "hand-stacked volcanic rock — the signature material of Jeju vernacular). The roof is a deep "
    "cantilevered slab in EXPOSED PALE CONCRETE. Interiors finished in white plaster, pale oak floors, "
    "and dark-stained timber details. "
)

images = [
    {
        "path": f"{base}/jeju_02_approach.jpg",
        "prompt": (
            CONTEXT +
            "View: a long ground-level approach toward the pavilion from the southwest, late "
            "afternoon. The path is paved in irregular rough JEJU BASALT FLAGSTONES laid loosely on "
            "the volcanic ground, leading directly toward the dark stacked-stone facade in the "
            "middle distance (about 30m away). The cantilevered concrete roof is visible above the "
            "stone wall. To either side of the path: low silvery-beige pampas grasses and small "
            "volcanic boulders scattered naturally. Background: low rolling volcanic terrain, soft "
            "diffuse late afternoon sky (gentle muted gray-peach, NOT saturated). The mood is "
            "ceremonial, slow, monumental — a long approach that prepares the visitor. "
            + PALETTE_RULES + ARCH_TECH
        ),
    },
    {
        "path": f"{base}/jeju_03_courtyard.jpg",
        "prompt": (
            CONTEXT +
            "View: looking down into the SUNKEN INTERIOR COURTYARD from above, slightly elevated "
            "vantage. The courtyard is a sunken square (about 8x8m, recessed 1.5m below grade), "
            "with floor of POLISHED CONCRETE in cool light gray. At the center stands a single "
            "MATURE JAPANESE BLACK PINE TREE (gnarled trunk, asymmetric crown, planted in a recessed "
            "square pit of dark volcanic gravel). The four surrounding walls of the courtyard are "
            "STACKED NATURAL JEJU BASALT STONE (rough dark gray-black). One wall (the north wall, on "
            "the right side of the frame) has a TALL VERTICAL FLOOR-TO-CEILING GLASS PANEL revealing "
            "the dim white-plaster interior of the main hall beyond. The deep CONCRETE CANTILEVERED "
            "ROOF SLAB frames the upper portion of the view, casting deep shadow over half of the "
            "courtyard while the other half is in soft diffused daylight. Light raking diagonally "
            "across the basalt walls. Mood: contemplative, monastic, sheltered. "
            + PALETTE_RULES + ARCH_TECH
        ),
    },
    {
        "path": f"{base}/jeju_04_hall_light.jpg",
        "prompt": (
            CONTEXT +
            "View: the interior of the PAVILION'S MAIN HALL, looking down the length of a long "
            "double-height interior space (about 20m long, 4m tall, 6m wide). Walls are WHITE "
            "PLASTER (smoothly troweled, pure matte finish). The floor is wide PALE OAK PLANK "
            "FLOORING (light, clean, slightly warm). The ceiling is EXPOSED PALE CONCRETE (cool "
            "gray, with subtle horizontal formwork lines). "
            "On the long left wall, running near the top: a HORIZONTAL SLIT WINDOW (about 60cm tall, "
            "spanning the full length of the wall, set high up near the ceiling) through which "
            "low-angle late afternoon SUNLIGHT enters as long bright golden bars striking the white "
            "plaster of the opposite wall, casting an extraordinary luminous geometric pattern of "
            "light across the wall and floor. "
            "On the right wall: nothing — pure white plaster expanse. "
            "At the far end of the hall: a single dark steel-framed glass door (closed) leading to "
            "the basalt-walled exterior, glimpsed through the glass. "
            "Furniture: nothing. The hall is empty, processional. "
            "Mood: silent, luminous, ceremonial — light is the only material in the room. "
            + PALETTE_RULES + ARCH_TECH
        ),
    },
    {
        "path": f"{base}/jeju_05_material_detail.jpg",
        "prompt": (
            CONTEXT +
            "View: an architectural close-up detail study, showing the JUNCTION between three "
            "materials at a corner of the building. Composition: tightly cropped corner detail, "
            "showing a vertical stack of materials. "
            "Bottom 60% of frame: STACKED NATURAL JEJU BASALT STONE wall — visible irregular dark "
            "volcanic stones, hand-coursed with subtle dry-stack technique, deep texture, varying "
            "from charcoal black to dark gray, occasional vesicular pock-marks of volcanic origin. "
            "Top 30% of frame: the underside of a CANTILEVERED PALE CONCRETE ROOF SLAB (cool gray, "
            "smoothly board-formed with horizontal timber formwork lines barely visible). Between "
            "the basalt wall and the concrete soffit: a NEGATIVE REVEAL (a dark slim shadow gap of "
            "about 3cm, no glass — just an open shadow line — showing the precision of the detail). "
            "Background visible through the corner of the frame on the right: a sliver of dark "
            "steel-framed glazing (about 10cm wide visible) and a glimpse of pale oak interior. "
            "Light: soft directional late afternoon raking light from the upper left, casting deep "
            "shadow into the reveal gap and emphasizing the stone texture. "
            "Composition: tight 16:9 architectural detail framing, ~90mm look, shallow depth of field "
            "with the basalt stone tack-sharp and the background slightly defocused. "
            "Mood: tectonic, precise, material-first — the language of detail. "
            + PALETTE_RULES + ARCH_TECH
        ),
    },
    {
        "path": f"{base}/jeju_06_oculus.jpg",
        "prompt": (
            CONTEXT +
            "View: a small intimate inner room within the pavilion — a CONTEMPLATION ROOM (about "
            "4x4m, 4m tall). Walls and ceiling are continuous EXPOSED PALE CONCRETE (cool gray, "
            "smoothly board-formed). Floor: large square slabs of POLISHED CONCRETE in cool light "
            "gray. "
            "The room's defining feature: in the center of the ceiling, a SINGLE PERFECT CIRCULAR "
            "SKYLIGHT (oculus) about 1.5m in diameter, glazed flush, through which late afternoon "
            "SUNLIGHT streams down as a powerful circular column of golden light striking the floor "
            "in a perfect bright ellipse. The geometry of the light beam is visible (dust motes "
            "suspended in the shaft of light). Around the bright pool of light, the rest of the "
            "room is in deep cool shadow with subtle ambient bounce. "
            "On one wall: a single dark steel-framed door (closed). "
            "Furniture: nothing. "
            "Mood: sacred, hushed, reverent — Pantheon-coded but stripped to its barest essence. "
            "Composition: HORIZONTAL 16:9, slightly low angle, looking up from the corner so both "
            "the oculus and the lit floor are visible. "
            + PALETTE_RULES + ARCH_TECH
        ),
    },
    {
        "path": f"{base}/jeju_07_twilight.jpg",
        "prompt": (
            CONTEXT +
            "View: exterior view of the pavilion at BLUE HOUR (just after sunset), from a low "
            "three-quarter vantage about 25m away. The dark stacked basalt walls are barely "
            "discernible against the deepening volcanic landscape — recessive, almost dissolved into "
            "shadow. "
            "Through the central tall vertical opening AND the long horizontal slit window, the "
            "interior is revealed as warm glowing rectangles of light (soft warm 2700K incandescent "
            "ambient interior light) — the pavilion reads as a stone vessel containing light. The "
            "cantilevered concrete roof slab is silhouetted as a sharp horizontal line against the "
            "deep cool gradient sky. "
            "Sky: deep blue hour gradient — dusty rose at the horizon transitioning upward to deep "
            "navy-blue, with the first few stars faintly visible at the top of the frame. "
            "Foreground: rough volcanic ground with dark scattered boulders, a few faint clusters "
            "of pampas grass catching the last rim of warm horizon light. "
            "Mood: contemplative, monumental, evening — architecture as a quiet lantern in the "
            "Jeju landscape. "
            + PALETTE_RULES + ARCH_TECH
        ),
    },
    {
        "path": f"{base}/jeju_08_aerial.jpg",
        "prompt": (
            CONTEXT +
            "View: a high CONTEXTUAL AERIAL VIEW of the pavilion within its volcanic Jeju site, taken "
            "from approximately 60m elevation looking down at a 45-degree angle. "
            "The pavilion is read clearly as a long horizontal rectangular volume (roof shown as a "
            "PALE CONCRETE flat slab, 25m long x 15m wide) sitting on the rugged dark volcanic "
            "landscape. Within the pavilion's footprint, a SMALL SQUARE SUNKEN COURTYARD (about 8x8m) "
            "is visible in the upper third of the building — clearly read as a darker void within the "
            "building, with the dark crown of the central pine tree visible at its center. "
            "Surroundings: the volcanic terrain stretches all directions — irregular dark gray-black "
            "basalt outcroppings, low silvery beige pampas grasses sweeping in soft drifts (the wind "
            "patterns visible in the grass), occasional small stunted pines, and a few dry-stone "
            "traditional Jeju 'batdam' walls (low rough basalt boundary walls, about 1m tall) "
            "demarcating the older agricultural plots in the distance. "
            "In the upper background: the gentle silhouette of Mt. Hallasan emerging from soft "
            "atmospheric haze. "
            "Light: late morning soft Jeju daylight, slightly cool (NOT golden), gentle long shadow "
            "from the building cast across the volcanic ground to the southeast. "
            "Mood: contextual, quiet, monumental in scale — the architecture as a calm gesture in the "
            "Jeju landscape. "
            + PALETTE_RULES + ARCH_TECH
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

print(f"\nJeju Stone Pavilion {total}컷 생성 완료.")
