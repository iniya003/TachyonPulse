import argparse, subprocess, sys
p = argparse.ArgumentParser(prog="tachyonpulse")
p.add_argument("pid", type=int)
p.add_argument("--mode", choices=["dump", "flame"], default="dump")
p.add_argument("-d", "--duration", type=int, default=10)
p.add_argument("--async-aware", action="store_true")
p.add_argument("-o", "--out", default="profile.html")
a = p.parse_args()

base = [sys.executable, "-m", "profiling.sampling"]
if a.mode == "dump":
    cmd = base + ["dump"]
    if not a.async_aware:
        cmd.append("--all-threads")
else:
    cmd = base + ["attach", "--flamegraph", "-d", str(a.duration), "-o", a.out]
if a.async_aware:
    cmd.append("--async-aware")
cmd.append(str(a.pid))
sys.exit(subprocess.run(cmd).returncode)