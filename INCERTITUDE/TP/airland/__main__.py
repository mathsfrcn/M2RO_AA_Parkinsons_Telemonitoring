# -*- encoding: utf-8 -*-

from __future__ import print_function

from . import read_instance, read_scenarios

if __name__ == "__main__":

    import sys

    # Test read_instance
    R = read_instance(open(sys.argv[1]))
    S = read_scenarios(open(sys.argv[2]))
    print(R)
    print(S)
