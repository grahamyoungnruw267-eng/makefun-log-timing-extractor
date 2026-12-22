import re,sys;print(sum(map(int,re.findall(rb'took= ?(\d+) ?ms',sys.stdin.buffer.read()))))
