# Knit & Yarn Badge

A round PCB badge shaped like a ball of yarn with knitting needles. Six LEDs shine through the board face-down, lighting up the design from behind. Powered by a CR2032 coin cell; the brooch pin doubles as the power switch.

![assembled badge](./images/assembled-lit.jpg)

Designed in KiCad. Three badge variants and one SAO variant are included.

---

## Versions

| Folder | Description |
|--------|-------------|
| `knit_yarn_badge_v1` | First prototype — through-hole battery holder |
| `knit_yarn_badge_v2` | SMD redesign, improved layout |
| `knit_yarn_badge_v3` | Current version — 0805 components, no vias |
| `knit_yarn_SAO` | Simple Add-On variant with 2×2 header |

---

## Bill of Materials (per badge)

| Reference | Component | Package | Qty |
|-----------|-----------|---------|-----|
| D1–D6 | LED (any color) | 0805 | 6 |
| R1–R6 | Resistor | 0805 | 6 |
| BT1 | CR2032 coin cell holder | THT | 1 |
| SW1 | Brooch pin / SPST switch | custom | 1 |

> **Note:** Resistor values depend on your LED choice. For a standard 2V LED with a 3V CR2032 at ~10 mA per LED: R = (3V − 2V) / 10 mA = **100 Ω**.

---

## Ordering

Ready-to-order Gerber zips are in the [`order/`](./order/) folder:

- [`order/knit_yarn_badge_v1.zip`](./order/knit_yarn_badge_v1.zip)
- [`order/knit_yarn_badge_v2.zip`](./order/knit_yarn_badge_v2.zip)
- [`order/knit_yarn_badge_v3.zip`](./order/knit_yarn_badge_v3.zip) ← recommended
- [`order/knit_yarn_SAO.zip`](./order/knit_yarn_SAO.zip)

Upload the zip directly to your PCB fab (JLCPCB, PCBWay, etc.).

---

## Assembly

**In the package**

<img src="./assembly-photos/1-content.jpg" width="600" alt="Kit contents">

PCB · battery holder · CR2032 · 6 resistors · 6 LEDs (single-color + blinky) · brooch pin (catch + needle)

**1. Resistors** – tin one pad, slide the resistor in, solder the other side. Any direction.

<img src="./assembly-videos/1-resistors.webp" width="600" alt="Soldering a resistor">

**2. LEDs** – same way, but **face down**, with the green mark pointing to the closed end of the white box.

<img src="./assembly-videos/2-leds.webp" width="600" alt="Soldering an LED">

| Single-color | Blinky |
|:---:|:---:|
| <img src="./assembly-photos/5-single-color-LED-orientation.jpg" width="290" alt="Single-color LED orientation"> | <img src="./assembly-photos/6-blinky-LED-orientation.jpg" width="290" alt="Blinky LED orientation"> |

**3. Battery holder** – tin one pad, attach the holder, solder the other side.

<img src="./assembly-videos/3-battery-holder.webp" width="600" alt="Soldering the battery holder">

**4. Pin catch** – plenty of solder.

<img src="./assembly-videos/4-pin-catch.webp" width="600" alt="Soldering the pin catch">

**5. Pin needle** – same again. Don't bridge the two pads: the pin is the switch.

<img src="./assembly-videos/5-pin-needle.webp" width="600" alt="Soldering the pin needle">

**6. Light it up** – battery in, **+** facing you. Close the pin to turn it on.

---

## SVG Source Files

The artwork SVGs used to generate the board graphics live in [`svg_source/`](./svg_source/).
