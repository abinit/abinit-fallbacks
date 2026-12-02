#!/usr/bin/env python3

import os
import unittest

from abinit.fallbacks.sequence import FallbackSequence, VersionKey


                    ########################################


# Default parameters, found from this file and not from the current
# directory, which depends on where pytest is run
default_cfgdir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
    os.pardir, os.pardir, os.pardir, "config", "specs")

# String specifications for the tests: versions not in order, with
# two-digit minor versions
sequence_specs_string = """\
[9.10]
libxc = 6.2.2

[10.0]
libxc = 7.0.0

[9.8]
libxc = 6.2.2
"""


                    ########################################


class TestFallbackSequence(unittest.TestCase):

    def test_init_read_config_file(self):

        x = FallbackSequence(default_cfgdir)

        # All the versions of the file, the latest first and by default
        assert ( sorted(x.versions) == sorted(x.cfg.sections()) )
        assert ( x.versions == sorted(x.versions, key=VersionKey, reverse=True) )
        assert ( x.abinit_version == x.versions[0] )
        assert ( len(x.fbk_list) > 0 )


    def test_init_read_config_string(self):

        x = FallbackSequence(None, config_data=sequence_specs_string)

        assert ( x.versions == ["10.0", "9.10", "9.8"] )
        assert ( x.abinit_version == "10.0" )
        assert ( x.fbk_list == {"libxc": "7.0.0"} )
