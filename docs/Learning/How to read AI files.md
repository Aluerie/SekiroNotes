---
banner: "[[doc-image126.webp]]"
banner_y: 54
---

# 🤖 How to read AI files

> [!tip] 🧠 The bosses' AI, read this way and charted move by move: [Sekiro Boss AI](https://aluerie.github.io/SekiroBossAI/)

## Links and Disclaimers

- [Tutorial on Creating and Changing Enemy AI - by ElaDiDu](https://docs.google.com/document/d/e/2PACX-1vTbygMNnCuicYcs6u0ZVFsKV54YzNb4ZvlZiaTCBFVF5TqXWV7N6axiqR--fieMRMtV-ik1FsKuC7q6/pub) - super useful ;

- <span class="c-linkblue">⬛</span>[ERAiAPI: ERAiAPI](https://eladidu.github.io/readable-ds-lua/index.html) - super useful ;

  - ⚠️⚠️⚠️Ela forgot to mention: we need to install .Net 7.0 for the LuaDecompiler to work

- [Mr.4 Detailed Explanation](https://docs.google.com/document/d/1eIQGiS8rnm_oYmn2PFpYnaRPD-Nf-A4a46FvUQYuIIU/edit?tab=t.0) - an explanation why Mr.4 was banned from [speedrun.com](http://speedrun.com) leaderboard that has some AI reading tips.

## TLDR How

1.  <mark>UXM</mark> - unpack <span class="c-green">**script**</span> folder

2.  Unpack all the <span class="c-green">**script/\<map_id\>.luabnd.dcx**</span> files with <mark>Witchy</mark>

3.  Open the game, open Ela's cheat engine table and SekiroTool;

4.  Open \> Scripts \> Targeted NPC \> target an enemy and note their <span class="c-green">CharacterId</span>

    1.  If the boss AI is reused but "different" and shares the same <span class="c-green">CharacterId</span> then we need to use <mark>Smithbox / DSMapStudio</mark> and look up their NPCParam, then search by their character id. Search <span class="c-green">NpcThinkParam</span> field

5.  But honestly, Ctrl+F first 4 digits in unpacked <span class="c-green">script</span> folder does the job done

6.  Find <span class="c-green">.dec.lua</span> file with above and decompile it with <mark>DSLuaDecompiler</mark>

7.  Open it in VSCode or PyCharm. Lua plugins for some QoL are nice.

8.  If you are interested in inspecting animations - we can use [DSAnimStudio](https://github.com/Meowmaritus/DSAnimStudio).

## Collection of Already Unpacked Scripts

Linking it again

- 💽[Sekiro Shared Stuff](https://drive.google.com/drive/folders/16Ub4GM43u4f_QgOLo6zxpB5kj0QoZZij) @Irene

<!-- -->

- [Aluerie/Sekiro-Decompiled-Boss-Scripts](https://github.com/Aluerie/Sekiro-Decompiled-Boss-Scripts) @Irene

I unpacked these scripts for some bosses, and even left some helpful comments in the files here and there.

I also made a few boss flowcharts (also in that google drive folder)

## Random Info

### Interrupt Types

<table>
<colgroup>
<col style="width: 42%" />
<col style="width: 5%" />
<col style="width: 32%" />
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<td rowspan="15"><p>Smithbox: nothing educational in SpEffect;</p>
<p><img src="assets/doc/doc-image27.webp" width="507" /></p>
<p>They are defined in <span class="c-green">ai_define.lua</span></p>
<p><img src="assets/doc/doc-image171.webp" width="299" /></p>
<p>and these names aren't exactly clear either ;</p></td>
<td>ID</td>
<td>My conclusion</td>
<td>Bosses where it matters</td>
</tr>
<tr>
<td>5021</td>
<td>Sweep</td>
<td>Vilehand</td>
</tr>
<tr>
<td>5023</td>
<td></td>
<td>Vilehand</td>
</tr>
<tr>
<td>5030</td>
<td>Either Mikiri or Stance-break</td>
<td>Roberto</td>
</tr>
<tr>
<td>5031</td>
<td>Either Mikiri or Stance-break</td>
<td>Roberto</td>
</tr>
<tr>
<td>5025</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

### Kengeki SpEffects descriptions

<table>
<colgroup>
<col style="width: 30%" />
<col style="width: 3%" />
<col style="width: 22%" />
<col style="width: 9%" />
<col style="width: 10%" />
<col style="width: 23%" />
</colgroup>
<tbody>
<tr>
<td>Smithbox Screenshot</td>
<td style="--bg:#fff2cc">SpEffect</td>
<td>Event</td>
<td>Enemy's sword happens to be on the (...?) side afterwards</td>
<td>Bosses</td>
<td>Notes / Ideas</td>
</tr>
<tr>
<td rowspan="12"><p><span class="c-green">if kengekiEffect == X</span></p>
<p><img src="assets/doc/doc-image4.webp" width="716" /><span class="c-green"><br />
</span><br />
Nothing informative, ehm;</p></td>
<td style="--bg:#fff2cc">200200</td>
<td>Player deflects an attack</td>
<td>Right</td>
<td></td>
<td></td>
</tr>
<tr>
<td style="--bg:#fff2cc">200201</td>
<td>Player deflects an attack</td>
<td>Left</td>
<td></td>
<td></td>
</tr>
<tr>
<td style="--bg:#d9ead3">200205</td>
<td>(???) Enemy blocks an attack from another enemy?</td>
<td></td>
<td>Vilehand, Snake Eyes</td>
<td style="--bg:#fff2cc"></td>
</tr>
<tr>
<td style="--bg:#d9ead3">200206</td>
<td>(???) Enemy blocks an attack from another enemy?</td>
<td></td>
<td>Vilehand, Snake Eyes</td>
<td style="--bg:#fff2cc"></td>
</tr>
<tr>
<td style="--bg:#d0e0e3">200210</td>
<td>Enemy deflects the Player</td>
<td>Left</td>
<td></td>
<td></td>
</tr>
<tr>
<td style="--bg:#d0e0e3">200211</td>
<td>Enemy deflects the Player</td>
<td>Right</td>
<td></td>
<td></td>
</tr>
<tr>
<td style="--bg:#cfe2f3">200215</td>
<td>Enemy blocks the Player</td>
<td>Left</td>
<td></td>
<td></td>
</tr>
<tr>
<td style="--bg:#cfe2f3">200216</td>
<td>Enemy blocks the Player</td>
<td>Right</td>
<td></td>
<td></td>
</tr>
<tr>
<td style="--bg:#ead1dc">200225</td>
<td>Enemy staggers (from Stance Mechanic, i.e. 200 poise Juzou)</td>
<td></td>
<td>Juzou</td>
<td></td>
</tr>
<tr>
<td style="--bg:#c9daf8">200227</td>
<td>???</td>
<td></td>
<td>Vilehand</td>
<td></td>
</tr>
<tr>
<td style="--bg:#c9daf8">200228</td>
<td>???</td>
<td></td>
<td>Vilehand</td>
<td></td>
</tr>
<tr>
<td style="--bg:#ea9999">Rejected ideas</td>
<td><ul>
<li><p>Boss tanks</p></li>
<li><p>Player tanks</p></li>
<li><p>Player blocks</p></li>
</ul></td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

### More SpEffects

- 109900 - player is sprinting

- 110040 110041 - player is swimming

Actually, Ctrl F in Smithbox gives solid results for what is what.

### Regions

![[doc-image100.webp|351]]

### Some terminology

- Kankyaku - duo / gank fight mechanic: "passive audience" or simply "observer" as they generally do nothing, not even ready to attack.

- <mark>Torimaki</mark> - duo / gank fight mechanic "active bodyguards" or simply "circler" as they generally do nothing but circle around while being ready to attack.

  - This is probably better explained with Nightreign / Elden Ring boss AI as those games have GAZILLION more of these.

  - Example. In Everdark Balancers fight each player is "assigned" one <mark>Attacker</mark>; while all other balancers play a role of a <mark>"Circler"</mark> which means they spam their garbage ranged spear lines to "protect / bodyguard" the <mark>Attacker</mark> if the player engages on <mark>Attacker</mark>. If a player decides to engage on <mark>"Circler"</mark> then they become <mark>"Provoked Circler"</mark> (Unique Flag) which means the player just got themselves into trouble because they now have two balancers on their ass. There are some role-changing conditions too, i.e. <mark>Attackers</mark> can swap roles with <mark>Circlers</mark>. Unfortunately, none of ED Balancers ever take the role of "Observer" and stay truly passive. In non-everdark fight it's also true which means the player can always get fucked by somebody of them teleporting behind them.

- Kengeki - counterattack, i.e. when player deflects - the boss will try to counterattack the player with some Kengeki Act

![[doc-image6.webp|612]]
