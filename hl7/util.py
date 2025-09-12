# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import string
import datetime
import random
import logging

logger = logging.getLogger(__file__)


def ishl7(line):
    """Determines whether a *line* looks like an HL7 message.
    This method only does a cursory check and does not fully
    validate the message.

    :rtype: bool
    """
    # Prevent issues if the line is empty
    return line and (line.strip()[:3] in ['MSH']) or False


def isfile(line):
    """
        Files are wrapped in FHS / FTS
        FHS = file header segment
        FTS = file trailer segment
    """
    return line and (line.strip()[:3] in ['FHS']) or False


def split_file(hl7file):
    """
        Given a file, split out the messages.
        Does not do any validation on the message.
        Throws away batch and file segments.
    """
    messages = []
    current_message = []
    
    # Handle both file path (string) and file object
    if isinstance(hl7file, str):
        with open(hl7file, 'r') as f:
            lines = f.readlines()
    else:
        lines = hl7file.readlines()
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # Skip file segments (FHS, FTS) and batch segments (BHS, BTS)
        if line[:3] in ['FHS', 'FTS', 'BHS', 'BTS']:
            continue
            
        # If this is the start of a new HL7 message
        if ishl7(line):
            # Save the previous message if it exists
            if current_message:
                messages.append('\n'.join(current_message))
            # Start a new message
            current_message = [line]
        else:
            # This is a continuation of the current message
            if current_message:
                current_message.append(line)
    
    # Don't forget the last message
    if current_message:
        messages.append('\n'.join(current_message))
    
    return messages


alphanumerics = string.ascii_uppercase + string.digits


def generate_message_control_id():
    """Generate a unique 20 character message id.

    See http://www.hl7resources.com/Public/index.html?a55433.htm
    """
    d = datetime.datetime.utcnow()
    # Strip off the decade, ID only has to be unique for 3 years.
    # So now we have a 16 char timestamp.
    timestamp = d.strftime("%y%j%H%M%S%f")[1:]
    # Add 4 chars of uniqueness
    unique = ''.join(random.sample(alphanumerics, 4))
    return timestamp + unique
