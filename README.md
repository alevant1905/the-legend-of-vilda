# The Legend of E.V.A.

A one-level, Zelda-style action adventure starring three sisters, **E**my, **V**ilda and **A**thena. Play as whichever
one you like. Rendered in a **3D, Breath of the Wild-style perspective**: the camera rides over her shoulder so you
see her and the world stretching to a foggy horizon.

## The heroes
| | Hair | Eyes | Wears |
|---|---|---|---|
| **Emy** | Nearly black, long, loose strands at the front | Brown | Sage hoodie, pleated skirt, hoop earrings, slides |
| **Vilda** | Dark, wavy, shoulder length | Dark brown | Aqua hoodie, cream sandals, blue anklet |
| **Athena** | Golden brown, long and wavy | Grey-green | Lavender hoodie, shorts, bright socks, clogs |

Each hoodie carries the first letter of her name. Their heads are modelled in code the way one works in clay: skull, jaw,
cheeks, a nose with bridge and wings, lids over real eyeballs, lips, teeth of their own, ears. Skin, freckles and brows are
painted hair by hair, and every lock is a ribbon of strands. There are no photographs in the game. They blink, laugh when
something good happens, look at whoever is near, and wave together from the dock on the title screen, each in her own way. All three play the same way; the story uses the name of
the one you chose. The builder is `buildHero` (with `sculptHead` and `paintFace`), and everything that sets a girl apart is in `HEROES`.

The shapes are made in code with a custom WebGL 2 engine, and most of the music is composed while it plays; the surfaces of the woods are photo scans, the voices and the instruments are recordings, all kept inside the same file. Nothing is loaded from elsewhere, so it works fully offline.

## The story: the light with three hearts
Balo, the keeper of the woods, was too proud to be helped. He carried its light alone until it broke into three: the
**Ember**, the **Vine** and the **Aurora**. Each piece asks for something nobody can do alone.

| Step | What it takes |
|---|---|
| **The Ember**, in the great meadow | Three fires burning at the same moment, and kept alight while the dark tries to put them out |
| **The Vine**, in a ring of thorns | Whoever stands on a round stone holds the thorns apart for the others |
| **The old key**, in the western glade | The moblins guard the chest |
| **The Aurora**, by the grotto | One girl at the listening stone sees a song; the others ring it on the crystals. She can tell them, or send sparks |
| **The gate** | Three letters, E, V and A. Each girl stands on her own |
| **Balo** | No blow lands until all three letters in his court are lit. The dark closes over him once more at half strength |
| **The mending** | Three stand around him, and the light is whole. Then somebody may pat him |

When a sister is not playing, **E** (or the sign on a touch screen) leaves her light where she is needed: it looks like
her and does her part. So one or two girls can finish the story too, but never by standing in only one place. The story
is told on storybook pages that are read aloud. Older saved journeys keep working. The code is in the section
`THE LIGHT WITH THREE HEARTS`.

## Level 2: The Night Train

When the light of the woods is whole again, a whistle blows in the far meadow. **Odile**, the conductor of train number 27, needs
help: all along her railway the lights have gone out. Only small, dark footprints were left behind.

| Where | What it takes |
|---|---|
| **Pelican Bay** | The lens of the lighthouse is broken, and its glass lies in six pieces. Two lie on the beach. One is at home with Grandma Rosa: one of her five cats is asleep on it, somewhere in a cupboard or a basket. One is under an old boat that only two can lift, one at the bottom by the pier (one winds the crane, one holds the rope), and one has Gustav the gull, who always flies to a post where nobody is. Then Lino needs three helpers at the furnace in his workshop, and the new lens has to go up the lighthouse: one winds, two hold it steady |
| **Starlight City** | The great star has gone out. Four people have its fuses, and each of them is waiting for a parcel: one girl drives the little red car, another throws the parcels from the back seat. Whoever prefers to walk, walks. The order of the fuses is written very big over the station. And then the tower needs power: three bicycles, and floor by floor the light climbs up to the star |
| **Snowbell** | Three children sit on a sledge with three bells, and the Snoffs throw snowballs from all sides. One girl pulls and looks after the front, two walk beside it with their giant shields, and a snowball back makes a Snoff giggle. At the lantern there are three ropes, and the three bells have to ring at the same moment |
| **The station on no map** | Somebody very small is hiding here, with a very big shadow. Three lamps have to burn at the same time, and a lamp burns only while somebody stands beside it. Then the little one wants to go home with them, but walks only where there is light: one goes ahead with a light, the next overtakes her, all the way to the train |

### Only together, and never stuck

As in the woods, **every place needs a girl.** With three sisters there are three pairs of hands, with two there is one more pair, and a girl who plays alone
has the **lights of her sisters**: they take the places that are free, and hold still until she has done her part. They ride along in the car, pedal,
pull at the ropes, and carry a shield. Every task shows who is where, and how each of them is doing.

What has to be done is easy to learn: **tap in time**, **hold and let go**, or **keep it in the middle**, until the marker is in the green. Nobody can lose. In the longer
tasks everybody changes places twice, so that each of them has done everything once.

Whenever a light goes on again, the whole town watches: the beam of the lighthouse wanders over the sea, the star lights up the towers, and northern lights
dance over the mountains. And who has finished can ask Odile to **play level 2 once more** from the beginning.

What one sister has done, all of them have done. The tales in between are read aloud, and have pictures of their own. At the end there is a new
friend, a golden ticket for free journeys, two heart containers and 50 rupees.

### Always clear what comes next

- **One card at the top** says in a few words what to do now: where, which step it is (*Snowbell, step 2 of 3*), and how far it is. Its arrow turns towards the goal.
- **Golden paws** on the ground lead there, and a pin with a star floats above the goal. On the small map there is a star in the same place.
- **Whoever asks for help says it aloud,** in one short sentence. The same sentence can be heard again at any time by talking to them once more.
- **The lens goes ahead:** when something new begins, the picture flies there for a moment and comes back.
- Where three pairs of hands are needed, a golden ring shows each place that is still free, and the card counts them.
- Things to collect are collected by simply walking up to them, and when something is done, the card says *Well done!*
- In the ticket hall the city where she is needed has a star and stands first.

Older girls who would rather search for themselves can switch this off in the pause menu: **Show the way: no.**

## When it gets tricky: hints

Press **H**, or tap the **?**, at any time. Poochkin has an idea for whatever is going on right now: the story, a puzzle, a fight,
a side quest, the boat, the bells. The first hint is only a nudge, the second says how, the third says exactly what to do.

* **He shows the way.** Golden paw prints appear on the ground, and Poochkin runs ahead, waits, and barks when somebody dawdles.
* **Help comes by itself** when a puzzle has not moved for a while, when a new kind of foe turns up, and when the hearts run low.
* **A ring with an exclamation mark** fills up over a foe that is about to strike: that is the moment to dodge. On a phone and on
  the phone controller the dodge button lights up as well.
* **After a fall** there is a tip about whoever did it, and after two falls the offer to make it gentler (foes hit half as hard).
* **Riddles** have a Hint button: first the keeper helps, then one wrong answer after another goes away.
* **Every quest in the journal** has a button *Give me a hint*, which leads to that quest.
* **Playing together**, every girl gets hints for her own task: one fire each, one holds the thorns, the crystals take turns.

How much of this comes unasked is chosen in the pause menu (**L**): *lots*, *some*, or *only when asked*.

## Playing together
Up to three sisters can walk in the same woods at the same time, each on her own computer, iPad or phone, as long as
each has the game open and is online.

1. One of them chooses **Play together** on the title screen, says who she is and starts a journey. She gets a
   six-letter code, and a link that carries it.
2. The others open the link, or choose **Play together → Join a sister** and type the code. They can join at any time.
3. A journey that is already under way can be opened from the pause menu: **Invite your sisters**.

