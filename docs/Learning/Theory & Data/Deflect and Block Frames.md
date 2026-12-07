---
banner: "[[doc-image212.webp]]"
banner_y: 24
---

# 🦜 Deflect/Block Frames

🌏Extra Sources:

- [The Truth About Sekiro Parry Frames by @ahmz1404](https://www.youtube.com/watch?v=GRdHVXfVbfI)

- [Sekiro Deflecting EXPLAINED by @Igor](https://www.youtube.com/watch?v=d4zsm63x730&list=WL&index=12&t=1s)

- <span class="c-linkblue">🐔</span>[Research on the Bounce Mechanism for Wolves - Bilibili](https://www.bilibili.com/opus/476020326460216298)

## ️⃣ A single click / the very first L1 input;

Situation in vacuum: We press 🟢<span class="c-green">L1</span> just once out of idle state. Then

- First, we get a certain amount of 🟢<span class="c-green">Deflect</span> frames (they have immediate 0 startup).

<!-- -->

- Secondly, after those 🟢<span class="c-green">Deflect</span> frames are gone we get some <span class="c-gold">🧱Block</span> frames.

Picture 14. Pressing <span class="c-green">L1</span> just once out of idle state ![[doc-image40.webp|603]]

The amount of 🟢<span class="c-green">Deflect</span>/<span class="c-gold">🧱Block</span> frames depends on the animation we try to deflect from. The data is provided in the following table. Animations were inspected with the help of DSAnimStudio. SpEffect ID for <span style="color:#6aa84f">parry effect</span> is <span class="c-green">105010</span> and for <span class="c-gold">guard effect</span> I’m not exactly sure (but there are multiple ones that are caused by it like <span class="c-green">100274</span> <span class="c-green">100397</span> <span class="c-green">100337</span> <span class="c-green">100368</span> - they are present on all Guard animations).

Table 7. Deflect / block frames data for *a single click deflect input* (no consecutive or spam mechanics involved).

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 5%" />
<col style="width: 4%" />
<col style="width: 6%" />
<col style="width: 4%" />
<col style="width: 8%" />
<col style="width: 6%" />
<col style="width: 43%" />
</colgroup>
<tbody>
<tr>
<td rowspan="2"><span class="c-green"><br />
</span>Animations (a050_XXXXXX)</td>
<td colspan="3">Deflect Frames@30fps</td>
<td colspan="2">Block Frames@30fps</td>
<td rowspan="2">Total<br />
Duration</td>
<td rowspan="2">Notes</td>
</tr>
<tr>
<td>Startup</td>
<td>Active</td>
<td style="--bg:#d9ead3">Duration</td>
<td>Active</td>
<td>Duration</td>
</tr>
<tr>
<td><ul>
<li><p>Idle/Walking (203000)</p></li>
<li><p>Blocking (203002)</p></li>
<li><p>Crouch (203010)</p></li>
</ul></td>
<td>0</td>
<td>6</td>
<td style="--bg:#d9ead3">200 ms</td>
<td>12</td>
<td>400 ms</td>
<td>600 ms</td>
<td></td>
</tr>
<tr>
<td><ul>
<li><p>Running (203001)</p></li>
</ul></td>
<td>0</td>
<td>12</td>
<td style="--bg:#d9ead3">400 ms</td>
<td>16</td>
<td>533 ms</td>
<td>933 ms</td>
<td><ul>
<li><p>The longest!</p></li>
<li><p>you cannot do a 🟢<span class="c-green">Deflect</span> during the dashing animation, it only works while <span style="color:#6aa84f">Wolf</span> is already sprinting</p></li>
</ul></td>
</tr>
<tr>
<td><ul>
<li><p>Mid-Air (203300)</p></li>
<li><p>Mid-Air (203400)</p></li>
</ul></td>
<td>0</td>
<td>6</td>
<td style="--bg:#d9ead3">200 ms</td>
<td>17</td>
<td>566 ms</td>
<td>766 ms</td>
<td><ul>
<li><p>The moment we touch the ground - we lose all deflect frames, all that is left are block frames.</p></li>
<li><p>requires <span class="c-blue">🪣Mid-Air Deflect</span> Skill</p></li>
</ul></td>
</tr>
</tbody>
</table>

There are few more animation categories that have 🟢<span style="color:#6aa84f">Deflect</span> frames such as under-water; being pushed / overwhelmed from high impact attacks. But erm, whatever, these <span style="color:#6aa84f"></span>animations practically do not get used for 🟢<span style="color:#6aa84f">Deflect</span> purposes. Some of them last for 300+ ms though.

## ️⃣ Consecutive (2nd, 3rd, etc) L1 inputs

So, in the previous section we pressed 🟢<span class="c-green">L1</span> once. Three outcomes can happen:

1.  We successfully deflected;

2.  We got a block;

3.  Whiff: No Interaction with enemy at all

Depending on what exactly happens here our next 🟢<span class="c-green">L1</span> input will produce a different amount of 🟢<span class="c-green">Deflect</span> frames.

### ☑️ Case \#1. The first L1 resulted in a successful Deflect

In this case we’re affected by the Jasuga Addition (SpEffect ID <span class="c-green">100285</span>) mechanic. If we press🟢<span class="c-green">L1</span> within 300ms of a successful deflect the following trigger:

- Additive Animation of 1000 ms long

  - Additive in a sense that it “invisibly” plays on top of whatever is going on, but it does not override the existing real animation;

  - PS. It’s a000_299060 animation (in DSAnimStudio it’s 1 frame T-pose though);

- Jasuga Frames: 300 ms of Deflect Frames (9 frames@30fps, more than a default parry!);

However, there are some important issues (or bugs?) with this system to keep in mind.

**TLDR in a simpler way:** the devs tried to make a mechanic where the player is rewarded for successfully 🟢<span class="c-green">Deflecting</span> multiple hits in a row. A prime example: it feels great to be able to 🟢<span class="c-green">Deflect</span> 🪪<span class="c-red">Centipede</span>'s 4+5+1 combo. This mechanic simplifies 🟢<span class="c-green">Deflecting</span> that specific combo so much that a player can just spam 🟢<span class="c-green">L1</span> after getting the timing right for the first hits of each string and be fine 99% of the time. Any consequent 🟢<span class="c-green">Deflects</span> have bigger window.

But there is an oversight / bug with this system. If enemy hits are spaced out too tight then animation responsible for giving extra 🟢<span class="c-green">Deflect</span> frames doesn't properly merge: resulting in any 🟢<span class="c-green">Deflect</span> inputs being ignored. This is why 🪪<span class="c-red">Genichiro</span>’s <span class="c-orange">🖌️Floating Passage</span> is borderline impossible to cleanly 🟢<span class="c-green">Deflect</span>.

PS. I admit, maybe some super-modder will look at this text and say "***you're fucking dumb, this is not how it works***", but hey, this is complex, guys, i'm sorry if I got it wrong - i was looking at .hks, debug and animation and shiet for hours trying to wrap it around.

**More explanations:**

- Each Defect animation resets our Jasuga Frames back to 300ms (but doesn’t reset Additive Animation or Deflect Frames)

- However, while both Jasuga Effect and Additive Animation are active - we cannot input another 🟢<span class="c-green">L1</span> meaning there exist vulnerable frames time-period where we can’t deflect. Instead, the 🟢<span class="c-green">L1</span> input will be queued right after the prohibition and result in a “reverse foot” deflect, which is a proper animation.

These things can lead to a situation where we can’t reset the animation to get more 🟢<span class="c-green">Deflect</span> Frames.

**Example.** Soon after a successful 🟢<span class="c-green">Deflect</span> we input another 🟢<span class="c-green">L1</span> 125ms before the next attack hits us. This results in a successful 2nd 🟢<span class="c-green">Deflect</span> and we have 175ms of 🟢<span class="c-green">Deflect</span> frames left. But the Jasuga addition is now reset back to 300ms. After 🟢<span class="c-green">Deflect</span> frames end in 175ms - we have both Jasuga and “Additive” active meaning we can’t input another 🟢<span class="c-green">L1</span>, which makes us vulnerable for those 125ms leftover frames - we will get a <span class="c-gold">🧱Block</span> if a 3rd attack comes to us during those. The picture for this example:

Picture 15. Jasuga Mechanic demonstration

![[doc-image19.webp|783]]

The conclusion of this section is that after the 2nd successful 🟢<span class="c-green">Deflect</span> we will inevitably have a short amount of time where we can’t 🟢<span class="c-green">Deflect</span>. We need to space out the deflects after the 2nd so they have more than 300 ms between them.

### ✖️ Case \#2. The first L1 resulted in a Block

After suffering a punishment animation determined by <span class="c-plum">💥Impact/Damage Level</span> system and recovering from it - we can deflect just like out of idle - no extra mechanics. But these animations can be quite long.

### ✈️ Case \#3. Whiff: No Interaction with enemy at all

If we press another 🟢<span class="c-green">L1</span> within 500 ms of our initial 🟢<span class="c-green">L1</span> - we get a “spam punishment” where each consequent 🟢<span class="c-green">L1</span> input provides less and less deflect frames. During this time-window <span class="c-lightgreen">Wolf</span> looks like he is trembling.

Table 8. Spam Punishment

<table style="width:100%;">
<colgroup>
<col style="width: 23%" />
<col style="width: 19%" />
<col style="width: 6%" />
<col style="width: 5%" />
<col style="width: 7%" />
<col style="width: 22%" />
<col style="width: 7%" />
<col style="width: 8%" />
</colgroup>
<tbody>
<tr>
<td rowspan="2"></td>
<td rowspan="2"><span class="c-green"><br />
</span>Stage</td>
<td colspan="3">Deflect Frames@30fps</td>
<td rowspan="2">Notes</td>
<td rowspan="2">Block<br />
Duration</td>
<td rowspan="2">Animation (a050_X)</td>
</tr>
<tr>
<td>Startup</td>
<td>Active</td>
<td style="--bg:#b6d7a8">Duration</td>
</tr>
<tr>
<td><strong>A single deflect.</strong></td>
<td>Stage 1 (1st click)</td>
<td>0</td>
<td>X</td>
<td style="--bg:#b6d7a8">X*33 ms</td>
<td>The first deflect from section1️⃣</td>
<td>Y ms</td>
<td>203000</td>
</tr>
<tr>
<td rowspan="3"><strong>Spamming punishment.</strong><br />
if press 🟢<span class="c-green">L1</span> within 500 ms of another 🟢<span class="c-green">L1</span> without successfully deflecting anything.</td>
<td>Stage 2 (2nd click)</td>
<td>0</td>
<td>3</td>
<td style="--bg:#b6d7a8">100 ms</td>
<td></td>
<td>500 ms</td>
<td>203005</td>
</tr>
<tr>
<td>Stage 3 (3rd click)</td>
<td>0</td>
<td>2</td>
<td style="--bg:#b6d7a8">66 ms</td>
<td></td>
<td>533 ms</td>
<td>203006</td>
</tr>
<tr>
<td>Stage 4 (4+ clicks, looping)</td>
<td>0</td>
<td>0</td>
<td style="--bg:#b6d7a8">0 ms</td>
<td>Zero! Never deflecting</td>
<td>600 ms</td>
<td>203007</td>
</tr>
</tbody>
</table>

Guard Effect doesn’t get reduced by spam punishment meaning <span class="c-gold">🧱Block</span> frames still end 600ms (for a default parry) after 🟢<span class="c-green">L1</span> input in all these stages, just like in Pic.14 from section1️⃣. So for example, to adjust that picture for this mechanic - the green Parry effect bar would be reduced, but orange Guard effect bar stays the same.

Bonus knowledge: the <span class="c-red">🧷Posture Damage</span> caused by getting a lucky deflect when we are under spam punishment is also exponentially halved, i.e. 2nd click = ½, 3rd click = ¼ and so on.

**Example** to sum up, if we press 🟢<span class="c-green">L1</span> just once out of Idle - we get 200ms of deflect frames, but if we press it 5 times in a quick succession - we get 200 ms / 100 ms / 66 ms / 0 ms / 0 ms per each. Please, note, after 3rd quick 🟢<span class="c-green">L1</span> input we actually lose the ability to deflect at all.\
If we wait 500 ms after a whiffed 🟢<span class="c-green">L1</span> (where we didn’t manage to deflect) - the spam punishment is reset.

Random fact. <span class="c-blue">🪣Mid-Air Deflects</span> do not get included into this mechanic

## 🙃 Deflect Mechanics Related Tips

<table>
<colgroup>
<col style="width: 31%" />
<col style="width: 68%" />
</colgroup>
<tbody>
<tr>
<td>Tip</td>
<td>Examples / Notes</td>
</tr>
<tr>
<td>You can 🟢<span class="c-green">Deflect</span> two attacks at once, but only if they are <span class="c-plum">💥IL8</span></td>
<td><ul>
<li><p>Phantom Kunai from lady butterfly</p></li>
<li><p>2nd and 3rd arrows in Genchiroi’s 4 arrows combo.</p></li>
<li><p>2nd and 3rd bullets from Saint Isshin’s Glock</p>
<ul>
<li><p>People deflect this with 3 inputs to avoid that Jasuga thing</p></li>
<li><p>We need to input 🟢<span class="c-green">L1</span> on the 2nd bullet as late as possible, then the second deflect will cover both 2nd and 3rd bullets at once.</p></li>
</ul></li>
<li><p>Shurikens from father</p></li>
</ul></td>
</tr>
<tr>
<td>Jasuga mechanic makes the following moves humanly unparryable or require a specific setup (cause normally, we can’t space out deflects to avoid vulnerable frames)</td>
<td><ul>
<li><p>🪪<span class="c-red">Genichiro</span>’s <span class="c-orange">🖌️Floating Passage</span> - last hits have an unreasonably small margin of error of ~35ms</p></li>
<li><p>🪪<span class="c-red">Isshin’s</span> <span class="c-orange">🖌️Open Mind</span> - requires running parry</p></li>
<li><p><span class="c-red">💀Nightjar’s</span> "Continuous Throwing” - requires extremely-extremely specific tech</p></li>
<li></li>
</ul></td>
</tr>
<tr>
<td>The following moves have a high chance to become a Jasuga trap (i.e. with bad spacing)</td>
<td><ul>
<li><p>🪪<span class="c-red">ORin</span> - triple slash</p></li>
<li><p>🪪<span class="c-red">Centipede</span> main combo if we start deflecting from far</p></li>
</ul></td>
</tr>
<tr>
<td>There are also double hitbox memes</td>
<td><ul>
<li><p>🪪<span class="c-red">Drunktards</span>’ Buchikamashi (Forward Lunge) up close - impossible to deflect 2x hits;</p></li>
<li><p><span class="c-red">💀Glaive Monks</span> Rotating Double Hitbox - inconsistent;</p></li>
</ul></td>
</tr>
<tr>
<td>Grapple logic allows some attacks to get their <span class="c-plum">💥IL</span> reduced to <span class="c-plum">💥IL8</span>;</td>
<td><ul>
<li><p>Not sure how exactly to set up a <em>mid-air mid-grapple deflect</em> of a chain of specific attacks 🤔But the mechanic does exist.</p></li>
</ul></td>
</tr>
<tr>
<td><span class="c-gold">🪚Umbrella</span> Notes</td>
<td><ul>
<li><p>400ms of deflect frames (12) on open, 800ms (24) on spin;</p></li>
<li><p>Those frames kick in from frame 0, so there is no timing involved;</p></li>
<li><p><span class="c-gold">🪚Umbrella</span> has its own deflect logic: it basically makes all the hits super small (like <span class="c-plum">💥IL8</span>) so it simplifies a lot of situations and allows for multi-hit blocking/deflecting.</p></li>
</ul></td>
</tr>
<tr>
<td>Annoying sub-case for “Whiff: No Interaction with enemy at all“</td>
<td><p>When the enemy whiffs us instead and we double click 🟢<span class="c-green">L1</span> expecting their 2nd attack. We will get deflect frames reduced due to spam punishment, but we didn’t do anything wrong - the enemy whiffed the attack, not us, which is an unfortunate thing to keep in mind.</p>
<ul>
<li><p>Happens a lot when 🪪<span class="c-red">Owl</span> misses his first shuriken on us.</p></li>
</ul></td>
</tr>
</tbody>
</table>
