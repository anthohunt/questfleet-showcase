# QuestFleet

**A web dashboard and an agent on each Meta Quest headset let a teacher see, cast and command a whole room of headsets during a class.**

**English** · [Français](README.fr.md)

![The real dashboard with demo headsets: three headsets casting, one enlarged, a message acknowledged by each headset, then an app launched on the selection](docs/demo.gif)

*Screen recording of the real dashboard, driven by demo headsets; the casting replays a recorded headset session. The organisation name in the header is masked.*

> **Showcase repository.** The code and the fleet's data are private. This repository holds the description, the demo animation and the architecture diagram; there is nothing to install or run.

## The problem

In an engineering school's virtual reality room, a teacher runs a class on dozens of Meta Quest headsets. Meta's console, Horizon Managed Services (HMS), manages accounts and installs apps, but it cannot show what a headset displays, send it a message during the class, or keep it from going to sleep. QuestFleet adds these controls next to HMS; it does not replace it.

## What the teacher can do

- **See the fleet.** Each headset with its name and group taken from HMS: online or unreachable, worn or set down, battery, agent version, alerts.
- **Cast.** Screen and sound of one or several headsets, the player's microphone, one view enlarged; a casting wall shared through a link that can be revoked.
- **Send messages.** Text shown in the headset on top of the running VR app, pre-written messages, live speech through the microphone to one or all headsets. Each headset acknowledges.
- **Run apps and settings.** Launch an app on the selection, set the volume, keep headsets awake and turn their screen back on, ring a headset to find it, vibrate its controllers while it is worn.
- **Update the agent.** HMS installs the agent; a headset running an older version updates itself when it next reports in.

## Architecture

![Architecture: the teacher's browser exchanges commands and state with the API, which goes through the MQTT broker to the agent on each headset; each headset sends back its state and, for casting, its screen and sound, relayed live to the browser; HMS installs the agent, and a browser bridge reads names and groups from it](docs/architecture.svg)

- **Agent** (Java, Android): runs on each headset, reports battery, Wi-Fi, current app and wear state, and executes commands. A small native OpenXR activity drives the controllers.
- **Server**: FastAPI with SQLite and JWT sign-in. It tracks which headsets are online and logs every command with its outcome (success, error, timeout).
- **Messaging**: Mosquitto, an MQTT broker, reached over secure WebSocket on port 443.
- **Casting**: WebRTC (aiortc on the server). A TURN relay (coturn) carries the stream when a direct connection is blocked.
- **HMS bridge**: Node.js and Playwright read each headset's name and group from the HMS web console.
- **Dashboard**: GridStack layout; interface in French. Deployed with Docker behind Traefik.

## Status

- **Used** in class from September to October 2026: 17 headsets ran the agent, out of 38 managed in HMS.
- **Since 6 November 2026** the server runs on the school's own network. The headsets and the HMS bridge are not reconnected to it yet (an agent update is pending), and casting there needs a TURN relay.
- **Known limit.** A headset in deep sleep or switched off cannot be woken remotely; HMS cannot do it either.

## Author

Designed and built by **Anthony Hunt** · [Project page](https://ingevision.cloud/en/?p=questfleet) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196/) · [GitHub](https://github.com/anthohunt)

© 2026 Anthony Hunt. All rights reserved: text, animation and diagram may not be reused without permission.