- They fight the same creatures. Keys, weapons, magic, charms, heart containers, lit fires and lanterns count for all
  of them. Rupees, food and arrows are each girl's own.
- Names float over their heads, arrows at the edge of the screen point to whoever is out of sight, and **B** (the bell
  on a touch screen) calls the others over.
- A girl who falls can be helped up by a sister who comes to her side.
- Once the Ember is awake, sisters who stay close hit harder: look for the golden thread between them.
- Balo is tougher when more of them come, and he does not chase the same one for ever.
- The journey is kept on the machine of the girl who started it. If the line breaks, the game finds its way back by itself.

How it works: the machines are introduced at several public places at once, using only the code: the PeerJS meeting
server, and the message exchanges named below, where the introduction is encrypted. After that they talk directly to
each other (WebRTC). Where a router, phone or computer does not allow that, the messages go the long way
round, through free public message exchanges (EMQX, HiveMQ and Eclipse), over all of them at once: whichever delivers first counts, so
one of them may stall or hang up without anybody noticing. The messages are encrypted with a key made from the code, so the
exchanges cannot read them. They are meant for light use and promise nothing, so it is the second choice. If joining fails, the page
says why, with a line of details in small print. Nobody types messages, and no photographs or names other
than Emy, Vilda and Athena are sent. Each creature is run by the machine of the nearest player, so dodging and
blocking never wait for the network. The code is in the section `TOGETHER`.

## How to play
Open `index.html` in any web browser (double-click it).

### Sharing it by link, and playing on an iPhone or iPad
`docs/` holds a copy of the game made for sharing: the same game, with a description and a picture for the link.
GitHub Pages can serve it: in this repository open **Settings → Pages**, choose **Deploy from a branch**, then the
branch and the `/docs` folder. The game is then at <https://alevant1905.github.io/the-legend-of-vilda/>.

After changing `index.html`, run `python3 tools/make_shared_page.py` to bring that copy up to date. It also builds the phone controller, `docs/pad.html`,
from `tools/pad.html` and the connection code in the game.

iPhones and iPads need a web address like this one, because they do not run a downloaded game file. Open it in
Safari and turn the phone sideways. **Share → Add to Home Screen** gives it an icon and the whole screen.

| Touch | Action |
|---|---|
| Left side of the screen | A stick appears under your thumb. Push it far out to run |
| Drag on the right side | Look around. Pinch with two fingers to zoom |
| Sword | Strike; hold to charge a spin |
| Arrow pointing up | Jump, or leap in the saddle |
| Round arrow / shield | Dodge / hold to block, raise it just in time to parry |
| Little face / bell | Dance, sit, laugh, wave, camera / call the pony and your sisters |
| Bow | Hold to draw, drag to aim, let go to loose |
| Sign at the bottom | Use, gather, talk |
| Small ring / eye / bowl / star / arrows | Lock on / creep / eat / starlight / change weapon |
| Tap the map | Make it large |
| Question mark | A hint; tap again to hear more |
| Little house | Home, and back again |
| Bag / pause | Inventory and journal / pause, sound, challenge, hints, photo mode |

On-screen controls appear with the first touch and step aside when a keyboard or mouse is used.
A phone can also be played upright: choose **Play upright instead** when it asks to be turned.

## Create your hero
Press **ENTER** on the title screen to open the **dressing room**. Choose **Emy, Vilda or Athena**, then dress her as
you like. Drag her to turn her round; the picture moves closer to whatever is being chosen.

- **Outfits.** Seventeen ready to wear (forest ranger, rainy day, little fox, woodland fairy, baby dragon…), four pegs per
  girl for outfits of her own, *Surprise me!*, and *As on the first day*, which brings back what she came in.
- **Hair.** Eighteen styles from long and wavy to plaits, bunches, buns and big curls, three lengths, a fringe, any colour, dipped tips.
- **Face.** Nine face paints, glasses, eye colour, freckles, skin, or an uploaded photo (it never leaves the machine).
- **Clothes.** Hoodie, jumper, T-shirt, shirt, rain jacket or dress; shorts, skirts, tutu, leggings, trousers or
  dungarees; eight kinds of shoes and socks to go with them. Twenty dyes or any colour at all, twelve woven patterns in
  two colours, and a picture on the front.
- **Extras.** Hats, ears, a crown, necklaces, earrings, bracelets, nails, a cape, butterfly or dragon wings.
- **Winter.** The wool and the pattern of what she puts on when it snows.

Everything can be undone, is kept on the device, and is seen by sisters playing along. During the journey the same room
opens at the **mirror** by the first fire, from **Wardrobe** in the inventory, or with **0**. With a phone as the
controller, all of it can be chosen from the sofa.

The look is kept in the browser of the device (localStorage) and used again next time; only an uploaded photo is not kept.

## The mirror

The standing mirrors, by the first fire and in the house, are real ones: the woods, the fire, Poochkin and whoever walks by are
reflected in them, at every picture quality. Whoever steps in front of one sees herself at once, because the camera moves aside.
Press **E** (or tap the sign) to look into it, through her own eyes.

- **Turn her** with A and D or by sliding sideways, come closer with W and S; step right back, and she walks
  away. *See my back* turns her round.
- **Make faces**: a big grin, a wink, tongue out, cross-eyed, eyes shut (F, or 1 to 5). She can wave and dance, too.
- **Breathe on the glass** (B) and draw in the mist with a finger or the mouse. *Draw a heart* does it by itself.
- **Change clothes** opens the dressing room, and afterwards she stands before the mirror again.
- **Sisters** who look into it at the same time stand side by side, and everybody sees everybody's faces.

The code is in the sections `THE LOOKING GLASS` and `LOOKING AT HERSELF`.

## The house by the fire

Right beside the first fire stands a log house with two storeys for the three of them. The doors open by themselves, and no
monster gets in: whoever is inside cannot be hurt, the woods outside forget about her, and her hearts come back one by one.

- **Downstairs**: the fireplace is a proper fire (rest, cook, toast marshmallows, save), with a sofa in front of it. Whoever
  rested here wakes up here after a fall. The weapon rack hangs on the south wall, and Poochkin has a basket by the hearth.
- **The kitchen** never runs out of food. The fridge, the stove, the table and the cookie jar fill themselves again a moment after
  something has been taken. Everything mends all hearts; hot chocolate keeps her warm, pancakes make her fast, pizza makes her
  strong. *Fill the satchel* packs food for the road. What is collected on the farm adds new dishes for good.
- **Upstairs**, up the stairs on the right, each of the three has **a room of her own**, with her letter on the door. *Decorate your
  room* changes the walls, their pattern, the quilt, the rug, the lights, who sits on the pillow, the colour of the furniture, and
  two pieces out of eight: telescope, easel, fish tank, guitar, doll's house, rocking horse, bookshelf, piano. There is something to
  do with every one of them. The rooms are remembered on this device, also when a new journey begins, and sisters who play together
  see each other's rooms.
- **Beds**: lie down to sleep until morning, noon, dusk or midnight: all hearts are mended, and there is a dream to tell
  afterwards. Playing together, everybody can be tucked in at once. Jumping on the beds works, too; press jump again on the way
  down. The fastest way downstairs is the banister.
- **Mirrors** hang downstairs, on the landing and in every room.
- Inside, the walls and the roof between the picture and her are left out, like in a doll's house. Through her own eyes (C) the
  house is complete. In winter there is snow on the roof, and the hats come off indoors.

The code is in the sections `THE HOUSE BY THE FIRE` and `ROOMS OF THEIR OWN`.

## The little farm

The back door of the kitchen leads to the farm. The three ponies live here now, with a stable that has a stall for each of them,
and so do a cow with her calf, sheep and a lamb, a goat, a pig with piglets, hens, chicks and a rooster. No monster is let in.

