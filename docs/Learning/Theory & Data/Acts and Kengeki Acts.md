---
banner: "[[doc-image212.webp]]"
banner_y: 24
---

# 💃 Acts and Kengeki Acts

Knowing mechanics related to <span class="c-orange">🖌️Acts</span> and <span class="c-orange">🖌️Kengeki Acts</span> is crucial to understanding the flow of the fights in Sekiro. Enemy moves from their moveset can be categorized into those two categories:

<table>
<colgroup>
<col style="width: 22%" />
<col style="width: 77%" />
</colgroup>
<tbody>
<tr>
<td><p><span class="c-orange">🖌️Acts</span></p>
<p>(we will write<span class="c-orange">🖌️A5</span> to write <span class="c-orange">🖌️Act 5</span>)</p></td>
<td><p>An attack an enemy performs. Enemies choose an<span class="c-orange">🖌️Act</span>.</p>
<ul>
<li><p>out of idle</p></li>
<li><p>when player tanks or blocks</p></li>
</ul>
<p>An <span class="c-orange">🖌️Act</span> can consist of multiple parts (i.e. multiple swings back to back) that they will perform unless interrupted, we will call it "<span class="c-orange">🖌️Combo Act</span>"</p></td>
</tr>
<tr>
<td><p><span class="c-magenta">🎇Kengeki Acts</span></p>
<p>(we will write<span class="c-magenta">🎇K5</span> to write <span class="c-magenta">🎇Kengeki Act 5</span>)</p></td>
<td><p>An attack the <span class="c-red">enemy</span> may perform right after responding to the player's action (i.e. 🟢<span class="c-green">Attacking</span> or 🟢<span class="c-green">Deflecting</span> the boss) and not being locked into a <span class="c-orange">🖌️Combo Act</span> themselves.</p>
<p>It seems they perform <span class="c-magenta">🎇Kengeki Acts</span> <em><strong>after</strong></em> ("after" is a key word here as <span class="c-magenta">🎇Kengeki Acts</span> are exclusively meant to be follow ups)</p>
<ul>
<li><p>(not all bosses, also not confirmed) after tanking a hit unless it flinches them</p></li>
<li><p>after blocking a hit</p></li>
<li><p>after deflecting</p></li>
<li><p>after player 🟢<span class="c-green">Deflects</span> them</p></li>
</ul>
<p>So if we summarise the points above - bosses perform <span class="c-magenta">🎇Kengeki Acts</span> after player tries to 🟢<span class="c-green">Attack</span> them or 🟢<span class="c-green">Deflects</span> them. Deflections can be considered as a way to 🟢<span class="c-green">Attack</span> the boss. So for easier understanding <span class="c-magenta">🎇Kengeki Acts</span> can be interpreted as the bosses trying to "counter attack" in response to our attacks.</p>
<p>They do not perform <span class="c-magenta">🎇Kengeki Acts</span>.</p>
<ul>
<li><p>when player tanks or blocks</p></li>
<li><p>when they are locked into some combo act of many hits</p></li>
<li><p>out of idle</p></li>
<li><p>out of being staggered / flinched (unless these animations are coded to insert an miniscule idle state, i.e. 🪪<span class="c-red">Juzou</span> either does two-handed swipe from left to right which is a <span class="c-magenta">🎇Kengeki Act</span> or switches to idle <span class="c-orange">🖌️Acts</span>)</p></li>
</ul>
<p>Some bosses, i.e. 🪪<span class="c-red">Ape</span> don't have any <span class="c-magenta">🎇Kengeki Acts</span>: they just spam their <span class="c-orange">🖌️Acts</span> onto the player (based on position): it doesn't matter if <span class="c-lightgreen">Wolf</span> 🟢<span class="c-green">Deflects</span> it.</p></td>
</tr>
</tbody>
</table>

- I advice the reader to play around with forcing<span class="c-orange">🖌️Acts</span> and <span class="c-magenta">🎇Kengeki Acts</span> in practice tools. It can open your eyes on how the boss actually functions. It's mindblowing, sometimes.

## Kengeki Loops

There is a phenomenon - let's call it "Kengeki Loops". From the table above, we can see that the enemies perform <span class="c-magenta">🎇Kengeki Acts</span> "after player 🟢<span class="c-green">Deflects</span> them", but what if player 🟢<span class="c-green">Deflects</span> that incoming <span class="c-magenta">🎇Kengeki Act A</span> <span class="c-orange"></span>? Yes, the boss will perform another <span class="c-magenta">🎇Kengeki Act (let's say 🎇Kengeki Act B)</span>. We can see the flow of the battle becomes:

<table>
<colgroup>
<col style="width: 38%" />
<col style="width: 61%" />
</colgroup>
<tbody>
<tr>
<td><img src="assets/doc/doc-image59.webp" width="207" /></td>
<td><ol type="1">
<li><p>🪪<span class="c-red">Boss</span> is idle: they come at <span style="color:#6aa84f">Wolf</span> and perform an <span class="c-orange">🖌️Act</span></p></li>
<li><p><span style="color:#6aa84f">Wolf</span> 🟢<span class="c-green">Deflects</span></p></li>
<li><p>🪪<span class="c-red">Boss</span> performs <span class="c-magenta">🎇Kengeki Act</span></p></li>
<li><p><span style="color:#6aa84f">Wolf</span> 🟢<span class="c-green">Deflects</span></p></li>
</ol>
<p>Now steps 3-4 become looped until the 🪪<span class="c-red">Boss</span> breaks out of it (e.g. with a retreating <span class="c-magenta">🎇Kengeki Act</span>) or <span style="color:#6aa84f">Wolf</span> fails to 🟢<span class="c-green">Deflects.</span></p></td>
</tr>
</tbody>
</table>

When people say that the combat "clicks" for them - they generally mean exactly this: a constant 🟢<span class="c-green">Deflect</span>-🟢<span class="c-green">Counterattack</span>-🟢<span class="c-green">Deflect</span> loop. Generally, <span class="c-magenta">🎇Kengeki Acts</span> are made to be easier to 🟢<span class="c-green">Deflect</span> because they supposed to "flow", very often it's just a single swing.

Also, notice how it means that during steps 3-4 we don't see any <span class="c-orange">🖌️Acts</span>? Meaning <span class="c-magenta">🎇Kengeki Loops</span> make it so we don't see half of the boss moveset - we just never see their<span class="c-orange">🖌️Acts</span>. In some way, it's a reward for successfully 🟢<span class="c-green">Deflecting</span>. However, don't take this as a rule - as it was noted some bosses have ways to get out of <span class="c-magenta">🎇Kengeki Loops</span> (i.e. retreating), some bosses even have special <span class="c-magenta">🎇Kengeki Acts</span> that force them to Idle➡️choose <span class="c-orange">🖌️Act</span>.

The loops can be modified or adjusted for certain bosses, i.e. people do 1-1 loops for 🪪<span class="c-red">Lone Shadows</span>: 🟢<span class="c-green">RR1</span> in a place of step 4 (people also change steps 1-2 to force their block)
