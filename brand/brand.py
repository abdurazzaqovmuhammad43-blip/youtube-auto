import cairocffi as c, math
Y=(1,.788,.235);K=(.094,.094,.16);O=(1,.36,.22);W=(1,1,1)
def cursor(x,cx,cy,s,col,bg):
    # classic pointer, unit ~100 tall, centred
    P=[(0,0),(0,84),(20,66),(34,98),(51,90),(37,60),(64,60)]
    x.save();x.translate(cx-32*s,cy-49*s);x.scale(s,s)
    x.set_line_join(c.LINE_JOIN_ROUND);x.set_line_width(10)
    x.push_group()
    for i,p in enumerate(P): (x.line_to if i else x.move_to)(*p)
    x.close_path();x.set_source_rgb(*col);x.fill_preserve();x.stroke()
    x.set_operator(c.OPERATOR_CLEAR)
    for a,b,r in [(49,25,13),(60,40,12),(40,14,9)]:
        x.arc(a,b,r,0,7);x.fill()
    x.pop_group_to_source();x.paint()
    x.set_source_rgb(*O)
    for a,b,r in [(62,18,4.2),(74,30,3),(55,5,2.8)]:
        x.arc(a,b,r,0,7);x.fill()
    x.restore()
def surf(w,h):
    s=c.ImageSurface(c.FORMAT_RGB24,w,h);x=c.Context(s);x.set_source_rgb(*Y);x.paint();return s,x
s,x=surf(800,800);cursor(x,385,400,4.6,K,Y);s.write_to_png('ToolSnack_logo.png')
s,x=surf(2560,1440)
cursor(x,800,720,3.0,K,Y)
import sys
x.select_font_face(sys.argv[1],c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD)
x.set_source_rgb(*K);x.set_font_size(190);x.move_to(990,750);x.show_text("ToolSnack");print(x.text_extents("ToolSnack"))
x.set_font_size(58);x.move_to(998,850);t="One useful AI trick at a time";x.show_text(t);print(x.text_extents(t))
s.write_to_png('ToolSnack_banner.png')