- Scatter corn, and the hens come running; collect the eggs from the nest at the side of the hen house.
- Milk the cow, pet everybody, and give them carrots from the kitchen.
- Brush the ponies in the stable.
- Three vegetable beds: sow carrots, pumpkins, strawberries or sunflowers, water them, and harvest them. They grow while she plays.
- At night the hens sleep in their house, and the others lie down in the grass.

The code is in the section `THE LITTLE FARM`.

## The home button

One press, from anywhere, and she stands in front of her own fireplace: the **little house** on the phone, the tablet and the
phone controller, or the **delete** key (Backspace). Press it again at home, and it brings her **back to exactly where she was**, or straight to the
market, the station, the practice ground or the farm. She lets go of whatever she was doing, even in the middle of a fight.

## The digital clock

A real one, with seven glowing strokes for every digit: beside the map, on the market, and on the mantelpiece in the house. It
shows the time in the woods or the **real time**, in 24 hours or with am and pm, and in six colours. Set it at the market clock, at
the fireplace, or in the pause menu.

## The market

North of the house, around the big clock. People stroll from stall to stall, and like to be said hello to.

- **Mina's sweets:** toffee apples, pretzels, candy floss, ice cream (in winter: roasted almonds), and a bag for everybody.
- **Old Jorgen's toys:** a balloon, a pinwheel that turns faster the faster she runs, soap bubbles and a kite. The key **8**, or
  *Toys* in the bar with the dances, takes them out. Sisters see them, too.
- **Selma's wool:** wool, a spinning wheel, and somebody who buys eggs, milk and vegetables from the farm.
- **Bruna the smith:** sharpens weapons, sells arrows, and builds the giant shield.
- **Pip's stall for pets:** see the next chapter.

**The lemonade stand** beside it is how she earns the money. Customers come and say what they would like: how many lemons, how much
honey, and later ice, strawberries and mint. Their wish hangs over their heads as a picture. The better and quicker it is mixed,
the bigger the tip; eight glasses a day are about 40 rupees. In winter it is hot lemonade. A sister can **help at the stand**: then
both earn the same.

## A pet of her own

At Pip's stall on the market every girl makes her own pet. The first one is a present. Ten kinds to begin with: a little Poochkin, a
cat, a bunny, a fox, a bear cub, a dragon, a unicorn, a hedgehog, a panda and a tiger cub. Then everything can be changed: two colours and
the pattern, a short, curly or long coat, ears, tail, extras such as wings or a horn, the colour of the eyes, the size, and what it
wears round its neck. **Surprise me** rolls the dice. And it gets a **name**, which she writes herself.

From then on it runs along with her, sleeps when she rests, and sits on her back when she swims or rides. It knows seven **tricks**,
likes to be stroked, digs up things now and then, and can be told to wait. Sisters see each other's pets, with their tricks. Each
girl keeps hers on her own device. Poochkin is not jealous. Well, a little.

## The giant shield

Made by Bruna, 60 rupees, in six colours. It unfolds like a fan, and there is **room for at least three behind it**: whoever stands
there is safe, sisters and dog included, and nothing gets through from the front or the sides. Hold the shield button as always. The
key **9** changes between the giant shield and the small, quick one.

## Clothes from the farm

Shear the **sheep** (the wool grows again in three minutes) or comb the **goat**, and bring the wool to Selma's spinning wheel. Choose
what it shall be, choose the colours, and knit what she calls, *knit one* or *purl one*: a very long scarf, leg warmers, woolly
slippers, a lamb hat with ears, a poncho with fringes, or a waistcoat like a cloud. What is finished hangs in the wardrobe for all
three, for good.

## Clothes with a name

Selma also sells clothes by six brands, all of them invented for this game. Whoever buys one (12 to 18 rupees) gets its **logo** for
her shirts, and the pieces that only this brand makes. They hang in the wardrobe for all three, for good.

| Brand | What it is like | Only here |
|---|---|---|
| **Moonhare** | for everybody who dreams in the daytime | track trousers, headphones |
| **Puddlejoy** | for jumping into things | a bucket hat |
| **Ziggybolt** | faster than their own shadow | trainers that light up at every step |
| **Acornia** | from the woods, for the woods | cargo trousers with pockets |
| **Sparklefish** | it glitters, and it does not apologise | flares |
| **Grumblebear** | warm, soft, and only a little bit grumpy | a college jacket, a puffer waistcoat |

New in the dressing room, and free: a jersey, high-tops, a beret, bear ears, a unicorn horn, square glasses and cat eyes, and five more
ready outfits. Eight more **hairstyles**: high ponytail, side plait, half up, space buns, crown plait, big curls, many little plaits and a
pixie cut, new hair colours, and **coloured strands** in any of them.

## The train and the three cities

The **station** lies in the far meadow, in the south-western corner of the woods; the home button goes there, too (*To the station*). When somebody is
waiting, the train comes out of its tunnel. A ticket costs four rupees, and the way back is included. On the way she sits at the window
and looks out, or arrives right away. Sisters on the platform are asked whether they want to come along, and then sit opposite each other. The cities
can be visited at any time, also before level 2.

- **Pelican Bay,** the town by the sea: a beach, a pier, sailing boats, gulls that like ice cream, and the lighthouse.
- **Starlight City,** the city that never sleeps: towers with lit windows, cars that stop for everybody, a **big wheel** whose gondolas carry her up over the roofs, and a **Grand Hotel** where she can stay the night.
- **Snowbell,** the village in the mountains: wooden houses, a huge fir with lights, a giant snowman, and ice to skate on, in summer, too.

### The big wheel

Ten painted gondolas hang on a wheel of steel lattice in the park of Starlight City. It costs nothing. She steps onto the platform, a gondola comes round,
and she takes a seat. **Sisters sit side by side:** the gondola waits until everybody is in (or until somebody says *Off we go!*). It carries them up over the
roofs, **stops at the very top,** and brings them down again; whoever likes stays in for another round. On the way she turns the view as she pleases, or
looks out over the edge herself: *Can you find the fountain? The fire station? The train?* The gondola can be rocked, too. In the evening the wheel is full of
lamps, and when somebody is at the top, fireworks go up over the city.

### A night at the Grand Hotel Comet

The hotel stands on the western street of Starlight City: a red canopy, a red carpet, and HOTEL in lights from top to bottom. Monsieur Alfonse at the desk has a **key**
for the three of them, and the **lift** goes to every floor:

- **Room 7,** all their own: a bed for each girl in her own colour, a bathtub full of bubbles, a television with three programmes, a wardrobe to change clothes, and a telephone for
  **room service.** A little later somebody knocks, and under the silver lid there are pancakes, an ice cream sundae, or a surprise.
- **Sleep until morning:** she lies down under the quilt, and when all the sisters are in bed, the night goes by. All hearts are mended, and everybody has had a dream.
- **The breakfast room:** a buffet with everything from waffles to something for Poochkin, and a stove to **flip pancakes** at: when they are golden, and not a moment later.
- **The swimming pool** on the twelfth floor: jump in, swim among the rubber ducks, come down the **water slide,** and race Nils across and back.
- **The roof,** with the telescope.

One key is enough for all of them, the lift says who is on which floor, and whoever is hand in hand with a sister follows her from floor to floor.

### Every door opens

All the houses, shops and towers of the three cities can be entered: **34 rooms,** each of them furnished in its own way, with somebody at home. When
somebody comes close, the door swings open. Inside there are wooden floors, rugs, stoves and lamps, and the windows look out on the street, the sea or the
snow. The people walk about in their rooms, and say hello with voices of their own. In the street, too, somebody goes into a house now and then, and
comes out again.

**Nearly everything can be touched:** sit down on the sofa or at the table, jump on the beds (whoever presses in the right moment flies up to the lamp), look into cupboards,
chests, drawers and baskets, water the plants, feed the fish, spin the globe, warm up by the fire, switch the lamps on and off. The radio plays, and
everybody in the room dances. In 27 houses a little **glass mouse** is hidden.

