N=$(python3 -c "import json,math;print(math.ceil(json.load(open('tl.json'))['dur']*30))"); H=$((N/2)); rm -f a.mp4 b.mp4
node run.js vid 0 $H a.mp4 > ra.log 2>&1 & 
node run.js vid $H $N b.mp4 > rb.log 2>&1 &
wait; echo fertig >> ra.log
