#!/usr/bin/env python3
#
# This is a NetworkTables client (eg, the DriverStation/coprocessor side).
# You need to tell it the IP address of the NetworkTables server (the
# robot or simulator).
#
# This is intended to be ran at the same time as the simple_robot.py
# and simple_client.py examples. It will output values as they change.
#

import argparse
from os.path import basename
import logging
import time

import ntcore

if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG)

    parser = argparse.ArgumentParser()
    parser.add_argument("ip", type=str, help="IP address to connect to")
    args = parser.parse_args()

    inst = ntcore.NetworkTableInstance.get_default()

    inst.start_client(basename(__file__))

    inst.set_server(args.ip)

    # Create a poller
    poller = ntcore.NetworkTableListenerPoller(inst)

    # Listen for all connection events
    poller.add_connection_listener(True)

    # Listen to all changes
    msub = ntcore.MultiSubscriber(inst, [""])
    poller.add_listener(msub, ntcore.EventFlags.VALUE_REMOTE)

    while True:
        # periodically read from the queue
        for event in poller.read_queue():
            print(event)

        time.sleep(1)