**Things that are best done together:**

| Where | What there is to do |
|---|---|
| **Nonna Lucia’s kitchen** (Pelican Bay) | One fans the fire, one stirs, one salts: a soup for everybody |
| **The painter’s studio** (Pelican Bay) | One big sheet of paper, and all of them paint on it at the same time, each on her own screen. The pictures hang on the wall afterwards |
| **The Jansens’ house** (Pelican Bay), **the Bergs’ house** (Snowbell) | Hide and seek: eyes shut, and then look into everything. Somebody is giggling somewhere |
| **The fire station** (Starlight City) | Put out a burning wooden house: one pumps, one aims, one holds the ladder. And slide down the pole |
| **The toy factory** (Starlight City) | One saws, one paints, one packs, and the belt runs |
| **The music hall** (Starlight City) | Drums, cello and trumpet: the band plays when all three are in time |
| **The museum** (Starlight City) | Brunhilda the dinosaur has lost six bones. They have to be found and carried back, one at a time |
| **The post office** (Starlight City) | Twenty-four letters for three cities, sorted by everybody who is there |
| **The village school** (Snowbell) | Draw on the blackboard together; and four questions from Miss Linnea |

**And for one alone:** blow a vase in Lino’s workshop, look for five cats at Grandma Rosa’s, dig up a treasure on the beach with an old map from the captain’s cabin,
grow flowers at Mr. Moss’s, start the little train at the twins’, be a doctor in the teddy hospital, set the clocks at the clockmaker’s (and learn to read one), decorate
a gingerbread house, brush three sledge dogs, and choose skates that leave sparks on the ice.

**From above** one can see everything: up the stairs of the lighthouse, or by lift to the top of the Star Tower and, from any floor, to the roof of the Grand Hotel. Through the
telescope she looks for what the card names; and when a sister is down in the city, she can be found, too.

**Good neighbours:** in ten houses somebody needs something that somebody else has. Ask “Can we help with anything?”, and the card shows where to fetch it, and where
to take it.

These seven have been open for longer:

| House | What there is to do |
|---|---|
| **The bakery** (Pelican Bay) | Decorate a cake: shape, tiers, icing, pattern, edge, and what sits on top. Just for fun, or exactly as somebody has ordered it, for rupees. Her own cake is put on show in front of the shop |
| **The tea room** (Pelican Bay) | An old piano whose keys have colours and numbers. It teaches three songs |
| **The bookshop** (Pelican Bay) | The picture game: find six pairs. An armchair, short stories, and a cat who is asleep |
| **The cinema** (Starlight City) | Three films, played by cuddly toys and read aloud: *The star who was afraid of the dark*, *Sir Poochkin and the stolen crown*, *The bear who could not sleep*. Sisters in the cinema watch together |
| **The arcade** (Starlight City) | *Falling stars*, *Snoff! Snoff!*, *Run, Poochkin!* and *Follow the lights*, and a claw with eight cuddly toys to collect |
| **The fashion house** (Starlight City) | New clothes, and the fashion show: she walks down the catwalk in what she is wearing, and strikes a pose when the ring fits |
| **The cocoa hut** (Snowbell) | Mix a cocoa of her own, and warm her feet by the fire |

**And in the streets** there are

- **the lighthouse** of Pelican Bay: turn the light at night, and guide six ships home,
- **the sandcastle** on the beach, built the way she likes; it stays until she builds a new one,
- **the jump from the roof** of a tower in Starlight City, with a big umbrella, past fourteen stars, onto the target,
- **the little red car:** drive four people to where they want to go. The view follows behind the car: up is ahead, left and right steer, down brakes and goes back. The car
  has a body as solid as it looks: it slides along walls, goes round trees, lamps and benches, and never through a house; people step aside,
- **the big fir** of Snowbell: choose the lights, the baubles, the garland and the top,
- **stars on the ice:** who collects twelve of them fastest?

**What can we do here?** is written on a board at every station. It lists everything in that city; tap something, and the golden paws lead there.
Everything gives a **stamp**. There are two cards in every city, one for the streets and one for what is behind the doors, and each full card wins 25 rupees and a heart container. Every door has its name above it, and the small map shows little pictures.
What one sister builds, finds or wins a stamp for, all of them have.

**People live there.** They walk about on rounds of their own, blink, wave, and have something to say to anybody who says hello. No two look alike; children have the
proportions of children, and grown-ups those of grown-ups.

**The cities are built of photographs:** brick, plaster, sandstone, setts, paving, asphalt, roof tiles and sand are scans of real surfaces. Windows are set back into their walls, with
sills, lintels and keystones; there are balconies with flower boxes, fire escapes, cornices, shutters, and washing on a line between the houses. In every **shop window** lies
what the shop sells: cakes on stands and fresh loaves, coloured glass, teapots, books, dresses on figures, parcels and a post horn, film posters, arcade machines, teddy bears, a cello. On
the pavements there are hydrants, bins, letter boxes, bicycles, manhole covers and tubs of flowers. At dusk one window after the other lights up, the shop windows shine out
into the street, the neon signs colour the walls around them, and the cars switch on their lamps. Whoever comes close can look into the rooms: there are curtains, pictures, bookshelves
and sofas behind the glass, and now and then somebody at home. Real leaves on the trees in the streets, real needles on the firs of Snowbell, and mountains all around it. Rain leaves puddles, and in winter
there is snow on the roofs. The picture looks around walls and pillars, and never through them. The small map shows the city she is in, and hints and golden paws work there as well.

## The practice ground

Behind the farm, with straw men, targets, a machine that throws soft balls, and **Juno** with her foam sword. Nobody can lose a heart
here. **Coach Runa** teaches seven lessons: the strike, three in a row, the whirl, the shield, the roll, the bow (she lends one), and
a friendly match. For each of them there is a **belt**, from yellow to black. Also: a race against the clock, and matches between
sisters, first to five.

## The monsters

Nobody in these woods is meant to give anybody bad dreams. The monsters are round and soft: moblins in short trousers, big brutes
in a bobble hat, a chief whose crown is a little too large, octoroks with a sprout on their heads, bats that are mostly ears, wolf
cubs, a stone sentinel with a garden on its head, and Balo, who is as big as a haystack. They still put up a fight, but a beaten
monster only sits down dizzily, waves a little white flag and runs home. The code is in the section `THE MONSTERS, KINDLY`.

## The weapons of the monsters

What a monster fights with is really in its hand. When it is beaten, the weapon flies out, sticks in the ground in a golden ring,
and **E** (or the sign) picks it up.

| Weapon | Whose | What it is like |
|---|---|---|
| **Cudgel** | Moblins | Harder than the sword, but slower |
| **Cleaver** | Moblins | Short, broad and quick |
| **Stone Hammer** | Brutes | The third blow in a row shakes the ground |
| **War Axe** | The moblin chief | The strongest blade of them all |
| **Stone Blower** | Octoroks | Spits stones and never runs out; hold for three at once |
| **Bat-Wing Boomerang** | Bats | Hits on the way out and on the way back, and brings along what lies on the ground |

**7** goes from one to the next. They hang on the **weapon rack** in the house, and Tolla buys the spare ones.
Playing together, every sister gets a weapon of her own from each monster. The code is in the section `SPOILS`.

## Your own music

