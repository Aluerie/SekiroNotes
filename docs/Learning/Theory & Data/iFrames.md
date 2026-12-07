---
banner: "[[doc-image212.webp]]"
banner_y: 24
---

# 🥐 iFrames

<span class="c-linkblue">🌍</span>Extra Sources:

- 🟧[Easier i-frames](https://www.nexusmods.com/sekiro/mods/417) mod description.

- <span class="c-linkblue">🐔</span>[Invincible Frames](https://wiki.biligame.com/sekiro/%E6%97%A0%E6%95%8C%E5%B8%A7)

For DSAnimStudio look for <span class="c-green">Event\[954\] (X)</span>with attached attack id <span class="c-green">(X)</span>, from which the animation protects.

<table style="width:100%;">
<colgroup>
<col style="width: 7%" />
<col style="width: 29%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 27%" />
<col style="width: 18%" />
</colgroup>
<tbody>
<tr>
<td></td>
<td></td>
<td colspan="3">Frames@<strong>30 FPS</strong>. Duration</td>
<td></td>
<td>Animation ID</td>
</tr>
<tr>
<td>Category</td>
<td>Motion</td>
<td>Start Up</td>
<td>Active</td>
<td style="--bg:#b6d7a8">Duration</td>
<td>Notes</td>
<td><p>Fuck, i added this column so late</p>
<p>that a lot of animations are missing and idc to go back to add them</p></td>
</tr>
<tr>
<td colspan="6" style="--bg:#ffeb84">Type of Invincibility 1: Immune to normal attacks (non-kanji) and <span class="c-orange">🈲Grabs</span></td>
<td style="--bg:#ffeb84"><p>2 is non-kanji attacks</p>
<p>7 is <span class="c-orange">🈲Grabs</span></p></td>
</tr>
<tr>
<td rowspan="3">🟢<span class="c-green">Dash</span></td>
<td><p>Locked: Forward OR</p>
<p>Unlocked: Any Direction (same animation as ^)</p></td>
<td>0</td>
<td>9</td>
<td style="--bg:#b6d7a8">300 ms</td>
<td></td>
<td>a000_213301</td>
</tr>
<tr>
<td>Locked Left, Right or Backward</td>
<td>0</td>
<td>6</td>
<td style="--bg:#b6d7a8">200 ms</td>
<td>Impossible to do these animations unlocked</td>
<td>a000_213302, 03 and 04</td>
</tr>
<tr>
<td>Underwater 🟢<span class="c-green">Dash</span></td>
<td>none</td>
<td>none</td>
<td style="--bg:#b6d7a8">none</td>
<td>No i-frames at all so beware</td>
<td><p>some animations near</p>
<p>a000_041400</p></td>
</tr>
<tr>
<td rowspan="2">🟢<span class="c-green">Jumps</span></td>
<td><p>Sprinting Jump</p>
<p>Locked Left, Right or Backward</p>
<p>(pretty much all jump types except below⬇️: )</p></td>
<td>0</td>
<td>3*<br />
(read the note)</td>
<td style="--bg:#b6d7a8">100 ms</td>
<td>This is not factually correct, because "jumping start-up animation" merges with "jumping mid-air animation" so in reality, i-frames from both of these animations merge together; but how <em>exactly</em> it's not clear;<br />
It's probably like 3-5 frames on average in total ?</td>
<td><p>201010</p>
<p>201111 up to 201117<br />
201210</p></td>
</tr>
<tr>
<td>Locked Forwards <strong>Walking</strong> Jump<br />
Neutral Vertical</td>
<td>none</td>
<td>none</td>
<td style="--bg:#b6d7a8">none</td>
<td>Weird that these two are the only jump variants without iframes against non-<span class="c-orange">🈲Sweeps</span>.</td>
<td>201110<br />
201050 201055</td>
</tr>
<tr>
<td rowspan="2"><span class="c-darkred">⚔️Combat Arts</span></td>
<td><span class="c-darkred">⚔️Senpou Leaping Kicks</span></td>
<td>9</td>
<td>6</td>
<td style="--bg:#b6d7a8">200 ms</td>
<td></td>
<td></td>
</tr>
<tr>
<td><span class="c-darkred">⚔️High Monk</span></td>
<td>0</td>
<td>12</td>
<td style="--bg:#b6d7a8">400 ms</td>
<td>Really? I don’t believe it 😄(didn't test)</td>
<td>a107_316710</td>
</tr>
<tr>
<td colspan="6" style="--bg:#ffeb84">Type of Invincibility 2: Immune to <span class="c-orange">🈲Thrusts</span></td>
<td style="--bg:#ffeb84">6 is <span class="c-orange">🈲Thrusts</span> attack type</td>
</tr>
<tr>
<td rowspan="2">🟢<span class="c-green">Dash</span></td>
<td>Locked Left, Right or Backward</td>
<td>0</td>
<td>6</td>
<td style="--bg:#b6d7a8">200 ms</td>
<td></td>
<td>a000_213302, 03 and 04</td>
</tr>
<tr>
<td><span class="c-blue">🪣Mikiri</span> (forward 🟢<span class="c-green">Dash</span> locked / unlocked)<br />
with a proper facing direction</td>
<td>0</td>
<td>9</td>
<td style="--bg:#b6d7a8">300 ms</td>
<td>Technically it's not an i-frames mechanic but "neutralization": a neutralized attack is not able to hurt <em>anybody</em>.<br />
Example: if we <span class="c-blue">🪣Mikiri-counter</span> ministry's guys <span class="c-orange">🈲Thrust</span> - it can't hurt Ashina forces anymore, but if we iframe it - it obviously still can hurt them.</td>
<td></td>
</tr>
<tr>
<td colspan="6" style="--bg:#ffeb84">Type of Invincibility 3: Immune to <span class="c-orange">🈲Sweeps</span></td>
<td style="--bg:#ffeb84">1 is <span class="c-orange">🈲Sweeps</span> attack type</td>
</tr>
<tr>
<td rowspan="2">🟢<span class="c-green">Jumps</span></td>
<td>Neutral Vertical</td>
<td>0</td>
<td>33</td>
<td style="--bg:#b6d7a8">1100 ms</td>
<td></td>
<td></td>
</tr>
<tr>
<td>Directional</td>
<td>0</td>
<td>38</td>
<td style="--bg:#b6d7a8">1270 ms</td>
<td></td>
<td></td>
</tr>
<tr>
<td>🟢<span class="c-green">Grapple</span></td>
<td>All 🟢<span class="c-green">Grapple</span> motions</td>
<td colspan="4">Start from the same time as invincibility type 1, ends when <span class="c-lightgreen">Wolf</span> lands;</td>
<td></td>
</tr>
<tr>
<td rowspan="2"><span class="c-gold">🪚Prosthetic Tools</span></td>
<td><span class="c-gold">🪚Sabimaru</span> (a few jumping parts in the combos)</td>
<td>12</td>
<td>30</td>
<td style="--bg:#b6d7a8">1000 ms</td>
<td></td>
<td>a075_410000</td>
</tr>
<tr>
<td><span class="c-gold">🪚Axe</span> (Last jumping part in combos)</td>
<td>Y</td>
<td>24</td>
<td style="--bg:#b6d7a8">800 ms</td>
<td>Y depends on the combo used.</td>
<td>400010</td>
</tr>
<tr>
<td rowspan="7"><span class="c-darkred">⚔️Combat Arts</span></td>
<td><span class="c-darkred">⚔️Nightjar Slash</span></td>
<td>9</td>
<td>18</td>
<td style="--bg:#b6d7a8">600 ms</td>
<td></td>
<td></td>
</tr>
<tr>
<td><span class="c-darkred">⚔️Nightjar Slash Reversal</span></td>
<td>21</td>
<td>21</td>
<td style="--bg:#b6d7a8">700 ms</td>
<td></td>
<td></td>
</tr>
<tr>
<td><span class="c-darkred">⚔️Floating Passage / ⚔️Spiral Cloud Passage</span> 2nd part</td>
<td>5</td>
<td>15</td>
<td style="--bg:#b6d7a8">500 ms</td>
<td></td>
<td></td>
</tr>
<tr>
<td><span class="c-darkred">⚔️Floating Passage / ⚔️Spiral Cloud Passage</span> 4th part</td>
<td>8</td>
<td>15</td>
<td style="--bg:#b6d7a8">500 ms</td>
<td></td>
<td></td>
</tr>
<tr>
<td><span class="c-darkred">⚔️Senpou Leaping Kicks</span></td>
<td>0</td>
<td>36</td>
<td style="--bg:#b6d7a8">1200 ms</td>
<td></td>
<td></td>
</tr>
<tr>
<td><span class="c-darkred">⚔️High Monk</span></td>
<td colspan="3">The whole animation</td>
<td>Also kicks the enemy for that massive counter damage vs <span class="c-orange">🈲Sweep</span> Low Position Vulnerability.</td>
<td></td>
</tr>
<tr>
<td><span class="c-darkred">⚔️Sakura Dance</span></td>
<td>0</td>
<td>132</td>
<td style="--bg:#b6d7a8">4400 ms</td>
<td></td>
<td></td>
</tr>
<tr>
<td colspan="6" style="--bg:#ffeb84">Type of Invincibility 4: Immune to everything</td>
<td style="--bg:#ffeb84"></td>
</tr>
<tr>
<td><span class="c-gold">🪚Prosthetic Tools</span></td>
<td><span class="c-gold">🪚Mist Raven</span></td>
<td>0</td>
<td>Y</td>
<td style="--bg:#b6d7a8">~750 ms</td>
<td>Y depends on motion, i.e. running/standing but they are all around 20-24 frames.</td>
<td>a074_404040</td>
</tr>
<tr>
<td rowspan="2">Animations</td>
<td>Rolling + Getting up after being down</td>
<td>0</td>
<td>24</td>
<td style="--bg:#b6d7a8">800ms</td>
<td></td>
<td></td>
</tr>
<tr>
<td><span class="c-blue">🪣Mikiri</span> animation, <span class="c-blue">🪣DB</span>, Opening Doors, etc.</td>
<td colspan="3">The whole animation.</td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

- For reference, Elden Ring's medium / light roll has 13 i-frames, which is 433 ms. However Elden Ring rolls might feel clunky for seasoned Sekiro players as Elden Ring's roll happens on key release while in Sekiro it works on key down. It really is a huge, even monstrous, difference. I often feel like I'm playing "on high ping" when I try to roll in the Elden Ring. This feeling is really terrible. Idk how to learn to deal with it.

- This table doesn’t cover all animations, i.e. I left out

  - <span class="c-plum">⚫Enfeebled</span> <span class="c-lightgreen">Wolf</span>’s Jump i-frames.

  - Various wall-jumps (they all give protection against <span class="c-orange">🈲Sweeps</span>)

  - 🟢<span class="c-green">Jump Kick</span> landing animation has protection against <span class="c-orange">🈲Sweeps</span> (is there any boss who follows up a <span class="c-orange">🈲Sweep</span> with another instant <span class="c-orange">🈲Sweep</span> after being 🟢<span class="c-green">Jump Kick'ed</span>? 🤔)

- I should note that the following moves don’t have any kind of i-frames: <span class="c-darkred">⚔️Dragon Flash</span>, <span class="c-darkred">⚔️Whirlwind Slash</span>, <span class="c-darkred">⚔️Ashina Cross</span>, various <span class="c-blue">🪣Chasing Slice</span> and skills alike to it, <span class="c-gold">🪚Umbrella</span> release: I've seen some redditors claim otherwise so ehm I guess I will leave it here 🤓.

- For the purpose of the table above enemy⚡Lightning attacks count as normal ones of type#2 (which I called "non-kanji attacks" however ⚡Lightning attacks do have kanji, fml) so they are dodged with Type of Invincibility 1 or 4 from the table.

- Special Interactions: <span class="c-darkred">⚔️Sakura Dance</span> can do a <span class="c-blue">🪣Lightning Reversal</span> without chip damage to <span class="c-lightgreen">Wolf</span> ;

## 🥐 Mystery

A mystery that needs some investigation. According to DSAnimStudio these animations have iframes, but if you try to iframe stuff in the actual game with them - it won't work. Maybe some more rows are wrong in the table above.

<table style="width:100%;">
<colgroup>
<col style="width: 7%" />
<col style="width: 29%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 27%" />
<col style="width: 18%" />
</colgroup>
<tbody>
<tr>
<td>🟢<span class="c-green">Jumps</span></td>
<td>Un-directional locked off jump</td>
<td>0</td>
<td>3</td>
<td style="--bg:#b6d7a8">100 ms</td>
<td></td>
<td></td>
</tr>
<tr>
<td rowspan="5">🟢<span class="c-green">Grapple</span></td>
<td>Stationary Small Upward Angle</td>
<td>26</td>
<td>10</td>
<td style="--bg:#b6d7a8">330 ms</td>
<td></td>
<td rowspan="5"><p>Some animations around</p>
<p>a000_202010</p></td>
</tr>
<tr>
<td>Stationary Large Upward or Downward Angle</td>
<td>21</td>
<td>10</td>
<td style="--bg:#b6d7a8">330 ms</td>
<td></td>
</tr>
<tr>
<td>Post Grapple Forward</td>
<td>15</td>
<td>5</td>
<td style="--bg:#b6d7a8">160 ms</td>
<td></td>
</tr>
<tr>
<td>Post Grapple Upward</td>
<td>20</td>
<td>10</td>
<td style="--bg:#b6d7a8">330 ms</td>
<td></td>
</tr>
<tr>
<td>Aerial</td>
<td>10</td>
<td>5</td>
<td style="--bg:#b6d7a8">160 ms</td>
<td>Advantage over stationary is that it’s quite faster</td>
</tr>
</tbody>
</table>

This is why don't take the table above for granted. \#ToDo: We've gotta check some suspicious values.

**Conclusions and TLDR.**

<table>
<colgroup>
<col style="width: 3%" />
<col style="width: 31%" />
<col style="width: 65%" />
</colgroup>
<tbody>
<tr>
<td></td>
<td>Short</td>
<td>Notes</td>
</tr>
<tr>
<td></td>
<td>Be mindful about Locking/Unlocking</td>
<td>Severe difference for iframes amount between locked/unlocked 🟢<span class="c-green">Dash</span> animations.</td>
</tr>
<tr>
<td></td>
<td>Generally, it's not worth trying to iframe things with 🟢<span class="c-green">Jumps</span></td>
<td></td>
</tr>
<tr>
<td></td>
<td>Locked Sideways/Backwards 🟢<span class="c-green">Dashes</span> have i-frames against <span class="c-orange">🈲Thrusts</span></td>
<td>Quite a secret knowledge that is worth mentioning twice. However, locked off 🟢<span class="c-green">Dash</span> often works due to avoiding hitbox with a quick position-change rather than i-framing it.</td>
</tr>
<tr>
<td></td>
<td>🟢<span class="c-green">Grapple</span> animation out of aerial state is the fastest</td>
<td>So it’s preferred to preemptively jump before 🟢<span class="c-green">Grappling</span>.</td>
</tr>
</tbody>
</table>
