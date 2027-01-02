# $1 dir $2 name
cd $1; printf "file a.mp4\nfile b.mp4\n" > l.txt
ffmpeg -y -v error -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -b:v 5600k -maxrate 9000k -bufsize 12000k -pix_fmt yuv420p -r 30 -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest $2
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,nb_frames -of compact $2
ffmpeg -hide_banner -i $2 -af loudnorm=print_format=summary -vn -f null - 2>&1 | grep -E "Input (Integrated|True)"