A gramophone stands by the campfire in the first glade; the **/** key, the **Music** button on the title and pause screens, and
the phone controller open the same **songbook**, wherever you are. What is playing stands at the top, with a **heart** to keep
it, pause and next. Every sister has her own choices, favourites and tunes.

- **Moods.** Calm, dreamy, cheerful, cosy, adventure, brave, mysterious, magic, dance, silly, rainy day, snowy. These are made up
  while you listen, so no two pieces are alike. Tap the same mood again for another one; the heart keeps exactly the one you hear.
- **Old tunes.** Nineteen that everybody knows, from *Greensleeves* and Pachelbel's *Canon* to *Für Elise*, *Swan Lake*, *In the
  Hall of the Mountain King* and the *Can-can*.
- **When.** The music can follow the woods: choose what plays by day, at night, on your pony, by a fire, in the rain, in the snow,
  in the castle, while you dance and when danger is near. Or pick one thing, and it stays.
- **The band.** How fast, who plays the tune (piano, harp, guitar, flute, violin, cello, clarinet, horn, xylophone, music box or
  thumb piano), how many play along, with or without drums, and how long the birds have the woods to themselves in between.
- **My own.** Paint a melody on a grid of notes that always sound well together, or play it in note by note; the band joins in.
  Four pages for every sister, and each tune can be played in the woods.
- **How loud** the music, the woods and the voices are, each for itself.

When sisters play together, what one puts on, all of them hear; or each listens to her own; or, in one room, only one machine
plays. A tune of your own can be given to a sister as a present. Whoever dances, dances in time.

## On the TV, with a phone as the controller

The game runs on a computer, the computer casts it to the television, and an iPhone is the controller.

1. On a computer on the same Wi-Fi as the TV, open the game in Chrome.
2. In Chrome's **⋮** menu choose **Cast** (newer versions keep it under **Cast, save, and share**), and pick the TV.
3. In the game press **Play on the TV** on the first screen, or **U** at any time.
4. Point the iPhone's camera at the square and tap the link. (Or open `pad.html` next to the game and type the code.)

On the phone, slide on the left to walk (further to run), slide on the right to look around, and use the buttons for the
rest. Whenever the game asks something (menus, riddles, the bag, the story), the words and the choices appear on the phone.
If the phone sleeps, or is used for something else, open the controller again and it finds its way back: the computer
keeps the same code, remembers the phone for a day even across a reload, and shows the square again when the phone drops
out. The square is also on the pause screen (**Play on the TV** / **Phone controller**). On the phone, **Try now** calls
again and **Type a new code** starts over. After a short break the game goes on by itself, with the thumb still on the stick.

**If the controller loses the game now and then:** tap **Connected** in its top left corner. It says whether the line is direct or
goes the long way round over the internet, and lists the last breaks and what caused them. The direct way is much steadier. On a Mac
it needs a permission: **System Settings → Privacy & Security → Local Network**, switch on the browser the game runs in, then
reload the game and the controller. A controller on the long way tries the direct one from time to time and moves over by itself.

Casting adds a short delay between the thumb and the picture, and can look blocky: the woods are hard to squeeze into a
video. The best picture comes from an **HDMI cable** between the computer and the TV; the phone works the same way.
Without a cable, AirPlay usually does better than casting.

**For a 4K television on a cable:** on the Mac, choose the TV as the main display (not mirrored), go full screen, and
change **Picture** on the Play on the TV panel or in the pause menu to **Sharp (4K)**. On a Sony Bravia, set that HDMI
input's signal format to Enhanced, and the picture mode to Game. A USB-C to HDMI adapter must say 4K 60 Hz.
**Picture** has three settings: *Auto* lowers detail when the computer cannot keep up, *Sharp (4K)* always draws the full
picture even if it slows, and *Smooth* draws about 1080p without film grain at a steady thirty frames.

A Chromecast cannot be sent this game from the phone alone: the computer is what draws the woods.

## The four seasons
The woods keep the season that is outside the window: winter from December to early March, then spring, summer and autumn (the
other way round south of the equator). To choose another, shake the **season globe** on the stump beside the first path, or use
**Season** in the pause menu (S). Playing together, everybody has the same season, and anybody may shake the globe.

| | |
|---|---|
| **Winter** | Snow on the ground, the branches, the roofs and the toadstools; tracks behind everybody who walks; hats, scarves, mittens and lined boots for the girls and a scarf for Poochkin; northern lights on clear nights. Frogs, butterflies and fireflies sleep, rabbits turn white, and the ducks and fish gather in the one spring that never freezes, by the landing stage |
| **Autumn** | Every tree turns its own colour, leaves drift down, and there are heaps of them to run or jump into |
| **Spring** | Fresh green, and blossom on some of the trees |
| **Summer** | The woods as they were: swimming, frogs, dragonflies, fireflies |

What there is to do in winter:

- **Skating.** The pond is frozen. Hold a direction to push off and let go to glide. Jumping turns into a jump with a spin, dodging
  into a pirouette. Moblins who follow her onto the ice fall over.
- **The waltz.** A music box stands on the south bank. Every snowflake that lights up over the ice is the next note of *The Blue
  Danube* (Johann Strauss the Younger, 1866), so the tune goes as fast as she skates.
- **The ice run** starts at the tree house, goes once round the great oak and shoots out onto the pond. Lean left and right to catch
  the bells: each makes the sled faster and plays the next note of *Jingle Bells* (J. L. Pierpont, 1857). The slide over the ice is measured.
- **Snowballs.** Stand still in the snow and press E. Throw them, or put one down and roll it until it is big enough for a
  **snowman**: three balls, and a choice of hats. Sisters can build one between them. Snowmen stay until the thaw.
- **Snow angels**: *Lie down*, in the row of faces. And Tolla sells hot chocolate.

The code is in the section `THE FOUR SEASONS`; what the shaders do is in `SNOW_GLSL`, `SNOW_GROUND`, `SNOW_TOPS` and `ICE_MAIN`. Devices
without WebGL 2 stay in summer. `?season=winter` in the address picks one for testing.

## Friends of the wild

Roe deer graze, prick up their ears and bound away; rabbits nibble, sit up and hop; small birds come and go at the bird table near the first campfire. All of them can be fed by hand:

1. Take a handful of seeds from the bird table, or pick berries and apples.
2. Stand still near an animal and press **E** when the sign says *Hold out…*
3. Do not move. When it stops and pricks up its ears, press **E** again to whisper, and it dares to come closer.
4. While a deer or a rabbit eats, she can stroke it.

Birds like seeds and berries, rabbits like berries, apples and seeds, deer like apples and berries, and ducks come to the bank for seeds. After three times they know her: deer and rabbits no longer run when she walks by, and when she rests a bird may come and sit on her shoulder. Feeding all four fills a page in the journal and earns a heart container. Playing together, the sisters see each other's guests.

In real life, watch wild animals from far away, and ask a grown-up before you feed any.

After a shower, look away from the sun for the rainbow, and jump in the puddles.

## The rowing boat

A small wooden boat, the *Willow*, lies at the dock on the west bank of the pond. Walk up to it and press **E**.

- **W A S D** or the stick rows: the boat turns towards where you steer. **Shift** pulls harder. Close to the bank, **E** steps ashore.
- Playing together, a sister can climb in too, in the stern or the bow. She can splash.
- Four bottles drift on the pond, each with a torn piece of a map by one Captain Duckweed. With all four, dig where the cross is.
- After dark, set little lights on the water, from the boat or from the bank.
- In winter the boat sleeps upside down on the bank. In spring it is back.

## Under the stars

On a clear night, stand still in a clearing and press **E** to lie down and look up, or do it from the boat. (Rest at a campfire until midnight if it is still day.)

One star twinkles brighter than the others: put the ring on it, then on the next, until the figure is complete. The stars stand where the real ones stand, as seen from the middle of the northern half of the world, and other seasons show other figures: nine in all. Those that stand low are lifted a little over the treetops. When a shooting star falls, make a wish.

Nobody disturbs her in the boat or under the stars.

## Only together

Four things in the woods that nobody can do alone. They need two or three sisters, each on her own device (see [Playing together](#playing-together)). The board by the first path lists them and lights a pillar of light over the one that is chosen. Each gives a strand for the **friendship bracelet**.

- **The long log.** Three logs lie in the north-east of the woods. One sister takes each end and they carry it in step: too close together, too far apart or in a hurry, and it tips. A third sister walking alongside makes it steadier. On the east bank of the pond they push at the same moment, and three logs make a bridge to the island that stays.
- **The fog hollow.** Down in the fog one sees only her own feet. From the lookout rock one sees which stones are safe. The one above calls out, or sends arrows with the movement keys or the stick; the one below walks. A wrong stone puts her back to the start. Then they change places: everybody has to walk once.
- **The sunbeam.** Three crystals are hidden behind stones where no light reaches them. Two sisters take a mirror each: one catches the beam and sends it to the other, who turns it onto the crystal.
- **The bell choir.** Each sister gets her own bells, and an old tune comes along the line in the colour of each girl. Ring when your own note reaches the white line. 70 of 100 wins the strand.

With all four strands, sisters can take each other's hands: they walk side by side and run faster. The best time through the fog and the best choir are kept on the board.

## The Forest Detectives

Things keep going missing at Tolla's fire: a boot, a bag of hazelnuts, Poochkin's supper. A table with a magnifying glass, a notebook and a field guide stands beside the fire.

1. **Three clues** glitter around the fire: a print, the way the prints lie, and something that was left behind.
2. **Who was it?** Compare the print with the field guide: fox, squirrel, hedgehog, badger, rabbit or roe deer. The prints are drawn after real ones and to the same scale. A wrong guess costs a star and gets an explanation.
3. **The trail.** Real hollows in the earth (or in the snow) lead through the woods, and the grass between them lies flat. The toes point the way. Whoever loses the trail stands still and asks Poochkin: he will find it.
4. **Creep up** to where it lives. Whoever runs is heard, and everybody is gone: keep still, and try again. A vixen plays with her cubs, a badger drags dry grass home backwards, a hedgehog rolls up.

Six cases, a casebook with true facts, and six dens to come back to. Sisters work on the same case: clues, guesses and prints found by one count for all. In winter the hedgehog is asleep. The code is in `CASES`, `PRINTS` and `HOME9`.

## Staying together

When sisters play together, **Stay with** (a sister's name) brings you beside her and walks you along, so that both show
on her screen; a few steps away is allowed, and **Let go** ends it. The one who opened the woods (on the TV, say) has
**Gather sisters**, which brings everyone to her, and **Let sisters go**. **Y** does the same from a keyboard.

## Controls
| Key | Action |
|---|---|
| WASD / Arrow keys | Walk (camera-relative) |
| Shift | Run (uses stamina) |
| V | Creep: harder to see and hear, and sneak strikes do 2.5× damage |
| Mouse / scroll wheel | Look around / zoom. Click once to capture the mouse, Esc to let go; dragging works too |
| Space | Jump. In the saddle: leap |
| Left click / Z | Strike. Three in a row make a combo; **hold** to charge a spin |
| X / L | Dodge. A dodge at the last moment slows time for a flurry |
| Right mouse / K | Raise the shield. Raise it just as a blow lands to **parry** |
| R (hold, release) | Draw and loose the bow, once found |
| F | Lock on to the nearest foe |
| E / Enter | Gather, light, rest, cook, trade, ride, play, high five |
| B | Call: Poochkin and your pony come, and sisters hear it |
| N | Dog school: the number keys give Poochkin commands, E says "good boy" |
| 7 8 9 0, at the water | Bait: worms, bread, shiny lure; skip a stone |
| U | Play on the TV, with a phone as the controller |
| Y | When playing together: walk with her, or gather the sisters |
| J | Ring the Silver Songbell, once you have it |
| T | A row of faces: dance, cartwheel, hooray, laugh, sit, bow, wave, camera, lie down |
| O | The camera: click takes the picture, F turns it round |
| G | Eat the most sensible thing in the satchel |
| Q | Starlight, once found |
| 1 – 6 | Change weapon |
| 7 | The monsters' weapons, one after another |
| I / Tab | Inventory: weapons, trinkets, magic, **satchel**, **journal**, wardrobe |
| Delete / Backspace | Home, and back again |
| 8 | The toy bag |
| 9 | The giant shield or the small one |
| 0 | The dressing room (at the water it skips a stone) |
| C | First person, *through her eyes* |
| / | The songbook: choose the music |
| . and , | The next piece; keep this one as a favourite |
| − and = | Music softer, louder |
| H | A hint, and Poochkin shows the way. Again: more |
| M / P | Mute / pause (with all keys, season, challenge level, hints, photo mode, and save-and-quit) |

## The quest
1. Follow the **pointer** (and the tall light) to the great meadow, and wake the **Ember**.
2. Free the **Vine** from the ring of thorns just north of it.
3. Drive the **moblin camp** from the chest glade in the west; the chest with the **key** will not open
   while they are at your back.
4. Ring the song of the **Aurora** by the crystal grotto. The three pieces can be found in any order.
5. Stand on the three letters before the ancient gate in the north, and unlock it.
6. Face **Balo, Lord of the Dark Woods**. Light the three letters in his court to tear his dark open, then make him
   charge a wall and strike while he is dazed. At half strength the dark closes again, and he rains embers.
7. Stand around him and make the **light whole**, then keep wandering if you like.

## For the fun of it
- **Ponies.** Three graze at the little farm beside the house, one for each sister. An apple makes a friend, and then she gets a
  name. She carries her girl at a gallop, leaps rails and rocks, scatters small foes, waits where she is left and comes when
  called. Ponies do not go into the castle or the water.
- **Swimming.** The pond can be swum in. Five moon pearls lie where the water shines. Clothes stay wet for a while.
- **Jumping**, also over the shockwaves Balo sends along the ground.
- **Dancing and the rest.** Sisters see each other dance, turn cartwheels, laugh and sit. Sitting by a lit fire mends hearts
  slowly. Two sisters side by side can **high five**, which does both good.
- **The maypole**, north of the house by the fire, has five games. Nothing bites while one is on:

| Game | |
|---|---|
| The ring race | Twice round through fourteen rings, on foot or in the saddle. Ribbons for good times |
| Butterfly dash | As many as you can in a minute. Some fly high: jump |
| Tag | For two or three. Do not be IT when the bell rings after ninety seconds |
| Puffball battle | For two or three. Ninety seconds, every hit is a point |
| Hide and seek | For two or three. One counts to twenty with her eyes shut; names, arrows and map dots disappear, and whoever hides giggles now and then |

  Best times are kept on the device. The code is in the sections `PONIES` and `FOR THE FUN OF IT`.
- **Bouncing mushrooms.** Six fat caps stand between the start of the road and the maypole. Every bounce in a row throws higher
  and sings a note higher; star-berries hang above them. Seven in a row earn springy shoes.
- **Puffballs** grow in little rings. Pick some and the strike button throws them: a cloud of dust in the thrower's colour, and
  whoever is hit has to sneeze. Creatures forget what they were angry about.
- **The camera and the album.** Twenty-one animals can be photographed, each with a true fact and its own voice. Turned round, it
  takes a picture of everybody together after three seconds. Pictures stay on the device.
- **Frogs** sit on the lily pads. They hop off when somebody comes too close without creeping.
- **The rope swing** hangs from an old willow on the south bank of the pond. Hold forward to swing higher, let go with the jump
  key, and the splash is measured in metres. One girl at a time; the others can watch.
- **Skipping stones.** Flat stones lie all along the waterline. Take one, and throw when the needle is in the middle.
- **Marshmallows.** Any lit campfire will toast one: white, cream, gold, brown, black. A golden one mends two hearts and is
  shared with sisters who are close by.
- **Fireflies in a jar.** After dark, seven of them give enough light to walk by. In the morning they fly home.
- **Poochkin**, the family dog, comes along on every journey: he has black curls, a white spot, and always a stick. Pat his curls, throw the
  stick, and he brings it back, out of the pond too. He smells buried treasure and digs for it, growls when somebody is lurking,
  barks at moblins, waits under the tree house, and lies down beside whoever sits by the fire. Playing together, all sisters share
  one dog.
- **The tree house** stands in a great oak east of the pond: a ladder, a spyglass, a bell the others can hear, and a tin with one
  cookie a day. Nothing can hurt her up there.
- **The rope across the pond** starts at the tree house. Hold on to the far bank, or let go and try to land on the floating planks.
- **Fishing**, from anywhere along the shore, the landing stage or the planks. Pick a bait, press E, and a ring travels over the
  water: press again when it is over one of the fish you can see swimming. When the float goes right under, press, then reel,
  but not while the fish pulls. Roach like bread, perch like worms (by the planks), tench hide among the lily pads, the pike
  lies by the reeds and only takes the shiny lure, and the old golden carp comes up after dark. All of them are let go again.
- **Fisher Finn** sits at the west end of the pond with four tasks: a first fish; a roach, a perch and a tench; a pike; and the
  golden carp. His fish book shows who likes what and how big the biggest was. The last task earns a golden rod. Playing
  together, the sisters fill one fish book.
- **Mushrooms**, twelve real kinds. Walk up to one, look underneath, at the stem and inside, smell it, see where it
  grows, and then name it, with a photograph of the real thing beside you. Seven are good to eat once cooked, two are
  poisonous and three are deadly. Eating a bad one makes her ill; a deadly one makes her faint, and she wakes beside
  **Hazel the forager**, who sets three tasks and keeps the field guide. **In real life, never eat or taste a wild
  mushroom**; some deadly ones look just like good ones.
- **Elder Lark** asks for the scale, do re mi fa so la ti do. Sing it one note at a time, starting on any note, into the
  computer's microphone or into the phone controller; she lights each step as you reach it. Or tap eight bells in order
  from low to high. She gives the **Silver Songbell**: ring it (**J**) and hearts mend for everyone near, and creatures
  stop to listen. The sound is only listened to on the device itself; nothing is recorded or sent anywhere.

- **Dog school.** Ten commands in three lessons: sit, lie down, come, stay, shake a paw, speak, roll over, spin, take a bow, jump.
  Give a command, watch him, and praise him the very moment he does it. Praise at the right moment is worth a whole paw, late
  praise half a paw, and praise for the wrong thing costs half a paw. Three paws, and he has learned it; five, and he never fails.
  When he has had enough, throw the stick. Learning everything takes about five minutes.
- **The great dog show** is held in the ring on the meadow south-east of the pond. Madam Truffle lets him in when he knows all ten
  commands. Round one: she asks, he obeys. Round two: five jumps, each called at the right moment. Round three: twenty seconds of
  whatever he does best, with a bow at the end. Biscuit, Snowball and Rocket are after the golden cup as well, and after every win
  they come back a little better. Playing together, the sisters take turns, and tricks they do one after the other count more.

  Poochkin, the tree house, the rope and the reeling are in the sections `POOCHKIN` and `POOCHKIN'S SUMMER` of the code, the
  shore, the bait and Finn in `FISHER FINN AND THE POND` (`CHAPTERS`, `LIKES`, `SHAD`), the school and the show in `THE GREAT DOG SHOW`: the commands are in `CMDS`, what the judge says in `JUDGE_SAYS`.

## The riddle book
Every keeper has a character, a voice and riddles of her or his own: forty-seven in all. A wrong answer is struck out and gets a
hint; the loudspeaker (or R) says everything again. Keepers stay where they are, and whoever comes back gets another riddle, one she
has not solved on that device yet. The questions are in `BOOK`, one block per keeper: `q` the question, `a` three answers with the
right one first, `h` the hint, `y` what is printed when it is solved. A new or changed question needs a new recording to be heard;
without one it is only written.

## Surfaces and leaves, and where they come from
| | |
|---|---|
| Ground, bark, rock, wood, thatch, castle stone | Photo scans by [Poly Haven](https://polyhaven.com), CC0: forrest_ground_01, forest_leaves_02, forest_leaves_03, forest_ground_04, bark_brown_02, pine_bark, mossy_rock, rock_boulder_dry, rough_wood, ganges_river_pebbles, reed_roof_04, castle_wall_slates |
| The walls, streets, roofs and floors of the cities | Photo scans by [Poly Haven](https://polyhaven.com), CC0: brick_wall_006, painted_plaster_wall, white_sandstone_bricks_03, cobblestone_square, asphalt_04, concrete_pavement_02, clay_roof_tiles_02, grey_roof_tiles_02, coast_sand_01, herringbone_parquet, marble_01, concrete_wall_008 |
| Leaves | Photographed leaves by [ambientCG](https://ambientcg.com), CC0, set along twigs for this game, and the twigs put together to whole boughs when it opens, so that a leaf is no longer than a finger; for autumn every twig is dyed a colour of its own, for spring the boughs carry blossom: beech, hornbeam, hazel, oak, maple, fir, chervil, geranium, ivy; and the grass tufts, reeds and meadow flowers |
| Sky | kloofendal_48d_partly_cloudy_puresky by Poly Haven, CC0 |

## Voices and where they come from
| | |
|---|---|
| Keepers, talking animals, Tolla, Balo, Madam Truffle, Fisher Finn, Hazel, Elder Lark, the calls at dog school, the story | [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) (Apache 2.0), recorded for this game, with a throat and a room of their own for each |
| Wolves, elk, finches, the rumble in Balo's roar | U.S. Fish and Wildlife Service, public domain |
| Moblins | [Boar growls](https://commons.wikimedia.org/wiki/File:Boar.Grwls%281%29.ogg) by GrWolf1129, CC BY-SA 4.0, shortened and changed in pitch |
| Owl | [Strix aluco male](https://commons.wikimedia.org/wiki/File:Strix_aluco_male.oga) by Vianney Bajart, CC BY-SA 4.0, shortened |
| Horse, crow, duck, frog, mouse, dog, cricket, sneeze, laughter | Freesound, CC0: Kubuzz, ohmypro, AntumDeluge, JarredGibb, katzlbt, Zabuhailo, toefur, Jace, ipears1, ClaudeDebussy, fattirewhitey, kim.headlee, Reitanna |
| Cow, sheep, goat, pig, hen, rooster, chicks | Freesound, CC0: JarredGibb, Garuda1982, beskhu, jsbarrett, raremess |
| Poochkin | Freesound, CC0: fabiopx, esperri, moffet; the panting is made for this game |
| The audience at the dog show | Freesound, CC0: gladkiy, qubodup |

The two clips under CC BY-SA stay under that licence. The visitors from other people's stories keep the recordings they came with.

## Music and where it comes from

The moods are composed by the game itself. The melodies of the old tunes are long in the public domain (Beethoven, Pachelbel,
Petzold, Grieg, Vivaldi, Brahms, Tchaikovsky, Offenbach, Johann Strauss, Satie, Pierpont, and songs from England, Scotland, Ireland,
France and Russia); the arrangements are the game's own. The recorded notes of piano, harp, guitar, flute, violin, cello, clarinet,
French horn and xylophone are from [tonejs-instruments](https://github.com/nbrosowsky/tonejs-instruments) by Nicholas Brosowsky,
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), shortened and made to loop.

## Around the main road
- **Day, night and weather.** A day lasts fifteen minutes. Mist lies in the woods at dawn, storms roll through,
  and rain hides your footsteps. After dark, wolves hunt; they will not come near a fire or a lit lantern.
- **Foes with senses.** They see in a cone, hear running feet, call each other, search when they lose you and
  take turns attacking. Every attack has a readable wind-up. A second camp, a sleeping **Stone Sentinel** by
  the watchtower (its back is its weak side) and night wolves join the octoroks, moblins and bats.
- **Campfires.** Rest until a chosen hour, cook, and save. If she falls she wakes at the last fire with a
  fifth of her rupees gone.
- **Foraging and cooking.** Apples, mushrooms, duskberries and night-blooming moonbloom become four dishes
  that heal and lend Might or Swiftness.
- **Tolla the Peddler** sells arrows, tonics, a whetstone, a stamina vessel, a quilted lining and a map.
- **Side quests** in the journal: companions, camps, the Sentinel, riddles, the lamplighter's round, wolves,
  cooking, buried treasure and perfect dodges, each with a lasting reward.
- **Three challenge levels** (Gentle, Hero, Legend), changeable from the pause screen.
- **The game saves itself** to this browser (localStorage) every 45 seconds and at each fire. ENTER on the title continues;
  N begins a new journey.

## Technical notes
- **Phones and tablets**: the same woods are built with fewer blades and leaves, distant land uses a coarser index,
  shadows refresh every other frame, and the 3D resolution follows the measured frame rate. `?lite=1` / `?lite=0` forces either build.
- **Compact world**: land geometry is indexed and packed tile by tile while it is generated. Loading used to hold close to
  3 GB in memory and 462 MB on the graphics card; now it is about 70 MB and 174 MB (72 MB on phones), with the same picture.
- **Time of day and weather** (`ENV`): one solver drives sun and moon direction, key and ambient colour, sky tint,
  fog, wetness and lightning, and every pass reads from it.
- **Real point lights**: the eight most important lamps, fires and glowing things near the hero light the world.
- **GPU-side creatures**: meshes are uploaded once and drawn with a matrix instead of being rebuilt on the CPU
  every frame, so assembling a frame takes about 2 ms instead of 17 and uploads 0.3 MB instead of about 21.
- **Jointed bodies**: moblins, bats, wolves, the Sentinel, Balo and the heroes move their limbs from their own state. The girls' knees and
  elbows bend in the vertex shader; steps are as long as a child's, and hands reach for the sword, shield or bow.
- **Living sward**: up to 160,000 separate blades of grass around the lens, drawn as copies of one tuft. They bend with
  the gusts and lie down under feet; only tiles that come into view are sown again.
- **Fur**: animals are drawn several times over, a hair's breadth further out each time. Eyes, teeth and claws stay bare.
- **Light of the day**: colours are worked out in linear light, with a sun and a sky in natural proportion; the exposure opens by day and closes at night.
- **The pond** is a mirror: the woods are drawn once more upside down into a small picture, bent by the ripples. At the bank one sees the bottom.
- **Nearest first**: the land is drawn from front to back, so what stands behind a bush costs nothing.
- **A lighter picture when needed**: phones trade resolution, computers step down sharpness, then grass and fur.
- Single self-contained `index.html` — custom WebGL renderer: rolling-hill terrain, low-poly trees/rocks/ruins,
  animated water shader, directional + hemisphere lighting, distance fog.
- Character creator + inventory share one `LOOK` object that drives every vertex colour, hair style
  and the photo-face patch; looks persist via localStorage.
- Custom faces: the creator's "Upload photo…" crops any portrait into the same 420×502 face texture
  the photo-face patch consumes, so a real face can drive the hero.
- Graphics pipeline (the "hyper-realistic" pass):
  - **Sun shadow mapping** — a 1024² ortho light camera follows the player; light-space depth is
    packed into an RGBA8 color texture (WebGL1-safe) and sampled with 3×3 PCF + normal-offset bias,
    so trees, heroes, monsters and ruins all cast real directional shadows.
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
- **Scanned materials**: twenty-four surfaces with colour, relief and height (twelve of the woods, twelve of the cities), and four sheets of leaf twigs, in WebGL 2 texture arrays
  (`MATS`). A map of the woods (`splat`) says how much path, leaf shade, shore and shelter there is at every spot, and the materials
  creep into each other through their own relief, so nothing ends at the edge of a tile. The land, the pond and everybody alive
  have a light model each: `LAND_MAIN`, `WATER_MAIN`, `CHAR_MAIN`. Where there is no WebGL 2 the older, painted look is used
  (`?gl1=1` shows it). A **real sky** gives clouds, horizon, ambient light and the colour of the distance, and turns with the sun.
- The lantern trail is carved into the map grid, so terrain, minimap and pathing all know about it.
- Debug URL params for testing: `?autostart=1&x=<tile>&y=<tile>&front=1&camdist=<n>&yaw=<rad>&god=1&dbg=1&look=painted&style=short&skin=r,g,b&hair=r,g,b&hood=r,g,b&creator=1&inv=1`.
- Camera-relative movement and a smooth over-the-shoulder follow camera; press **C** for first-person.
  A trunk, a crown or anybody standing between the lens and her is seen through along the line of sight.
- Music: a small band in WebAudio. Recorded notes of nine instruments (a few of each, pitched to what is needed), a music box and
  drums made in code, a room made of decaying noise. Moods are composed as they play: a motif, its answer, a middle part and the
  motif again, over a chord sequence, and a number that always gives the same piece. Old tunes are kept as notes and chords; what the
  others play around them is arranged by the game. The band is written one bar ahead. Sound effects are synthesized. Voices are MP3, played through the same mixer: placed by
  distance and direction, with an echo between the trees, and the music steps back while somebody speaks (`Vox`, `Speak`, `Beast`).
- Value-noise-generated forest, hand-placed paths, clearings, pond and boss arena.

## Mushroom photographs

From Wikimedia Commons, resized for the game. Each link goes to the original and its licence. The facts on the cards
were checked against the English Wikipedia article for each species.

| Species | Photograph by | Licence |
|---|---|---|
| *Cantharellus cibarius* | [Strobilomyces](https://commons.wikimedia.org/wiki/File:Chanterelle_Cantharellus_cibarius.jpg) | CC BY-SA 3.0 |
| *Omphalotus illudens* | [KeithMiklas](https://commons.wikimedia.org/wiki/File:Jack_o%27_Lantern_Mushroom_Fungus.png) | CC BY-SA 4.0 |
| *Morchella americana* | [Alan Rockefeller](https://commons.wikimedia.org/wiki/File:Morchella_americana_closer.JPG) | CC BY-SA 4.0 |
| *Gyromitra esculenta* | [Toffel](https://commons.wikimedia.org/wiki/File:Fr%C3%BChjahrslorchel.JPG) | CC BY-SA 3.0 |
| *Calvatia gigantea* | [Sulfur](https://commons.wikimedia.org/wiki/File:Giant_Puffball.jpg) | CC BY-SA 3.0 |
| *Amanita bisporigera* | [Dan Molter (shroomydan)](https://commons.wikimedia.org/wiki/File:Amanita_bisporigera_17932.jpg) | CC BY-SA 3.0 |
| *Pleurotus ostreatus* | [Jean-Pol Grandmont](https://commons.wikimedia.org/wiki/File:Pleurotus_ostreatus_JPG7.jpg) | CC BY 3.0 |
| *Boletus edulis* | [ReddishClover](https://commons.wikimedia.org/wiki/File:Boletus_edulis_IT.jpg) (cropped) | CC BY-SA 4.0 |
| *Laetiporus sulphureus* | [Rror](https://commons.wikimedia.org/wiki/File:Laetiporus_sulphureus_big.jpg) | CC BY-SA 3.0 |
| *Coprinus comatus* | [Bigredwine1](https://commons.wikimedia.org/wiki/File:Coprinus_comatus,_the_shaggy_ink_cap,_lawyer%27s_wig,_or_shaggy_mane_mushroom.jpg) | CC BY-SA 4.0 |
| *Amanita muscaria* | [Kieran Roy Powell](https://commons.wikimedia.org/wiki/File:Amanita_muscaria_Aberystwyth_2023.jpg) | CC BY 4.0 |
| *Galerina marginata* | [Alan Rockefeller](https://commons.wikimedia.org/wiki/File:Galerina_marginata_Point_Reyes.jpg) | CC BY-SA 4.0 |
