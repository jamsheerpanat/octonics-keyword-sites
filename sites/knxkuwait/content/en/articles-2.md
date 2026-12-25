---
slug: knx-line-per-floor-topology
type: article
order: 6
featured: true
category: Design & installation
title: "Why a separate KNX line per floor matters: topology, bus load and reliability"
description: The single biggest difference between a professional KNX installation and a cheap one is invisible — the bus topology. Here is what lines, areas, couplers and bus load mean, and why one line per floor is the right design for a Kuwaiti villa.
keywords: [KNX topology, KNX line coupler, KNX bus load, KNX line per floor, KNX power supply, KNX design rules]
date: 2026-12-25
faq:
  - q: How many devices can one KNX line carry?
    a: A line segment supports up to 64 bus devices; with repeaters a line can reach 256. In practice a well-designed line is loaded to roughly 60–70% of the power supply's capacity so there is headroom for future additions.
  - q: Does a line per floor cost a lot more?
    a: No. Each extra line needs a power supply and a line coupler — a small fraction of a villa budget. It is one of the cheapest reliability upgrades in the whole project.
  - q: What happens if one line fails?
    a: Only that line is affected; the other floors keep working. On a single-line design, one short circuit or failed power supply takes the entire house down.
---

If you remember one technical thing from this website, make it this: **ask for the topology drawing**. Keypads and apps are what you see, but the arrangement of lines, couplers and power supplies is what decides whether the system is still reliable in ten years.

## The KNX topology rules, briefly

KNX twisted-pair systems are organised hierarchically:

- A **line** is one bus segment with its own power supply. It can hold up to 64 devices (256 with repeaters), with a maximum cable length of 1,000 m per segment, 350 m between a device and its power supply, and 700 m between any two devices.
- Up to 15 lines connect to a **main line** through **line couplers**, forming an **area**.
- Up to 15 areas connect through area couplers to a **backbone**.

A villa rarely needs more than one area, but it almost always needs more than one line. Each line coupler also acts as a filter: traffic that only concerns the ground floor stays on the ground-floor line instead of flooding the whole system.

## What "bus load" means and why it matters

Every device draws a small current from the bus — typically 5 to 12 mA, more for touch panels and some sensors. A standard 640 mA power supply can therefore power perhaps 50–60 typical devices with a safety margin. Add the cable losses over long runs, the higher temperatures in Kuwaiti cabinets, and the devices you will add in five years, and a line that was "fine" at handover becomes marginal.

Symptoms of an overloaded or badly balanced line:

- Keypads that occasionally do not respond or respond twice.
- Devices that reset when a large scene is triggered.
- Random telegrams lost; schedules that sometimes fail.
- Difficulty programming devices at the far end of the cable.

These are the faults clients describe as "the system is unstable", and they are almost never the fault of the KNX standard.

## Why one line per floor is the right default in Kuwait

<div class="cols" markdown="1">
<div markdown="1">
#### Load balancing
Villas here are large; a three-floor house with 150–250 bus devices simply cannot sit on one line. Splitting by floor divides the load naturally and keeps each power supply comfortably within range.
</div>
<div markdown="1">
#### Cable length
Bus cable runs from a single central cabinet to the far corner of a basement majlis and the roof terrace quickly approach the limits. A cabinet per floor keeps runs short.
</div>
<div markdown="1">
#### Fault isolation
A damaged cable in a renovation on the first floor, or a failed power supply, affects one floor — not the whole family's AC on a July night.
</div>
<div markdown="1">
#### Future changes
Adding a new room, an annex or a diwaniya extension means extending one line or adding a new one, not re-engineering the whole system.
</div>
</div>

## What a good topology drawing shows

Ask any bidder for a one-page diagram with:

1. The main line, its power supply and the IP interface/router.
2. One line per floor (or per large area), each with its own power supply and line coupler.
3. The number of devices and the calculated current per line, with headroom.
4. Surge protection points on the bus and the mains (see [protecting KNX in Kuwait](/knx-surge-protection-kuwait/)).
5. Cabinet locations and the cable routes between them.

If a company cannot produce this, they have not designed anything yet — they have made a shopping list.

