# Knit & Yarn Badge

A round PCB badge shaped like a ball of yarn with knitting needles. Six LEDs shine through the board face-down, lighting up the design from behind. Powered by a CR2032 coin cell; the brooch pin doubles as the power switch.

![assembled badge](./images/assembly.jpeg)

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

Build photos, in order, from [`assembly-photos/`](./assembly-photos/):

1. ![kit contents](./assembly-photos/1-content.jpg)

   **Kit contents** — CR2032 cell, brooch pin (needle + catch), the badge PCB, and the SMD strips: single-color LEDs, RGB "blinky" LEDs, and 6 resistors.

2. ![tinning the pads](./assembly-photos/2-solder-bob.jpg)

   **Tin the pads** — flow a small blob of solder onto each pad before placing components; makes reflowing with the iron much easier.

3. ![first resistor placed](./assembly-photos/3-resistor-added.jpg)

   **Place a resistor** — 0805, no polarity. Tack one end down, then solder the other.

4. ![all resistors placed](./assembly-photos/4-all-resistors-added.jpg)

   **All 6 resistors placed** — solder these first since they're the lowest-profile component.

5. ![single-color LED orientation](./assembly-photos/5-single-color-LED-orientation.jpg)

   **Single-color LEDs** — place **face down** (they shine into the PCB, not away from it). The green mark on the LED points in the direction of current flow; orient the LED so it points toward the white-boxed side of the footprint.

6. ![blinky LED orientation](./assembly-photos/6-blinky-LED-orientation.jpg)

   **RGB "blinky" LEDs** — same face-down placement; the arrow mark on the LED should also point toward the white-edge side of the footprint.

7. ![battery holder soldered](./assembly-photos/7-battery-solder-blob.jpg)

   **Battery holder** — solder the CR2032 holder's tabs to the two large pads; the cell inserts from the back.

8. ![brooch pin catch added](./assembly-photos/8-battery-pin-added.jpg)

   **Brooch pin, part 1** — solder the catch in place.

9. ![brooch pin needle added](./assembly-photos/9-full-pin-added.jpg)

   **Brooch pin, part 2** — thread and solder the needle. Use enough solder on both pads or the tension from clipping it may pop it loose.

---

## SVG Source Files

The artwork SVGs used to generate the board graphics live in [`svg_source/`](./svg_source/).
