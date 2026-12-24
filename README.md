# VR table tennis

**Play it: https://eretot.github.io/vr-table-tennis/**

A table tennis game for VR headsets and PC, in one HTML file. It runs in the browser (VR through WebXR), with nothing to install. It also works by touch.

- Match to 11 against a robot (easy, medium, hard), with serves, lets and deuce, or a ball machine for practice
- Three racket rubbers with different grip and bounce
- Haptics, positional sound, left- or right-handed play

## Play in VR

WebXR needs an https address. With GitHub Pages: Settings → Pages → Deploy from a branch → `main` / root, then open the page's address in the headset's browser and press **Play in VR**.

| Control | Action |
| --- | --- |
| Free hand, trigger | Squeeze, toss the ball, let go |
| Free hand, stick | Move around |
| Racket hand, stick up/down | Adjust the racket angle |
| A / X | Change the robot's level |
| B / Y | Swap racket hand |

## Play with a webcam

Press **Play with camera** and hold up your racket hand (right by default, set it with "Racket hand"). Only that hand is followed. As the ball arrives a ring closes on it and the racket is drawn there; swing when the ring is smallest. Up to about 0.4 s early or 0.2 s late still counts, and a still hand blocks. To serve, hold your hand still for a second, then swing. Pictures are processed on your own device and never uploaded.

`hands/` holds [MediaPipe Hands](https://www.npmjs.com/package/@mediapipe/hands) 0.4 by Google (Apache 2.0). Keep it next to `index.html`; without it the game loads the same files from jsDelivr.

## Play on PC

Open the page in any modern browser and press **Play on PC**.

| Control | Action |
| --- | --- |
| Mouse | Move and swing the racket (swing up for topspin, down for backspin) |
| Click or Space | Toss the ball to serve |
| Hold left button | Hit harder |
| Hold right button or Shift | Backspin |
| A / D or ← / → | Aim left or right |
| W / S or ↑ / ↓ | Aim deep or short |
| Esc | Menu |

On a phone or tablet, drag to move the racket and tap to serve.

## Physics

| What | Model |
| --- | --- |
| Ball | 2.7 g, 40 mm hollow sphere, I = ⅔mr² |
| Air | Quadratic drag (Cd 0.47), Magnus lift that depends on spin ratio, buoyancy, added mass, slow spin decay |
| Integration | Midpoint method, steps of 0.5 ms or shorter so nothing closes by more than about 4 mm per step (down to 1/1500 of a frame) |
| Table | Tuned so a 30 cm drop rebounds 23 cm, as the ITTF rules ask; friction turns spin into kick and back |
| Racket | Speed-dependent restitution, Coulomb friction and elastic grip, using the racket's velocity at the point of contact |
| Collision | Continuous: the ball's path is swept in the racket's own frame against the faces, rim and handle |
| Blade | Larger than a normal racket (17.6 × 18.6 cm), and hits up to 12 mm past the rim count |
| Robot | Solves for a racket angle and swing, then hits through the same impact model |

The PC, camera and touch modes choose the landing area for you, then play the shot through the same impact model. In VR nothing is corrected unless "VR aim help" is on.

Simplifications: drag is constant with speed, the rubber is an impulse model rather than a deforming sponge, and the racket's motion is interpolated between tracking frames.

## Tests

`tests/physics_test.py` checks the table rebound, the impact model, and thousands of random high-speed racket hits for pass-through. It needs Python Playwright and `npm install three@0.180.0` in this folder.
