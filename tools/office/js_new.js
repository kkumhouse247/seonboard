// ----- nhân viên đi lại trong văn phòng (tòa nhà nhiều tầng) -----
var SPM=__SPM__,SPK=.8,SCW=1000,SCH=1540,FY={1:1380,2:1060,3:740,4:420},LX=500,LIFT={y:1380,ty:1380,busy:null},
OFA={
 qlsp:{n:"Rái cá",spots:[
  {n:"desk",fl:1,x:300,f:"f",t:"Đang nhập dữ liệu bảng hàng",m:"type",seat:1,clip:"18%"},
  {n:"sofa",fl:1,x:722,f:"q",t:"Nghỉ giải lao một chút",m:"sway"},
  {n:"door",fl:1,x:176,f:"S",t:"Đón khách",m:"sway"},
  {n:"tel",fl:1,x:408,f:"s",t:"Đang nghe điện thoại",m:"tilt"}]},
 kd:{n:"Mèo đen",spots:[
  {n:"desk",fl:2,x:282,f:"q",t:"Đang phân tích thị trường",m:"type",seat:1,clip:"18%"},
  {n:"bean",fl:2,x:142,f:"Q",t:"Thư giãn trên ghế lười",m:"sway",seat:1,clip:"26%"},
  {n:"cof",fl:2,x:392,f:"b",t:"Pha cà phê",m:"type"},
  {n:"bal",fl:4,x:690,f:"q",t:"Hóng gió ngoài ban công",m:"sway"},
  {n:"meet",fl:2,x:700,f:"Q",t:"Họp nhóm với phòng kế hoạch",m:"sway",rare:1}]},
 kh:{n:"Cún",spots:[
  {n:"desk",fl:3,x:152,f:"q",t:"Đang soạn tin và bài blog",m:"type",seat:1,clip:"18%"},
  {n:"run",fl:3,x:372,f:"s",t:"Chạy bộ cho khỏe",m:"run",dy:-22},
  {n:"board",fl:3,x:232,f:"b",t:"Xem lại deadline",m:"sway"},
  {n:"meet",fl:2,x:806,f:"q",t:"Họp nhóm với phòng kinh doanh",m:"sway",rare:1}]},
 ts:{n:"Nai",spots:[
  {n:"desk",fl:3,x:644,f:"q",t:"Đang sắp xếp ảnh và lịch",m:"type",seat:1,clip:"18%"},
  {n:"desk2",fl:3,x:804,f:"q",t:"Làm việc ở bàn bên",m:"type"},
  {n:"tel",fl:3,x:736,f:"S",t:"Nghe điện thoại",m:"tilt"}]},
 gd:{n:"Thỏ CEO",spots:[
  {n:"desk",fl:4,x:282,f:"f",t:"Đang xem báo cáo",m:"type",seat:1,clip:"18%"},
  {n:"win",fl:4,x:156,f:"b",t:"Ngắm thành phố",m:"sway"},
  {n:"tel",fl:4,x:362,f:"s",t:"Đang nghe điện thoại",m:"tilt"}]}
},OFAG=null,OFRAF=0,OFLAST=0,OFSC=.35;
function ofFace(ag,f,flip){var an=f.toLowerCase(),fl=(f==="S"||f==="Q"||f==="R")||flip;ag.img.src="img/sp/"+ag.id+"_"+an+".png";ag.flip=fl;ag.cur=an;}
function ofSpY(sp){return FY[sp.fl]-6+(sp.dy||0);}
function ofInit(){
  var box=$("ofAg");if(!box||OFAG)return;OFAG=[];
  Object.keys(OFA).forEach(function(id){var A=OFA[id],el=h("div",{className:"of-a"}),sh=h("div",{className:"sh"}),img=h("img",{className:"sp",alt:A.n}),bub=h("div",{className:"bub"});el.appendChild(sh);el.appendChild(img);el.appendChild(bub);box.appendChild(el);
    img.addEventListener("click",function(){ofSel(id);});
    var sp=A.spots[0],ag={id:id,A:A,el:el,img:img,bub:bub,sh:sh,x:sp.x,y:ofSpY(sp),fl:sp.fl,steps:[],mode:"at",until:0,sp:sp,t:Math.random()*10,lift:0,bt:""};
    ofFace(ag,sp.f);ag.until=performance.now()/1000+2+Math.random()*6;OFAG.push(ag);ofDraw(ag);});
}
function ofDraw(ag){var m=ag.sp.m,t=ag.t,by=0,rot=0;
  if(ag.mode==="walk"||ag.mode==="lw"){by=ag.lift?0:-Math.abs(Math.sin(t*9))*.5;rot=ag.lift?0:Math.sin(t*9)*3;}
  else if(m==="type"){by=-Math.abs(Math.sin(t*10))*.18;rot=Math.sin(t*5)*1.2;}
  else if(m==="run"){by=-Math.abs(Math.sin(t*12))*.9;rot=Math.sin(t*12)*2;}
  else if(m==="tilt"){rot=Math.sin(t*1.6)*4;by=0;}
  else{rot=Math.sin(t*1.4)*2.2;by=-Math.abs(Math.sin(t*1.4))*.15;}
  var sm=SPM[ag.id+"_"+ag.cur],sw=sm[0]*SPK*OFSC,shh=sm[1]*SPK*OFSC;ag.img.style.width=sw+"px";ag.img.style.height=shh+"px";ag.img.style.marginLeft=(-sw/2)+"px";
  var el=ag.el,seat=ag.mode==="at"&&ag.sp.seat;el.style.left=(ag.x/SCW*100)+"%";el.style.top=(ag.y/SCH*100)+"%";el.style.zIndex=(seat||ag.lift)?2:4;
  ag.img.style.transform="translateY("+by+"cqw) rotate("+rot+"deg) scaleX("+(ag.flip?-1:1)+")";
  ag.img.style.clipPath=(ag.sp.clip&&ag.mode==="at")?"inset(0 0 "+ag.sp.clip+" 0)":"none";
  var show=ag.mode==="at";ag.bub.style.opacity=show?1:0;
  if(show){if(ag.bt!==ag.sp.t){ag.bt=ag.sp.t;ag.bub.textContent=ag.sp.t;}
    var bw=ag.bub.offsetWidth,ww=SCW*OFSC,cx=ag.x*OFSC,sx=0;if(cx-bw/2<4)sx=4-(cx-bw/2);else if(cx+bw/2>ww-4)sx=(ww-4)-(cx+bw/2);
    ag.bub.style.transform="translateX(calc(-50% + "+sx+"px))";}
  ag.bub.style.bottom=(shh+6)+"px";}
