import time
import argparse
import sys

try:
	from colorama import Fore, Style, init as colorama_init
	colorama_init()
	HAS_COLORAMA = True
except Exception:
	HAS_COLORAMA = False


def colored(text, color):
	if not HAS_COLORAMA:
		return text
	return f"{color}{text}{Style.RESET_ALL}"


def print_light(state, remaining):
	states = {
		'GREEN': (Fore.GREEN if HAS_COLORAMA else '', 'G'),
		'YELLOW': (Fore.YELLOW if HAS_COLORAMA else '', 'Y'),   
		'RED': (Fore.RED if HAS_COLORAMA else '', 'R'),
	}

	gcol, gch = states['GREEN']
	ycol, ych = states['YELLOW']
	rcol, rch = states['RED']

	# Simple ASCII representation
	if state == 'GREEN':
		line = f"[{colored('G', gcol)}] [{ych}] [{rch}]"
	elif state == 'YELLOW':
		line = f"[{gch}] [{colored('Y', ycol)}] [{rch}]"
	else:
		line = f"[{gch}] [{ych}] [{colored('R', rcol)}]"

	sys.stdout.write(f"\r{line}  {state} - {remaining:2d}s   ")
	sys.stdout.flush()


def run_simulation(green, yellow, red, cycles=None):
	seq = [('GREEN', green), ('YELLOW', yellow), ('RED', red)]
	cycle_count = 0
	try:
		while True:
			for state, duration in seq:
				for t in range(duration, 0, -1):
					print_light(state, t)
					time.sleep(1)
				print_light(state, 0)
				time.sleep(0.2)

			cycle_count += 1
			if cycles is not None and cycle_count >= cycles:
				break
	except KeyboardInterrupt:
		pass
	finally:
		print("\nSimulation stopped.")


def parse_args():
	p = argparse.ArgumentParser(description='Simple traffic light simulation')
	p.add_argument('--green', type=int, default=5, help='Green duration (seconds)')
	p.add_argument('--yellow', type=int, default=2, help='Yellow duration (seconds)')
	p.add_argument('--red', type=int, default=5, help='Red duration (seconds)')
	p.add_argument('--cycles', type=int, default=None, help='Number of cycles to run (default: infinite)')
	return p.parse_args()


if __name__ == '__main__':
	args = parse_args()
	print('Traffic light simulator starting. Press Ctrl+C to stop.')
	run_simulation(args.green, args.yellow, args.red, args.cycles)

