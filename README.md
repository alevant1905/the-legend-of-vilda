# The Legend of Vilda

A one-level, Zelda-style action adventure starring Vilda — the hero in the mint Muskoka hoodie.
Rendered in a **3D, Breath of the Wild-style perspective**: the camera rides over Vilda's shoulder
so you see her and the world stretching to a foggy horizon.

## Vilda's likeness
Her **actual face from the photograph** is the character's face: the photo crop is embedded in the
game and mapped onto the 3D head as a spherical-cap patch of 24k vertex-colored triangles, with
feathered edges that melt into the skin shell so the boundary is invisible. The patch is color-
graded at bake time (gamma lift + re-saturation) to compensate for the engine's half-Lambert
lighting, so her real skin tone, dark brown eyes, straight brows and big open smile survive the
trip into 3D. Around the photo face: smooth-shaded ellipsoid body in her hoodie's real mint
color, long wavy dark-chocolate hair built from tapered Catmull-Rom tubes — center-parted scalp
cap, parted crown sweeps, face-framing falls and S-waved locks down her back — and her white
sandals. All geometry is smooth-shaded ellipsoids and tubes; no blocky boxes on her.

Everything (3D art, sound, music) is generated in code with a custom WebGL engine — no external assets, works fully offline.

## How to play
Open `index.html` in any web browser (double-click it).

## Create your hero
Press **ENTER** on the title screen to open the character creator: a slow 3D orbit around your
hero with live wardrobe controls — skin tone, hair colour, hair style (long wavy / straight /
short), hoodie colour and face source. The default look is **Vilda**: her real photo face, her
dark-chocolate wavy hair and her mint hoodie. You can also **upload a photo** to use a real face
as the hero's face patch, or switch to the painted face. Your look is saved on this device
(localStorage) and re-used next time.

## Inventory
Press **I** (or **Tab**) in game to open the inventory: quest progress (rupees, hearts, key,
Balo) plus the same wardrobe controls as the creator — changing a swatch rebuilds the hero's
mesh instantly, live behind the panel.

## Controls
| Key | Action |
|---|---|
| WASD / Arrow keys | Move (camera-relative, like BOTW) |
| Z / J / Space | Sword attack |
| **C** | Toggle first-person — see the world *through Vilda's eyes* |
| **I / Tab** | Open inventory (change wardrobe live) |
| Mouse drag / scroll wheel | Orbit / zoom the camera |
| P / Esc | Pause |
| M | Mute sound |
| Enter | Start / retry |

## The quest
1. Follow the **lantern trail** — a winding dirt path from the spawn glade to the north, lined with
   glowing lantern posts, a stone arch, a standing-stone circle and a **fairy ring** that mends a heart
   when you step into it.
2. **Find and collect weapons** hidden along the way: the Hunter's Spear (long reach), the Boulder
   Smasher (double damage) and the Sea-Breeze Sabre (fast). Equip them from the inventory (**I / Tab**).
3. Find the **Key** hidden in the chest glade in the western woods.
4. Unlock the ancient gate in the north ruins.
5. Face **Balo, Lord of the Dark Woods** — a giant monster (charges, ground-stomps, summoned
   octoroks, enrage phase).
6. Claim the **Triforce of Courage**!

Foes drop rupees and hearts; two heart containers are hidden in the world to boost your maximum health.
The woods keep a light touch on monsters — the adventure is the trail, the landmarks and the weapons hunt.

## Technical notes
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
  sampled per-frame from the real horizon at the camera's yaw. The game's sun vector is derived from the
  HDRI's own brightest pixel, so cast shadows agree with the visible sun. Textures fade in over ~1 s
  (`uPHMix`) so the world transitions stylized → photographic without a pop.
- Honest ceiling: materials, lighting and sky are photographic now; tree *silhouettes* are still stylized
  low-poly blobs/cones. Replacing them with alpha-tested leaf-card geometry is the next realism step.
- The lantern trail is carved into the map grid, so terrain, minimap and pathing all know about it.
- Debug URL params for testing: `?autostart=1&x=<tile>&y=<tile>&front=1&camdist=<n>&yaw=<rad>&god=1&dbg=1&look=painted&style=short&skin=r,g,b&hair=r,g,b&hood=r,g,b&creator=1&inv=1`.
- Camera-relative movement and a smooth over-the-shoulder follow camera; press **C** for first-person.
- Original WebAudio soundtrack (D dorian loop) + synthesized sound effects.
- Value-noise-generated forest, hand-placed paths, clearings, pond and boss arena.