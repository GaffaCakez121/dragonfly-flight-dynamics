# Simulation and control system development for a dragonfly-inspired UAV

<!-- navigation -->
[Interactive case study](https://javidgaffar.com/#dragonfly) · [Full portfolio PDF](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf) · [All eight projects](https://github.com/javidgaffar)
<!-- /navigation -->

I matched 3,000 vehicle states to 12,000 wing force samples. Each body-axis force must be interpreted at the recorded attitude before comparing it with world-frame motion.

[Portfolio pages 27–31](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf#page=27) · [Standalone study](study.pdf) · [Manual flight and wing forces](flight.csv)

![Dragonfly MSc | Flight dynamics and wing loading](assets/technical/dragonfly.png)

## Reading the data

The four force channels are in newtons, with time in milliseconds. Each pair of channels describes the two forewings or two hindwings.

## Scope and limitations

The 30-second manual run is separate from the five-second wingbeat replay and the two-dimensional moving-plate flow study.

## Reproduce the check

Check sampling intervals and compute the peak absolute sum of the four body-axis wing forces.

Run from the repository root with Python 3.10 or later.

```sh
python -m pip install -r requirements.txt
python verify.py
```

## Supporting material

- [position (mp4)](assets/studies/dragonfly/position.mp4)
- [attitude (mp4)](assets/studies/dragonfly/attitude.mp4)
- [wings (mp4)](assets/studies/dragonfly/wings.mp4)
- [section (mp4)](assets/studies/dragonfly/section.mp4)
