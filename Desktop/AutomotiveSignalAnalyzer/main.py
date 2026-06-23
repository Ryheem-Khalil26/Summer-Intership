from database import load_database
from trace_parser import load_trace
from decoder import decode

database = load_database()

trace = load_trace()

decode(trace, database)