<div class="note" markdown="1">
**Why do some integrators skip it?** A single-line design saves a few hundred dinars in couplers and power supplies and makes the quotation look leaner. Owners rarely know to ask. The cost shows up later as service calls and "unstable" systems. Octonics Innovations, which publishes this site, treats a separate line per floor, surge protection and documented load balancing as standard on every project — you can read how it approaches [KNX integration](https://octonics.com/automation/knx-integrator-kuwait/) — but the point of this guide is that you should demand it from **any** integrator.
</div>

## Main line, IP and the app

The main line usually carries the line couplers, a KNX/IP router or interface (for programming and the phone app) and any central logic or visualisation server. Keep it lightly loaded; it is the backbone. For remote access, the IP device sits behind your router with a secure connection (KNX IP Secure or a VPN), never with a port simply opened to the internet. More on that in [living with KNX: maintenance and security](/knx-maintenance-and-upgrades/).

## Checklist to hand to your contractor

<ul class="checklist">
<li>One bus cable loop per floor, terminating in that floor's cabinet; no cross-floor daisy chains.</li>
<li>Bus cable kept away from mains cable runs where possible, and never in the same conduit as high-current loads.</li>
<li>Spare bus cable to every room — a loop in the ceiling costs almost nothing today and saves opening walls later.</li>
<li>Cabinets sized with 30% spare DIN rail space.</li>
<li>Labelled cable ends at both sides before the walls are closed.</li>
</ul>

Topology is step one of a reliable system. Step two is protecting it from the Kuwaiti environment — read on in [surge, heat and power quality](/knx-surge-protection-kuwait/).

---8<---
---
slug: knx-surge-protection-kuwait
type: article
order: 7
category: Design & installation
title: "Protecting a KNX installation in Kuwait: surges, heat, dust and power quality"
description: Kuwait's climate and grid are hard on electronics. What surge protection, cabinet design and power arrangements a KNX system needs here, and what to ask your integrator.
keywords: [KNX surge protection, KNX Kuwait heat, electrical cabinet Kuwait, power surge smart home, KNX reliability]
date: 2026-12-25
faq:
  - q: Does KNX need a UPS?
    a: Not for the bus itself in most villas, but a small UPS for the KNX power supplies, IP router and visualisation server keeps schedules, logic and the app alive through short outages and protects against repeated hard restarts.
  - q: Can the bus be damaged by lightning or grid surges?
    a: Yes. Surges arrive through the mains into the actuators and power supplies, and can couple onto long bus runs. Properly coordinated surge protective devices on the mains distribution board and on the bus line reduce this risk considerably.
  - q: Where is the worst place for a KNX cabinet?
    a: An unventilated roof room, an outdoor enclosure in the sun, or next to a water heater. Cabinet air temperatures above the devices' rating shorten their life dramatically.
---

Most KNX devices are designed in Central Europe for ambient temperatures of up to 45 °C and a clean grid. Kuwait offers 50 °C summers, dusty air, and voltage that does not always stay where it should. A professional installation here takes four extra precautions.

## 1. Surge protection, in layers

Surges come from grid switching, generator transfers, nearby lightning and large motors starting. They enter through the mains, not the bus, and the actuators and power supplies are the first victims.

- **Type 1/2 surge protective device (SPD)** at the main distribution board — this is the electrical contractor's job, but confirm it exists.
- **Type 2 or 3 SPD in each KNX cabinet**, on the supply to the KNX power supplies and sensitive loads.
- **Bus-line surge arresters** on long bus runs and on any bus cable that goes outdoors (weather station, gate keypad, garden sensors).
- Proper **earthing** of cabinets and the bus cable shield at one end only.

Ask your integrator to show these on the single-line diagram. If the answer is "the main board has protection", that is one layer out of three.

## 2. Heat management

Device life halves, roughly, for every 10 °C above the rated temperature. Inside a closed cabinet in a Kuwaiti summer, air temperature can run 10–15 °C above the room.

- Cabinets in **air-conditioned interior spaces**, never on the roof or in an exterior wall exposed to sun.
- **Ventilated enclosures** with filtered vents, or fans with a thermostat where the device density is high.
- **Spacing**: do not pack dimmers edge to edge; they generate heat under load. Leave the gaps the manufacturer specifies.
- **Derating**: run dimming channels below their maximum rated load.

## 3. Dust and construction debris

Kuwaiti dust is fine and conductive enough to matter. Keep cabinets closed during construction, install devices as late as possible, and specify IP-rated enclosures where cabinets are in garages or service yards. Use filtered vents rather than open louvres.

## 4. Power quality and backup

- A small **UPS** for the KNX power supplies, the IP router/interface and any visualisation or logic server. The actuators switch nothing during a blackout anyway, but the brain stays awake, time stays correct, and devices avoid repeated hard power cycles when the grid flickers.
- If the house has a **generator**, ensure the transfer sequence does not surge the cabinets, and that the KNX supplies are on the generator-backed circuit.
- A **dedicated circuit breaker** per KNX cabinet, clearly labelled, so nobody switches off the automation while resetting a tripped breaker.

## 5. Choose devices built for it

Look at the rated ambient temperature on the datasheet. Quality German, Swiss and Austrian system devices are typically rated to 45 °C ambient, some to 55 °C; combine them with the cabinet measures above. Octonics Innovations, which publishes this guide, builds its cabinets around theben (Germany) system components and specifies surge protection as standard — its [KNX integration page](https://octonics.com/automation/knx-integrator-kuwait/) describes that approach — but any reputable brand will serve you well if the cabinet is designed correctly.

## What to ask on your project

<ul class="checklist">
<li>Where are the SPDs — main board, each KNX cabinet, bus lines to outdoor devices?</li>
<li>Where exactly are the cabinets and what is the expected air temperature inside them in August?</li>
<li>Is there a UPS for the power supplies and the IP/visualisation devices?</li>
<li>Are dimmers derated and spaced?</li>
<li>Is the bus shield earthed at one end only?</li>
</ul>

Protection is cheap compared with replacing a cabinet of actuators after one bad summer storm. Together with a [line per floor](/knx-line-per-floor-topology/), it is the foundation of a system that is simply never talked about — because it just works.

---8<---
---
slug: knx-lighting-dali
type: article
order: 8
category: Design & installation
title: "KNX lighting control: switching, dimming and DALI explained"
description: How lighting is controlled in a KNX home — switching, phase dimming, 0-10 V, DALI and tunable white — and how to decide which method each room needs.
keywords: [KNX lighting control, KNX DALI gateway, DALI lighting Kuwait, dimming LED KNX, tunable white, smart lighting villa]
date: 2026-12-25
faq:
  - q: What is DALI?
    a: DALI (Digital Addressable Lighting Interface) is a separate standard for controlling luminaire drivers digitally. A KNX–DALI gateway lets a KNX system address up to 64 drivers per DALI line individually or in groups, with smooth dimming and fault reporting.
  - q: Why do my LED lights flicker when dimmed?
    a: Usually a mismatch between the dimmer type and the LED driver (for example a leading-edge dimmer on a trailing-edge driver), or a load below the dimmer's minimum. DALI avoids this entirely by telling the driver the level digitally.
  - q: Is tunable white worth it?
    a: In bedrooms, living areas and a majlis used at all hours, many owners find warm light in the evening and cooler light by day genuinely improves comfort. It costs more per luminaire, so use it selectively.
---

Lighting is where a KNX system is most visible, and where the design choices — switch, dim, DALI, tunable white — have the biggest effect on both comfort and budget. This guide explains the methods, their costs, and a simple way to allocate them room by room.

## Four ways KNX controls a light

| Method | How it works | Best for | Cost per circuit |
|---|---|---|---|
| **Switching** | A relay in a switch actuator turns the circuit on/off | Task lighting, stores, service areas, outdoor | Lowest |
| **Phase dimming** | A dimming actuator chops the mains waveform (leading or trailing edge) | Small numbers of dimmable LED/halogen circuits | Medium–high |
| **0–10 V / 1–10 V** | An analogue control signal to a compatible driver | Older driver types, some linear fixtures | Medium |
| **DALI** | A digital bus to each driver through a KNX–DALI gateway; each driver addressable | Many dimmed circuits, cove/linear LED, tunable white, large majlis | Medium per circuit, low above ~40 circuits |

## Why DALI dominates in premium villas

Phase dimmers are fine for a handful of circuits, but LED drivers are picky: minimum loads, compatibility lists, flicker at low levels. Above a few dozen dimmed circuits, a **KNX–DALI gateway** becomes both cheaper and better:

- Each driver gets a digital level command, so **dimming is smooth down to 1%** with no flicker.
- Grouping and scenes are configured in software; you can regroup a ceiling without rewiring.
- The gateway reports **lamp and driver failures** to the panel — useful for coves you cannot see into.
- **Tunable white** (DALI DT8) adjusts colour temperature from one channel.
- Wiring is simpler: a DALI pair runs around the ceiling instead of a separate mains circuit per group to the cabinet.

The trade-off: DALI drivers cost more than standard ones, and the lighting supplier and the integrator must coordinate the driver specification before fixtures are ordered. That coordination step is where projects go wrong — insist on a driver schedule signed by both.

## Allocating methods room by room

- **Majlis, diwaniya, living, dining, master bedroom:** DALI, with 4–8 groups per room (cove, downlights, wall washers, feature, table).
- **Other bedrooms:** phase dimming or DALI depending on circuit count; tunable white optional.
- **Kitchen:** switched task lighting plus one dimmed ambient group.
- **Bathrooms:** switched, with presence-based night level (which requires a dimmable circuit — so often one DALI group).
- **Corridors, stairs:** dimmable (for night paths), presence-controlled.
- **Service areas, garages, stores:** switched, presence-controlled.
- **Façade and garden:** switched on an astronomical schedule; feature uplights dimmable if desired.

## Presence and daylight

Two functions pay for themselves quickly:

1. **Presence detection** in any room nobody "owns" — corridors, bathrooms, stores, staff areas, staircases. Lights that switch themselves off are the single most reliable energy saving in a villa with staff and children.
2. **Daylight-dependent control** near large glazed areas: the detector measures brightness and holds a constant level, dimming artificial light as the sun comes in.

## Scenes that actually get used

Keep scene names short and few: *Guests, Dinner, TV, Relax, Clean, Off*. Put the same scenes on every keypad in the room, in the same order. Assign the "all off" to a long press of the top button so nobody has to think. Plan a tuning visit after move-in — the perfect levels are found by living there, not on paper.

## Common lighting mistakes in KNX projects

<ul class="checklist">
<li>Buying luminaires before the dimming method is decided.</li>
<li>Mixing driver types on one dimmer channel.</li>
<li>Dimming everything, including places that only need on/off.</li>
<li>No neutral at the keypad box when a mains-powered device was planned there.</li>
<li>Overloading DALI lines (64 addresses per line is a hard limit; design for 50).</li>
<li>No lamp-failure reporting on coves.</li>
</ul>

Octonics Innovations publishes this guide and offers [smart lighting control](https://octonics.com/automation/smart-lighting-control-kuwait/) and [DALI lighting control](https://octonics.com/automation/dali-lighting-control-kuwait/) as part of its KNX projects in Kuwait. Whoever you work with, get the driver schedule agreed before anything is ordered — it is the step that saves the most grief.

---8<---
---
slug: knx-hvac-ac-control-kuwait
type: article
order: 9
featured: true
category: Design & installation
title: "KNX and air-conditioning in Kuwait: how to control split, VRF and chilled-water systems"
description: AC is most of a Kuwaiti electricity bill, and the part of a smart home with the best payback. How KNX controls each type of AC system, what hardware is needed, and the strategies that save energy without sacrificing comfort.
keywords: [KNX AC control, KNX VRF gateway, KNX fan coil actuator, smart thermostat Kuwait, HVAC automation Kuwait, air conditioning control villa]
date: 2026-12-25
faq:
  - q: Can KNX control my existing split units?
    a: Through an infrared emitter module it can send the same commands as the remote, which works for schedules and basic setpoints. It cannot read the unit's real status. For a new villa, a VRF system with a certified KNX gateway or fan-coil units with proper actuators is far better.
  - q: How much energy can AC control save?
    a: Published studies and field results typically show 15–30% on cooling energy from schedules, occupancy setback and preventing simultaneous heating/cooling or windows-open operation. Actual savings depend on how the house was run before.
  - q: Do I still need the AC manufacturer's thermostats?
    a: With fan-coil actuators and KNX room controllers, usually not. With VRF gateways, the manufacturer's wired controllers can remain as a backup or be removed depending on the brand.
---

In most Kuwaiti villas, air-conditioning accounts for 60–70% of electricity use. It is also the system that most people run badly: units left on in empty rooms, setpoints at 18 °C, staff areas cooled around the clock. A KNX system that controls AC properly is the most valuable part of the installation. Here is how it is done for each type of system.

## First: what kind of AC does the house have?

<div class="cols" markdown="1">
<div markdown="1">
#### Split / ducted split units
Each room or zone has its own indoor and outdoor unit and an infrared remote. Common in older villas and smaller homes.
</div>
<div markdown="1">
#### VRF / VRV
One or a few large outdoor units serve many indoor units through refrigerant piping, with a central controller. The standard for new villas and buildings.
</div>
<div markdown="1">
#### Chilled water / fan-coil units (FCU)
A chiller produces cold water; fan-coil units in each room have a valve and a fan. Common in large villas, palaces and commercial buildings.
</div>
<div markdown="1">
#### Package / rooftop units
Large ducted units serving several rooms through dampers. Zoning is done with motorised dampers.
</div>
</div>

## How KNX controls each type

| System | KNX method | What you get | Notes |
|---|---|---|---|
| Split units | IR emitter module per unit, sending remote codes | Setpoint, mode, on/off, schedules | One-way; no feedback. Fine for retrofit, weak for new builds |
| Split units (some brands) | Manufacturer wired interface or small gateway | Two-way control with status | Brand-dependent; ask for the model |
| VRF (Daikin, Mitsubishi, LG, Samsung, Toshiba, Gree, Midea…) | Certified KNX–VRF gateway connected to the VRF bus | Full two-way control of every indoor unit: setpoint, mode, fan, errors | The professional solution; gateways typically handle 16–64 indoor units each |
| Fan-coil units | KNX fan-coil actuator per FCU (valve + 3-speed or 0–10 V fan) + room temperature sensor | Complete control with PI regulation and valve protection | KNX replaces the thermostat entirely |
| Package units + dampers | Switch actuators for compressor/fan, actuators for dampers, sensors per zone | Zoned control | Requires coordination with the AC contractor |

## The temperature sensor is the weak point

Whatever the method, control is only as good as the room measurement. Good practice:

- A temperature sensor in each zone at 1.5 m height, away from sun, supply air and doors. Most KNX keypads and presence detectors include one, so it rarely costs extra.
- Avoid relying on the indoor unit's return-air sensor; it reads the ceiling, not the people.
- In large rooms (majlis), average two sensors.

## Energy strategies that work here

1. **Schedules per zone** — bedrooms cool in the evening, majlis only when used, staff areas on a defined timetable.
2. **Occupancy setback** — if a presence detector sees nothing for 30 minutes, raise the setpoint by 2–3 °C; return on presence. Nobody notices, the bill does.
3. **"Away" and "Holiday" modes** from the entrance keypad and the app — a single press sets the whole house to 27–28 °C and restores comfort an hour before return.
4. **Window and door contacts** — if a balcony door is open for more than two minutes, the zone's AC pauses.
5. **Setpoint limits** — allow guests and staff to adjust within 21–25 °C, not 16 °C.
6. **Pre-cooling by schedule** instead of leaving units running "just in case".
7. **Monitoring** — the visualisation shows every zone's setpoint and status; you can finally see which rooms are cooled for no one.

<div class="tip" markdown="1">
**Where the payback comes from:** in a villa that previously ran AC manually, strategies 1–3 alone typically return a double-digit percentage of the cooling bill. Lighting savings are small by comparison. If budget forces a choice, automate the AC first.
</div>

## Coordination with the AC contractor

The AC scope and the KNX scope overlap, and gaps between them cause delays. Before the AC system is ordered:

- Confirm the VRF brand and that a **certified KNX gateway** exists for that generation of controller.
- Decide whether the manufacturer's wired remotes stay or go.
- For FCU systems, agree on valve type (on/off or modulating) and fan speed control (3-speed or 0–10 V).
- Agree who supplies and wires the room sensors and who commissions the interlocks.

## Beyond the villa

The same principles apply to offices, clinics and hotels, where KNX controls AC per room with occupancy, booking and door-card logic. See Octonics' pages on [building automation](https://octonics.com/automation/building-automation-kuwait/) and [guest room management](https://octonics.com/automation/guest-room-management-system-kuwait/) if you are planning a commercial project. For a villa, start by giving your integrator the AC drawings — a good one will design the control strategy before quoting the devices.

---8<---
---
slug: knx-curtains-shutters
type: article
order: 10
category: Design & installation
title: "Curtains, blinds and shutters with KNX: motors, control and sun protection"
description: How motorised curtains, roller blinds, venetian blinds and external shutters integrate with KNX, which motor types to choose, and how to use a weather station for automatic shading in Kuwait's sun.
keywords: [KNX curtains, motorised curtains Kuwait, KNX blind actuator, smart blinds Kuwait, shading automation, KNX weather station]
date: 2026-12-25
faq:
  - q: Which curtain motors work with KNX?
    a: Any 230 V motor with separate up/down (open/close) lines works with a standard KNX blind actuator. Motors with a built-in KNX interface, or low-voltage motors with a dedicated controller, are also available. Avoid motors that only accept RF or a proprietary app.
  - q: Can I still move the curtain by hand?
    a: Most quality curtain motors have a "touch to start" feature; a gentle pull triggers the motor. Blinds and shutters are normally motor-only.
  - q: Do I need a weather station?
    a: For external shading (awnings, outdoor blinds) yes — wind protection is essential. For internal curtains it is optional but enables sun-tracking and brightness-based automation.
---

Motorised shading is the feature families use every single day, and in Kuwait it has a real energy role: closing west-facing curtains at 2 pm cuts solar gain before the AC has to fight it. Here is how to specify it properly.

## Types of motorised shading

| Type | Typical motor | Where used | KNX control |
|---|---|---|---|
| Curtains (track) | 230 V tubular/track motor, or 24 V with controller | Majlis, living, bedrooms | Blind actuator (open/close + position) |
| Sheers | Second motor on a double track | Same rooms, privacy without darkness | Separate actuator channel |
| Roller blinds | 230 V tubular motor in the roll | Bedrooms, offices, kitchens | Blind actuator with position |
| Venetian blinds | Motor with slat tilt | Offices, modern villas | Blind actuator with slat control |
| External shutters / rolling shutters | 230 V motor | Security, bedrooms, villas with external shading | Blind actuator + weather lock |
| Awnings / pergola louvres | 230 V motor | Terraces | Blind actuator + wind/rain protection |
| Skylight blinds | 24 V motor | Atriums, stairwells | Actuator + brightness logic |

## The motor decision

- **230 V with discrete up/down lines** is the simplest and most reliable with KNX: a standard blind actuator channel drives it, and position is calculated from run time.
- **Motors with built-in KNX** connect directly to the bus and report exact position; more expensive, fewer wires.
- **Low-voltage (24 V) motors** need a controller box that in turn is driven by KNX; common for curtains in luxury projects.
- **Avoid RF-only or app-only motors** for a new build; they cannot be integrated reliably and rely on a vendor's app.

Decide the motor type before the curtain contractor orders tracks, and before the electrician closes the ceiling: every motor needs a power point (and for 230 V, a 4-core cable to the cabinet or a local actuator).

## Control from the room

- **Keypad buttons**: short press = step/stop, long press = full open/close — the standard convention.
- **Scenes**: "Good night" closes blackout and leaves sheers; "Guests" sets sheers closed, curtains open.
- **Central commands**: "All curtains close" on the entrance keypad and in the app.
- **Bedside**: one button each for blackout and sheer, nothing more.

## Automatic shading with a weather station

A single KNX weather station on the roof (brightness in three directions, wind, rain, temperature, GPS clock) enables:

1. **Sun tracking** — close or position curtains on the façade currently in sun when brightness exceeds a threshold and the room is empty or in "away" mode.
2. **Wind protection** — retract awnings and external blinds automatically above a set wind speed. This is not optional; it is what stops a shamal from destroying them.
3. **Rain** — close skylights and retract fabric.
4. **Astronomical timing** — façade lighting and shading tied to real sunset.
5. **Thermal logic** — if the room is above setpoint and in sun, shade first, then cool. Shading is free; compressors are not.

## Position and feedback

Runtime-based position is accurate enough for curtains; for blinds and shutters where exact slat angles matter, specify actuators with position feedback or motors with built-in encoders. Have the integrator calibrate run times during commissioning and again after the curtain installer's final adjustment.

## Specification checklist

<ul class="checklist">
<li>Motor type agreed between curtain supplier, electrician and integrator before ordering.</li>
<li>Power point and control cable at every motor location, both sides for double tracks.</li>
<li>Actuator channels: one per motor, never two motors on one channel.</li>
<li>Weather station for any external shading.</li>
<li>Manual override on a keypad in every room.</li>
<li>Scenes agreed: Good night, Guests, Away, Clean.</li>
</ul>

Shading is one of several subsystems a [room-by-room villa design](/knx-villa-design-guide/) ties together with lighting and [AC control](/knx-hvac-ac-control-kuwait/). Octonics Innovations, which publishes these guides, integrates motorised shading in its [villa automation projects](https://octonics.com/automation/luxury-villa-automation-kuwait/) in Kuwait; whoever installs yours, get the motor schedule signed before the ceilings close.
