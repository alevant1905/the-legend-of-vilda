# The Legend of Vilda

A one-level, Zelda-style action adventure starring Vilda — the hero in the mint Muskoka hoodie.
Rendered in a **3D, Breath of the Wild-style perspective**: the camera rides over Vilda's shoulder
so you see her and the world stretching to a foggy horizon.

## Vilda
She is a storybook version of herself: dark wavy hair parted a little to one side and tucked behind one ear, big
dark eyes, rosy cheeks, a happy smile, an aqua hoodie with the hood down, cream sandals and a blue anklet. Her
face is drawn in code on a canvas and laid over a sculpted head, so it needs no photograph. She blinks, beams when
something good happens, turns her head to things she notices, and waves from the dock on the title screen. Her hair
is one combed surface split into locks, and it swings when she runs. A hero's cape is optional in the creator.

Everything (3D art, sound, music) is generated in code with a custom WebGL engine — no external assets, works fully offline.

## How to play
Open `index.html` in any web browser (double-click it).

### Sharing it by link, and playing on an iPhone or iPad
`docs/` holds a copy of the game made for sharing: the same game and the same drawn Vilda, without the photograph the original still offers as a second face.
GitHub Pages can serve it: in this repository open **Settings → Pages**, choose **Deploy from a branch**, then the
branch and the `/docs` folder. The game is then at <https://alevant1905.github.io/the-legend-of-vilda/>.

After changing `index.html`, run `python3 tools/make_shared_page.py` to bring that copy up to date.

iPhones and iPads need a web address like this one, because they do not run a downloaded game file. Open it in
Safari and turn the phone sideways. **Share → Add to Home Screen** gives it an icon and the whole screen.

| Touch | Action |
|---|---|
| Left side of the screen | A stick appears under your thumb. Push it far out to run |
| Drag on the right side | Look around. Pinch with two fingers to zoom |
| Sword | Strike; hold to charge a spin |
| Round arrow / shield | Dodge / hold to block, raise it just in time to parry |
| Bow | Hold to draw, drag to aim, let go to loose |
| Sign at the bottom | Use, gather, talk |
| Small ring / eye / bowl / star / arrows | Lock on / creep / eat / starlight / change weapon |
| Tap the map | Make it large |
| Bag / pause | Inventory and journal / pause, sound, challenge, photo mode |

On-screen controls appear with the first touch and step aside when a keyboard or mouse is used.
A phone can also be played upright: choose **Play upright instead** when it asks to be turned.

## Create your hero
Press **ENTER** on the title screen to open the character creator: a slow 3D orbit around your
hero with live choices for skin, hair colour and style, hoodie, cape and face. The default look is **Vilda**. You can
also **upload a photo** to use as the hero's face; it stays on your device and is not kept. Your look is saved on this
device (localStorage) and re-used next time.

## Controls
| Key | Action |
|---|---|
| WASD / Arrow keys | Walk (camera-relative) |
| Shift | Run (uses stamina) |
| V | Creep: harder to see and hear, and sneak strikes do 2.5× damage |
| Mouse / scroll wheel | Look around / zoom. Click once to capture the mouse, Esc to let go; dragging works too |
| Left click / Z / J / Space | Strike. Three in a row make a combo; **hold** to charge a spin |
| X / L | Dodge. A dodge at the last moment slows time for a flurry |
| Right mouse / K | Raise the shield. Raise it just as a blow lands to **parry** |
| R (hold, release) | Draw and loose the bow, once found |
| F | Lock on to the nearest foe |
| E / Enter | Gather, light, rest, cook, trade |
| G | Eat the most sensible thing in the satchel |
| Q | Starlight, once found |
| 1 – 6 | Change weapon |
| I / Tab | Inventory: weapons, trinkets, magic, **satchel**, **journal**, wardrobe |
| C | First person, *through Vilda's eyes* |
| H / M / P | Photo mode / mute / pause (with all keys, challenge level, and save-and-quit) |

## The quest
1. Follow the **lantern trail** from the spawn glade into the wood.
2. Drive the **moblin camp** from the chest glade in the west; the chest with the **key** will not open
   while they are at your back.
