"""Animate spatial snapshots of the solver's electric field."""
import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
from imageio_ffmpeg import get_ffmpeg_exe
from matplotlib.animation import FFMpegWriter, FuncAnimation


def positive_int(value):
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("must be greater than zero")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stride", type=positive_int, default=2,help="time steps per frame (Figure 3.9 uses 10)")
    parser.add_argument("--interval", type=positive_int, default=40,help="milliseconds per frame; increase for slower playback")
    save_options = parser.add_mutually_exclusive_group()
    save_options.add_argument("--save", action="store_true",
                              help="save plot_outputs/efield_animation.mp4")
    save_options.add_argument("--nosave", action="store_false", dest="save",
                              help="preview without saving (default)")
    parser.set_defaults(save=False)
    parser.add_argument("--no-show", action="store_true", help="skip the plot window")
    args = parser.parse_args()
    folder = Path(__file__).resolve().parent

    # Collect the whole grid at each time, rather than Ez[50] over time.
    snapshots = {}
    with (folder / "efield.csv").open(newline="") as csv_file:
        for row in csv.DictReader(csv_file):
            snapshot = snapshots.setdefault(int(row["time_step"]), {})
            snapshot[int(row["grid_index"])] = float(row["efield"])
    if not snapshots:
        raise ValueError("No snapshots in efield.csv; run the solver first")
    times = sorted(snapshots)
    grid = sorted(snapshots[times[0]])
    if any(sorted(snapshot) != grid for snapshot in snapshots.values()):
        raise ValueError("Every snapshot must contain the same grid nodes")
    frames = [t for t in times if (t - times[0]) % args.stride == 0]
    values = [[snapshots[t][x] for x in grid] for t in frames]

    fig, ax = plt.subplots(figsize=(9, 4.5))
    line, = ax.plot(grid, values[0], linewidth=2)
    title = ax.set_title(f"Electric Field — time step {frames[-1]} "
                         f"(frame {len(frames)}/{len(frames)})")
    ax.set_xlabel("Spatial step (grid index)")
    ax.set_ylabel("Ez (V/m)")
    ax.set_xlim(grid[0], grid[-1] + 1)
    # Fixed limits keep the scale steady while the pulses move and reflect.
    amplitude = max(0.6, max(abs(v) for snapshot in values for v in snapshot))
    ax.set_ylim(-1.1 * amplitude, 1.1 * amplitude)
    fig.tight_layout()

    def update(frame):
        line.set_ydata(values[frame])
        title.set_text(f"Electric Field — time step {frames[frame]} "
                       f"(frame {frame + 1}/{len(frames)})")
        return line, title

    # Keep the animation alive until the plot window closes; repeat continuously.
    animation = FuncAnimation(fig, update, frames=len(frames),interval=args.interval, repeat=True)
    if args.save:
        output = folder.parent / "plot_outputs" / "efield_animation.mp4"
        output.parent.mkdir(exist_ok=True)
        writer = FFMpegWriter(fps=1000 / args.interval, codec="h264",extra_args=["-pix_fmt", "yuv420p"])
        with plt.rc_context({"animation.ffmpeg_path": get_ffmpeg_exe()}):
            animation.save(output, writer=writer)
        print(f"Saved {len(frames)} frames to {output}")
    if not args.no_show:
        plt.show()
    else:
        plt.close(fig)

if __name__ == "__main__":
    main()