function ofNext(ag,ts){
  var rare=Math.random()<.14,opts=ag.A.spots.filter(function(s){return s!==ag.sp&&(rare||!s.rare);});
  var sp=opts[Math.floor(Math.random()*opts.length)];if(!sp){ag.until=ts+3;return;}
  var st=[];
  if(sp.fl!==ag.fl){if(LIFT.busy&&LIFT.busy!==ag){ag.until=ts+2.5;return;}LIFT.busy=ag;LIFT.ty=FY[ag.fl];ag.riding=false;st=[{k:"w",x:LX},{k:"l",to:sp.fl},{k:"w",x:sp.x,dy:sp.dy||0}];}
  else st=[{k:"w",x:sp.x,dy:sp.dy||0}];
  ag.steps=st;ag.dest=sp;ag.mode="walk";}
function ofCab(dt){var d=LIFT.ty-LIFT.y;if(Math.abs(d)>.4){var v=(LIFT.busy&&LIFT.busy.riding)?240:360,s=Math.min(Math.abs(d),v*dt);LIFT.y+=d>0?s:-s;}else LIFT.y=LIFT.ty;
  var a=$("cabB"),b=$("cabF"),tr="translate(0,"+(LIFT.y-FY[1])+")";if(a)a.setAttribute("transform",tr);if(b)b.setAttribute("transform",tr);}
function ofStep(now){
  var dt=Math.min(.06,(now-OFLAST)/1000);OFLAST=now;var ww=$("ofWrap").clientWidth;if(ww){OFSC=ww/SCW;$("ofAg").style.setProperty("--s",OFSC);}
  if($("pgOffice").hidden){OFRAF=0;return;}
  ofCab(dt);
  OFAG.forEach(function(ag){ag.t+=dt;var ts=now/1000;
    if(ag.mode==="at"){if(ts>ag.until&&!ag.hold)ofNext(ag,ts);}
    else if(ag.mode==="walk"||ag.mode==="lw"){var st=ag.steps[0];
      if(!st){ag.sp=ag.dest;ofFace(ag,ag.dest.f);ag.mode="at";ag.curf="";ag.until=ts+(ag.dest.m==="run"?9:6)+Math.random()*8;}
      else if(st.k==="w"){var dx=st.x-ag.x,d=Math.abs(dx),sp=ag.dest&&ag.dest.m==="run"?95:88,ty=FY[ag.fl]-6+(st.dy||0);
        ag.y+=Math.max(-70*dt,Math.min(70*dt,ty-ag.y));
        if(d<2.5){ag.x=st.x;ag.steps.shift();}
        else{ag.x+=(dx<0?-1:1)*Math.min(d,sp*dt);var f=dx<0?"s":"S";if(ag.curf!==f){ag.curf=f;ofFace(ag,f);}}}
      else if(st.k==="l"){ag.mode="lw";ag.lift=1;if(ag.curf!=="f"){ag.curf="f";ofFace(ag,"f");}
        if(!ag.riding){if(Math.abs(LIFT.y-FY[ag.fl])<1.5){ag.riding=true;LIFT.ty=FY[st.to];}}
        else{ag.y=LIFT.y-6;if(Math.abs(LIFT.y-FY[st.to])<1.5){ag.fl=st.to;ag.y=FY[st.to]-6;ag.riding=false;ag.lift=0;LIFT.busy=null;ag.mode="walk";ag.curf="";ag.steps.shift();}}}}
    ofDraw(ag);});
  OFRAF=requestAnimationFrame(ofStep);}
function ofStart(){ofInit();if(!OFAG||OFRAF)return;var w0=$("ofWrap").clientWidth;if(w0){OFSC=w0/SCW;$("ofAg").style.setProperty("--s",OFSC);}if(window.matchMedia&&matchMedia("(prefers-reduced-motion:reduce)").matches){OFAG.forEach(ofDraw);return;}OFLAST=performance.now();OFRAF=requestAnimationFrame(ofStep);}
window.__ofPlace=function(id,n){ofInit();var ag=OFAG.filter(function(a){return a.id===id;})[0],sp=ag.A.spots[n];ag.sp=sp;ag.fl=sp.fl;ag.x=sp.x;ag.y=ofSpY(sp);ag.mode="at";ag.hold=true;ofFace(ag,sp.f);ofDraw(ag);};
window.__ofDbg=function(){return {OFAG:OFAG,LIFT:LIFT,FY:FY,OFA:OFA};};