3. Unlock the ancient gate in the north ruins.
4. Face **Balo, Lord of the Dark Woods**. He is close to invulnerable head-on: make him charge a wall and
   strike while he is dazed. Below half health he charges twice and rains embers.
5. Claim the **Triforce of Courage**, then keep wandering if you like.

## Around the main road
- **Day, night and weather.** A day lasts fifteen minutes. Mist lies in the wood at dawn, storms roll through,
  and rain hides your footsteps. After dark, wolves hunt; they will not come near a fire or a lit lantern.
- **Foes with senses.** They see in a cone, hear running feet, call each other, search when they lose you and
  take turns attacking. Every attack has a readable wind-up. A second camp, a sleeping **Stone Sentinel** by
  the watchtower (its back is its weak side) and night wolves join the octoroks, moblins and bats.
- **Campfires.** Rest until a chosen hour, cook, and save. If Vilda falls she wakes at the last fire with a
  fifth of her rupees gone.
- **Foraging and cooking.** Apples, mushrooms, duskberries and night-blooming moonbloom become four dishes
  that heal and lend Might or Swiftness.
- **Tolla the Peddler** sells arrows, tonics, a whetstone, a stamina vessel, a quilted lining and a map.
- **Two friends of the wood.** *Captain Crumb*, a hamster quartermaster in an acorn cap, sniffs out buried things and food,
  gathers in his cheeks and throws acorns in a fight. *Mooli*, a dusk-blue listener with fern-leaf ears, hears foes before
  they come and marks them, lights the way at night with her tail, and hums a heart back when you are badly hurt. Talk to them,
  share what they love, and the friendship grows. Each speaks in a small sung voice made in code, with the words written above.
- **Side quests** in the journal: companions, camps, the Sentinel, riddles, the lamplighter's round, wolves,
  cooking, buried treasure and perfect dodges, each with a lasting reward.
- **Three challenge levels** (Gentle, Hero, Legend), changeable from the pause screen.
- **The game saves itself** to this browser (localStorage) every 45 seconds and at each fire. ENTER on the title continues;
  N begins a new journey.

## Technical notes
- **Phones and tablets**: the same wood is built with fewer blades and leaves, distant land uses a coarser index,
  shadows refresh every other frame, and the 3D resolution follows the measured frame rate. `?lite=1` / `?lite=0` forces either build.
- **Compact world**: land geometry is indexed and packed tile by tile while it is generated. Loading used to hold close to
  3 GB in memory and 462 MB on the graphics card; now it is about 70 MB and 174 MB (72 MB on phones), with the same picture.
- **Time of day and weather** (`ENV`): one solver drives sun and moon direction, key and ambient colour, sky tint,
  fog, wetness and lightning, and every pass reads from it.
- **Real point lights**: the eight most important lamps, fires and glowing things near the hero light the world.
- **GPU-side creatures**: meshes are uploaded once and drawn with a matrix instead of being rebuilt on the CPU
  every frame, so assembling a frame takes about 2 ms instead of 17 and uploads 0.3 MB instead of about 21.
- **Jointed bodies**: moblins, bats, wolves, the Sentinel, Balo and Vilda move their limbs from their own state.
- Single self-contained `index.html` — custom WebGL renderer: rolling-hill terrain, low-poly trees/rocks/ruins,
  animated water shader, directional + hemisphere lighting, distance fog.
- Organic character geometry: smooth ellipsoids, tapered Catmull-Rom tube hair, per-vertex painted face colors.
- Character creator + inventory share one `LOOK` object that drives every vertex colour, hair style
  and the photo-face patch; looks persist via localStorage.
- Custom faces: the creator's "Upload photo…" crops any portrait into the same 420×502 face texture
  the photo-face patch consumes, so a real face can drive the hero.
