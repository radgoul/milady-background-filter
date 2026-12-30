// The Milady background filter, drawn by the graphics chip. Three steps:
//   1 Color Halftone blended in at about a third   2 soft blur   3 Displace with the hidden grey picture
// Numbers are for a 2000 x 2500 picture. Everything is counted from the top left, like Photoshop does.
export const DEFAULTS={dot:8,mix:.33,blur:2.4,push:12.8,angles:[108,162,90],area:5e6};
const V=`#version 300 es
in vec2 p;void main(){gl_Position=vec4(p,0.,1.);}`;
const H=`#version 300 es
precision highp float;precision highp int;uniform sampler2D a;uniform ivec2 size;out vec4 o;
vec3 px(ivec2 q){return texelFetch(a,clamp(q,ivec2(0),size-1),0).rgb;}
vec3 at(vec2 q){q=clamp(q,vec2(0.),vec2(size)-1.001);ivec2 i=ivec2(q);vec2 f=q-vec2(i);
return mix(mix(px(i),px(i+ivec2(1,0)),f.x),mix(px(i+ivec2(0,1)),px(i+ivec2(1,1)),f.x),f.y);}
`;
const DOTS=H+`uniform float L,amount;uniform vec3 angles;
float ch(vec2 q,int c,float g){float t=radians(g),C=cos(t),S=sin(t),big=0.;vec2 uv=vec2(q.x*C+q.y*S,-q.x*S+q.y*C)/L,n=floor(uv+.5);
for(int i=-1;i<2;i++)for(int j=-1;j<2;j++){vec2 k=n+vec2(i,j),m=vec2(k.x*C-k.y*S,k.x*S+k.y*C)*L;
float ink=1.-px(ivec2(clamp(m,vec2(0.),vec2(size)-1.)))[c];
float r=(ink<.785?sqrt(max(ink,0.)/3.14159265):.5+.2071*pow(clamp(ink-.785,0.,1.)/.215,.6))*L;
big=max(big,clamp(r-distance(q,m)+.5,0.,1.));}return 1.-big;}
void main(){vec2 q=floor(gl_FragCoord.xy);vec3 s=px(ivec2(q));o=vec4(mix(s,vec3(ch(q,0,angles.x),ch(q,1,angles.y),ch(q,2,angles.z)),amount),1.);}`;
const BLUR=H+`uniform float sigma;uniform ivec2 way;void main(){ivec2 q=ivec2(gl_FragCoord.xy);if(sigma<.05){o=vec4(px(q),1.);return;}
int r=int(3.*sigma)+1;vec3 s=vec3(0.);float w=0.;for(int i=-r;i<=r;i++){float k=exp(-float(i*i)/(2.*sigma*sigma));s+=k*px(q+way*i);w+=k;}o=vec4(s/w,1.);}`;
// The hidden picture: white pulls the dots one way, black the other, sideways and down by the same amount.
const PUSH=H+`uniform sampler2D map;uniform float push;uniform bool flip;void main(){vec2 q=floor(gl_FragCoord.xy);if(flip)q.y=float(size.y)-1.-q.y;
float d=(texture(map,(q+.5)/vec2(size)).r*255.-128.)/127.*push;o=vec4(push==0.?px(ivec2(q)):at(q+d),1.);}`;
export function makeFilter(canvas,mapImage){
 const g=canvas.getContext('webgl2',{preserveDrawingBuffer:true,antialias:false,alpha:false});if(!g)throw Error('no webgl2');
 const prog=f=>{const p=g.createProgram();for(const [t,s] of [[g.VERTEX_SHADER,V],[g.FRAGMENT_SHADER,f]]){const h=g.createShader(t);g.shaderSource(h,s);g.compileShader(h);if(!g.getShaderParameter(h,g.COMPILE_STATUS)&&!g.isContextLost())throw Error(g.getShaderInfoLog(h));g.attachShader(p,h);}
  g.bindAttribLocation(p,0,'p');g.linkProgram(p);const u={};return{p,u:n=>u[n]??(u[n]=g.getUniformLocation(p,n))};};
 const dots=prog(DOTS),blur=prog(BLUR),push=prog(PUSH);
 g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,g.FLOAT,false,0,0);
 g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL,g.NONE);
 const tex=()=>{const t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);for(const [k,v] of [[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,k,v);return t;};
 const map=tex();g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,mapImage);
 const src=tex(),A=tex(),B=tex(),fa=g.createFramebuffer(),fb=g.createFramebuffer();let w=0,h=0;
 return{gl:g,maxSide:Math.min(4096,g.getParameter(g.MAX_TEXTURE_SIZE)),
  load(c){w=canvas.width=c.width;h=canvas.height=c.height;g.bindTexture(g.TEXTURE_2D,src);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,c);
   for(const [t,f] of [[A,fa],[B,fb]]){g.bindTexture(g.TEXTURE_2D,t);g.texImage2D(g.TEXTURE_2D,0,g.RGBA8,w,h,0,g.RGBA,g.UNSIGNED_BYTE,null);g.bindFramebuffer(g.FRAMEBUFFER,f);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,t,0);}},
  // steps: 0 the photo, 1 dots, 2 dots + blur, 3 everything
  draw(o={},steps=3){if(!w)return;const s={...DEFAULTS,...o},k=Math.sqrt(w*h/s.area);g.viewport(0,0,w,h);
   const pass=(p,from,to,set)=>{g.useProgram(p.p);g.bindFramebuffer(g.FRAMEBUFFER,to);g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,from);g.uniform1i(p.u('a'),0);g.uniform2i(p.u('size'),w,h);set(p.u);g.drawArrays(g.TRIANGLES,0,3);};
   pass(dots,src,fa,u=>{g.uniform1f(u('L'),s.dot*k*Math.SQRT2);g.uniform1f(u('amount'),steps>0?s.mix:0);g.uniform3f(u('angles'),...s.angles);});
   const b=steps>1?s.blur*k:0;pass(blur,A,fb,u=>{g.uniform1f(u('sigma'),b);g.uniform2i(u('way'),1,0);});pass(blur,B,fa,u=>{g.uniform1f(u('sigma'),b);g.uniform2i(u('way'),0,1);});
   pass(push,A,null,u=>{g.activeTexture(g.TEXTURE1);g.bindTexture(g.TEXTURE_2D,map);g.uniform1i(u('map'),1);g.uniform1f(u('push'),steps>2?s.push*k:0);g.uniform1i(u('flip'),1);});}};
}
