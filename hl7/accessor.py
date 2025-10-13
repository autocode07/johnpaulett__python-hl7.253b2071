# -*- coding: utf-8 -*-
from __future__ import unicode_literals
from collections import namedtuple
import six
from .compat import python_2_unicode_compatible


@python_2_unicode_compatible
class Accessor(namedtuple('Accessor', ['segment', 'segment_num',
    'field_num', 'repeat_num', 'component_num', 'subcomponent_num'])):
    __slots__ = ()

    def __new__(cls, segment, segment_num=1, field_num=None, repeat_num=
        None, component_num=None, subcomponent_num=None):
        """Create a new instance of Accessor for *segment*. Index numbers start from 1."""
        return super(Accessor, cls).__new__(cls, segment, segment_num, 
                                          field_num, repeat_num, 
                                          component_num, subcomponent_num)

    @property
    def key(self):
        """Return the string accessor key that represents this instance"""
        parts = [self.segment]
        if self.segment_num != 1:
            parts[0] = '{}[{}]'.format(self.segment, self.segment_num)
        
        if self.field_num is not None:
            parts.append('F{}'.format(self.field_num))
            
        if self.repeat_num is not None:
            parts.append('R{}'.format(self.repeat_num))
            
        if self.component_num is not None:
            parts.append('C{}'.format(self.component_num))
            
        if self.subcomponent_num is not None:
            parts.append('S{}'.format(self.subcomponent_num))
            
        return '.'.join(parts)

    def __str__(self):
        return self.key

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
        
        # Parse segment and segment_num
        segment_part = parts[0]
        if '[' in segment_part and ']' in segment_part:
            segment = segment_part.split('[')[0]
            segment_num = int(segment_part.split('[')[1].rstrip(']'))
        else:
            segment = segment_part
            segment_num = 1
            
        field_num = None
        repeat_num = None
        component_num = None
        subcomponent_num = None
        
        # Parse remaining parts
        for i, part in enumerate(parts[1:], 1):
            if part.startswith('F'):
                field_num = int(part[1:])
            elif part.startswith('R'):
                repeat_num = int(part[1:])
            elif part.startswith('C'):
                component_num = int(part[1:])
            elif part.startswith('S'):
                subcomponent_num = int(part[1:])
            elif part.isdigit():
                # Handle numeric shorthand like PID.1.1.2.2
                if i == 1:
                    field_num = int(part)
                elif i == 2:
                    repeat_num = int(part)
                elif i == 3:
                    component_num = int(part)
                elif i == 4:
                    subcomponent_num = int(part)
                    
        return cls(segment, segment_num, field_num, repeat_num, 
                  component_num, subcomponent_num)