- Graphics pipeline (the "hyper-realistic" pass):
  - **Sun shadow mapping** — a 1024² ortho light camera follows the player; light-space depth is
    packed into an RGBA8 color texture (WebGL1-safe) and sampled with 3×3 PCF + normal-offset bias,
    so trees, Vilda, monsters and ruins all cast real directional shadows.
  - **Procedural triplanar surface detail** — a seamless value-noise FBM texture is sampled
    triplanarly per material (patchy grass, mottled foliage, striped bark, speckled stone),
    gated by a material code packed in the vertex alpha channel.
  - **ACES filmic tonemapping** with a saturation boost — filmic contrast and highlight rolloff.
  - **Sky FBM clouds** — per-pixel view rays rebuild the camera basis, so the horizon and drifting
    clouds stay anchored to the world as the camera pitches; the sun glow is tied to the true sun
    direction.
  - **Bloom post pipeline** — scene renders to a supersampled FBO (1.5× → restores the AA that MSAA
    used to provide), bright-pass → half-res separable gaussian blur → additive composite; lanterns,
    sun glints and speculars glow.
  - **Organic foliage** — canopy spheres are radially displaced by a position hash (seam-consistent),
    so treetops read as irregular blobs instead of smooth balls; ground tiles bake contact AO around
    trees/rocks/walls so objects sit in the earth.
  - **Bump-mapped micro-normals** — every opaque surface finite-differences a high-frequency height
    field along its tangents, so ground, bark, stone and foliage catch light with real micro-relief
    instead of looking flat/plastic.
  - **Real water** — the pond uses animated ripple normals, a Fresnel sky reflection, sun sparkle and
    swell shading; reeds and cattails line the shoreline.
  - **Living meadow** — sparse grass tufts, wildflowers and a field of ambient drifting pollen/firefly
    motes give the air depth and the ground life.
  - **God rays** — a radial-blur pass toward the sun adds volumetric light shafts through the canopy.
  - **Filmic grade** — the composite applies a cool-shadow / warm-highlight split tone.
  - **Physically-based specular** — every surface uses a Cook-Torrance GGX specular lobe with a
    per-material roughness (matte grass, semi-gloss stone, mirror water) and a Fresnel term, so
    materials respond to light the way real materials do.
  - **Atmospheric sky** — a per-pixel view-ray sky with aerial-perspective horizon haze, an
    ozone-tinted zenith and a Mie forward-scattering halo around the true sun.
  - **Layered vegetation** — ground cover, grass tufts, wildflowers, undergrowth shrubs, reeds and
    cattails build a natural multi-layer woods instead of bare tiles.
  - Device-pixel-resolution buffers (crisp on high-DPI displays), cool/warm rim lighting,
    screen-space vignette, fog and an animated water shader.
- **Photoreal material pass (the "real life" layer)** — the game now carries five scanned, CC0-licensed
  PBR texture sets from Poly Haven (`forest_floor`, `leafy_grass`, `chinese_cedar_bark`,
  `rock_boulder_cracked`, `forest_leaves_02`), each with a photographic albedo map and a tangent-space
  normal map, embedded as base64 JPEGs so the file stays single-and-offline (~2.4 MB total).
  They are sampled **triplanarly** (three blended projections, weights from the surface normal), so
  ground, bark, stone and foliage get real photographic colour *and* real normal-mapped micro-relief;
  ground blends leaf-litter and grass through a macro noise mask. A **real sky** (the HDRI
  `kloofendal_48d_partly_cloudy_puresky`, tone-mapped to equirectangular) replaces the procedural sky:
  clouds, horizon and sun are photographic; the same texture drives **image-based ambient light**
  (sky above, ground bounce below), the **water's reflection**, and the **distance fog colour**, which is
  sampled per-frame from the real horizon at the camera's yaw. The sky photograph turns with the game's sun,
  so cast shadows agree with the bright side of the clouds at every hour. Textures fade in over ~1 s
  (`uPHMix`) so the world transitions stylized → photographic without a pop.
- Honest ceiling: materials, lighting and sky are photographic now; tree *silhouettes* are still stylized
  low-poly blobs/cones. Replacing them with alpha-tested leaf-card geometry is the next realism step.
- The lantern trail is carved into the map grid, so terrain, minimap and pathing all know about it.
- Debug URL params for testing: `?autostart=1&x=<tile>&y=<tile>&front=1&camdist=<n>&yaw=<rad>&god=1&dbg=1&look=painted&style=short&skin=r,g,b&hair=r,g,b&hood=r,g,b&creator=1&inv=1`.
- Camera-relative movement and a smooth over-the-shoulder follow camera; press **C** for first-person.
- Original WebAudio soundtrack (D dorian loop) + synthesized sound effects.
- Value-noise-generated forest, hand-placed paths, clearings, pond and boss arena.