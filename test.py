#!/usr/bin/env python2
# -*- coding: utf-8 -*-

import sys

print "Running with Python 2.7:", sys.version

name = raw_input("Enter your name: ")
print "Hello, %s" % name

nums = xrange(1, 6)
print "xrange values:", list(nums)

d = {"a": 1, "b": 2}
for k, v in d.iteritems():
    print k, v

try:
    raise ValueError("demo")
except ValueError, e:
    print "Caught:", e

print "long type:", long(42)
print "basestring check:", isinstance("text", basestring)