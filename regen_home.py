from google import genai
from google.genai import types

client = genai.Client(api_key='AIzaSyCP_wD7ORGxXzgNRXogP_ZoCC_nt7UiBdc')

projects_base = '/Users/miaro/claude/job/portfolio/brand_sites/obscura/images/projects'
home_base = '/Users/miaro/claude/job/portfolio/brand_sites/obscura/images/home'

PALETTE_RULES = (
    "Strict architectural palette: pure white plaster, exposed concrete in cool gray (NOT yellow-tinted), "
    "natural stone (basalt or granite), pale oak and Nordic birch timber, dark steel mullions, glass, "
    "warm stone beige, traditional Korean clay tile (when applicable). Absolutely NO bright colors, "
    "NO saturated red, NO saturated blue, NO yellow, NO golden tones, NO marble, NO glossy polished "
    "surfaces, NO neon. Strictly muted natural materials only. "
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
        "path": f"{projects_base}/project_02_seongsu.jpg",
        "prompt": (
            "OBSCURA Architects — Seongsu Atelier Tower (project 02, completed 2023). "
            "Hero exterior shot — mid-rise commercial atelier tower in Seongsu-dong, Seoul, the city's "
            "repurposed industrial district. "
            "An 8-story contemporary office building. Architecture: the facade is a rhythm of EXPOSED "
            "BOARD-FORMED CONCRETE (cool gray, with horizontal timber formwork lines visible) alternating "
            "with TALL FLOOR-TO-CEILING GLASS PANELS framed in slim DARK HOT-ROLLED STEEL MULLIONS. "
            "Vertical articulation: the facade reads as a series of tall narrow concrete fins (about 60cm "
            "deep) running floor-to-ceiling at regular intervals, casting strong vertical shadows across "
            "the glass behind. "
            "The base of the building is a DOUBLE-HEIGHT GLASS LOBBY recessed slightly inward, supported "
            "by exposed concrete columns. "
            "The roof line is a deep cantilevered horizontal slab. "
            "Surroundings: Seongsu-dong's gritty urban context — adjacent renovated red brick warehouses "
            "(low-rise, slightly out of focus in background), narrow tree-lined street with a few mature "
            "ginkgo trees, polished concrete sidewalk. "
            "Time of day: late afternoon, overcast Seoul light (cool diffused, slightly silvery — NOT "
            "harsh sun, NOT golden). "
            "Composition: corner three-quarter view from across the street, low angle to emphasize the "
            "vertical concrete fins and the rhythm of the facade. "
            "The mood is industrial, refined, urbane — Seongsu vernacular elevated through OBSCURA "
            "minimalism. " + PALETTE_RULES + ARCH_TECH
        ),
    },
    {
        "path": f"{projects_base}/project_03_bukchon.jpg",
        "prompt": (
            "OBSCURA Architects — Hanok Renovation, Bukchon (project 03, completed 2022). "
            "Hero shot — traditional Korean hanok house in Seoul's Bukchon historic district, "
            "renovated by OBSCURA into a contemporary residence while preserving the original "
            "traditional structure. "
            "View: the inner madang (courtyard) of the hanok, looking from one wing across to the "
            "opposite wing. The traditional Korean wooden post-and-beam structure is intact — dark "
            "stained wooden columns, horizontal beams, and the iconic CURVED CLAY TILE ROOF "
            "(traditional Korean dark gray giwa tiles, slightly weathered). "
            "OBSCURA's intervention: the wall infills between the wooden posts are now FULL-HEIGHT "
            "GLASS PANELS (slim dark steel mullions, replacing the original hanji-paper sliding "
            "doors on the courtyard-facing side), revealing minimal contemporary interiors with "
            "WHITE PLASTER WALLS, PALE OAK FLOORS, and a clean modernist sensibility. "
            "Foreground: the courtyard (madang) is paved in TRADITIONAL DARK GRANITE STONE PAVERS "
            "(irregular flagstones in a quiet pattern), with a single mature small Japanese maple "
            "tree (no leaves yet, just bare graphic branches — early spring), and a stone water "
            "basin (suiseki-like) at the corner. "
            "Background through the opposite wing's glass: a glimpse of a minimalist living space. "
            "Time of day: late morning soft Seoul daylight, slightly cool, gentle shadow from the "
            "deep eaves of the tile roof. "
            "Composition: square-on view of the opposite wing across the courtyard, slightly low "
            "angle to read the roof curvature and the eave depth. "
            "The mood is contemplative, layered, where heritage meets contemporary — Tadao Ando's "
            "respect for traditional materials, restored with OBSCURA's restraint. "
            + PALETTE_RULES + ARCH_TECH
        ),
    },
    {
        "path": f"{projects_base}/project_04_tasmania.jpg",
        "prompt": (
            "OBSCURA Architects — Coastal House (project 04, completed 2021). "
            "Hero exterior shot — single-family residential house sited on the rugged southern "
            "coastline of Tasmania, Australia. "
            "Architecture: a long, low single-story horizontal house (one volume, approximately 30m "
            "long and 4m tall), perched on a rocky granite outcrop with the sea visible in the "
            "background. The walls are clad in LOCAL TASMANIAN GRANITE STONE (cool gray, slightly "
            "rough, hand-laid coursing). The roof is a deep cantilevered slab in EXPOSED PALE "
            "CONCRETE that extends 2-3m beyond the wall plane, casting a strong horizontal shadow. "
            "The seaward elevation (facing the camera) is fully glazed — a continuous floor-to-ceiling "
            "GLASS WALL with slim DARK STEEL MULLIONS, sliding panels suggested by subtle reveals. "
            "The interior is just barely visible through the glass: PALE OAK FLOORS, a single dark "
            "leather lounge chair, minimal. "
            "Foreground: rugged Tasmanian terrain — large weathered granite boulders, low silver-green "
            "coastal heath grasses (bent slightly from wind), tussock grass, a few stunted gnarled "
            "eucalyptus trees at the edges. "
            "Background: the Southern Ocean, cool deep gray-blue, with a low horizon and dramatic "
            "Tasmanian cloud cover (layered cool gray clouds with breaks of soft cool light filtering "
            "through). "
            "Time of day: late afternoon, cool overcast coastal light (NOT sunny, NOT golden — gentle "
            "Tasmanian gray-silver tonality, slightly bluish). "
            "Composition: three-quarter view from below the rocky outcrop, low angle, the house silhouetted "
            "against the sea and sky. "
            "The mood is rugged, elemental, monumental — the house as a quiet stone instrument tuned "
            "to weather and sea, in the lineage of Glenn Murcutt and Snohetta's coastal work. "
            + PALETTE_RULES + ARCH_TECH
        ),
    },
    {
        "path": f"{home_base}/home_studio_teaser.jpg",
        "prompt": (
            "OBSCURA Architects — studio interior detail. "
            "An intimate detail shot of the maison's working studio in Seongsu-dong, Seoul. "
            "View: a corner of the studio's MATERIAL LIBRARY — a long PALE OAK shelving wall, "
            "open and unframed, holding a curated collection of architectural material samples "
            "displayed at eye level: a series of stacked CONCRETE TEST CYLINDERS (pale cool-gray "
            "samples showing different aggregate finishes, grouped together), small framed slabs "
            "of NATURAL JEJU BASALT STONE, sample blocks of PALE OAK and DARK SMOKED OAK, a few "
            "GLASS SAMPLE TILES held in dark steel frames, a stack of folded RAW LINEN textile "
            "swatches in undyed beige. "
            "On a small PALE OAK STUDY TABLE in the foreground: a HALF-OPENED HARDCOVER ARCHITECTURE "
            "MONOGRAPH (no readable text, simply showing a black-and-white photograph of an unbuilt "
            "modernist building on its open page), a SCALE PHYSICAL MODEL (small 1:200 chipboard and "
            "balsa wood study model of a low horizontal pavilion, very simple — just volumes, no "
            "people figures), and a single sharpened PENCIL resting beside a folded TRACE PAPER. "
            "Wall behind: WHITE PAINTED PLASTER, with a single pinned detail drawing visible (a "
            "small architectural section drawing in fine black line — abstract, NO readable text). "
            "Light: soft cool Seoul afternoon daylight from a window at the far left (out of frame), "
            "raking gently across the materials and casting subtle directional shadows. "
            "Composition: HORIZONTAL 16:9, eye-level, ~50mm framing, slight three-quarter angle on "
            "the table to read both the table contents and the shelving wall behind. "
            "The mood is quiet, methodical, scholarly — a working architect's room of references. "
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

print(f"\nHOME 그리드 {total}컷 생성 완료.")
