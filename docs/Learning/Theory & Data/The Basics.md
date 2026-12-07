---
banner: "[[doc-image212.webp]]"
banner_y: 24
---

# 🅱️ The Basics

Sekiro is mostly a combat-oriented game with a standard rule where a player is meant to kill enemies before they kill him. There are a few core mechanics to it. This doc mostly assumes that the reader knows some game mechanics but we will still try to go somewhat as in-depth and somewhat axiomatic.

## 🔪 Attacker / 🛡️Defender Flow

Sekiro fights are often described or interpreted as a turn-based game where an <span style="color:#ea9999">🔪Attacker</span> has its turn of moves until 🛡️<span style="color:#6d9eeb">Defender</span> 🟢<span class="c-green">Deflects.</span> Then roles switch between two sides.

- We will be calling a turn by <span class="c-lightgreen">Wolf</span> (a player's character) as "<span style="color:#ea9999">🔪</span><span class="c-lightgreen">move</span>" <span class="c-lightgreen"></span>(includes everything that is capable of hurting our <span class="c-red">enemies</span>: 🟢<span class="c-green">R1</span>, <span class="c-gold">🪚Prosthetic Tools</span>, <span class="c-darkred">⚔️Combat Arts</span>, etc.)

- To differentiate we will be calling a turn by <span class="c-red">enemies</span> as an "<span style="color:#ea9999">🔪</span><span class="c-red">act</span>".

- If side doesn't matter then saying "<span style="color:#ea9999">🔪Attack</span>" will suffice.

PS. Immediate warning that the game doesn't always follow this "rule". Some enemies don't even 🟢<span class="c-green">deflect</span>. But it's a nice basic abstraction that combat has two momentary sides: <span style="color:#ea9999">🔪Attacker</span> and🛡️<span style="color:#6d9eeb">Defender</span>.

PPS. (IDK where else to put) In this doc when I say “from the right / left” I always mean our screen as in <span class="c-lightgreen">Wolf</span>’s perspective (unless stated otherwise, of course).

## 🔪 Attack Attributes

A situation: <span class="c-lightgreen">Wolf</span> hits an <span class="c-red">enemy</span> just once. Even this simple example of an <span style="color:#ea9999">🔪attack</span> already has a lot of things going on. Any <span style="color:#ea9999">🔪Attack</span> in the game (whether it's coming from <span class="c-lightgreen">Wolf</span> or <span class="c-red">enemies</span>) have the following attributes attached to it:

1.  <span class="c-pink">❤️‍Health Damage</span>

2.  <span class="c-red">🧷Posture Damage</span>

3.  <span class="c-royal">🤩Stance Damage</span>

4.  <span class="c-plum">💥Impact Level</span>

5.  <span style="color:#351c75">✒️Motion Value</span>

6.  <span class="c-red">🧷Posture Damage</span> back to <span style="color:#ea9999">🔪Attacker</span> <span class="c-red"></span>if 🛡️<span style="color:#6d9eeb">Defender</span> 🟢<span class="c-green">Deflected</span>

7.  🫸Knockback distance

8.  ⭕Status Effects build up

9.  🌀Damage Type

All of these need a closer look. So let's do it one by one.
