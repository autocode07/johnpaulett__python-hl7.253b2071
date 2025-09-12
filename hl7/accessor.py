# -*- coding: utf-8 -*-
from __future__ import unicode_literals
from collections import namedtuple
import six
from .compat import python_2_unicode_compatible


@python_2_unicode_compatible
class Accessor(namedtuple('Accessor', ['segment', 'segment_num', 'field_num', 'repeat_num', 'component_num', 'subcomponent_num'])):
    __slots__ = ()

    def __new__(cls, segment, segment_num=1, field_num=None, repeat_num=None, component_num=None, subcomponent_num=None):
        """Create a new instance of Accessor for *segment*. Index numbers start from 1."""
        return super(Accessor, cls).__new__(cls, segment, segment_num, field_num, repeat_num, component_num, subcomponent_num)

    @property
    @property
    def key(self):
        """Return the string accessor key that represents this instance"""
        result = self.segment
        if self.segment_num != 1:
            result += str(self.segment_num)
    
        if self.field_num is not None:
            result += '.F' + str(self.field_num)
    
        if self.repeat_num is not None:
            result += '.R' + str(self.repeat_num)
    
        if self.component_num is not None:
            result += '.C' + str(self.component_num)
    
        if self.subcomponent_num is not None:
            result += '.S' + str(self.subcomponent_num)
    
        return result

    def __str__(self):
        return self.key

    @classmethod
    @classmethod
    def parse_key(cls, key):
        """Create an Accessor by parsing an accessor key.

        The key is defined as:

            |   SEG[n]-Fn-Rn-Cn-Sn
            |       F   Field
            |       R   Repeat
            |       C   Component
            |       S   Sub-Component
            |
            |   *Indexing is from 1 for compatibility with HL7 spec numbering.*

        Example:

            |   PID.F1.R1.C2.S2 or PID.1.1.2.2
            |
            |   PID (default to first PID segment, counting from 1)
            |   F1  (first after segment id, HL7 Spec numbering)
            |   R1  (repeat counting from 1)
            |   C2  (component 2 counting from 1)
            |   S2  (component 2 counting from 1)
        """
        parts = key.split('.')
    
        # Parse the segment part (first element)
        segment_part = parts[0]
    
        # Extract segment name and segment number
        segment = ""
        segment_num = 1
    
        # Find where the segment name ends and number begins
        i = 0
        while i < len(segment_part) and not segment_part[i].isdigit():
            i += 1
    
        if i < len(segment_part):
            # There's a number at the end
            segment = segment_part[:i]
            segment_num = int(segment_part[i:])
        else:
            # No number, use the whole thing as segment name
            segment = segment_part
    
        # Parse the remaining parts
        field_num = None
        repeat_num = None
        component_num = None
        subcomponent_num = None
    
        if len(parts) > 1:
            field_num = int(parts[1])
        if len(parts) > 2:
            repeat_num = int(parts[2])
        if len(parts) > 3:
            component_num = int(parts[3])
        if len(parts) > 4:
            subcomponent_num = int(parts[4])
    
        return cls(segment, segment_num, field_num, repeat_num, component_num, subcomponent_num)
