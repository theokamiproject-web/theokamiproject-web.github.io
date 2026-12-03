(function(){
  var links=[].slice.call(document.querySelectorAll('a[data-lb]'));if(!links.length)return;
  var box=document.createElement('div');box.className='lb';box.setAttribute('role','dialog');box.setAttribute('aria-modal','true');
  box.innerHTML='<img alt=""><button class="x" aria-label="閉じる">×</button><button class="pv" aria-label="前へ">‹</button><button class="nx" aria-label="次へ">›</button><p class="cap"></p>';
  document.body.appendChild(box);
  var img=box.querySelector('img'),cap=box.querySelector('.cap'),cur=0,group=[],last;
  function show(i){cur=(i+group.length)%group.length;var a=group[cur];img.src=a.href;img.alt=a.querySelector('img').alt;cap.textContent=img.alt+'　'+(cur+1)+' / '+group.length;
    var n=group[(cur+1)%group.length];(new Image()).src=n.href;}
  function open(a){var art=a.closest('article')||a.closest('.jg')||document;group=[].slice.call(art.querySelectorAll('a[data-lb]'));last=a;show(group.indexOf(a));box.classList.add('open');document.body.style.overflow='hidden';box.querySelector('.x').focus();}
  function close(){box.classList.remove('open');img.src='';document.body.style.overflow='';if(last)last.focus();}
  links.forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();open(a);});});
  box.querySelector('.x').onclick=close;box.querySelector('.pv').onclick=function(){show(cur-1)};box.querySelector('.nx').onclick=function(){show(cur+1)};
  box.addEventListener('click',function(e){if(e.target===box)close();});
  document.addEventListener('keydown',function(e){if(!box.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(cur-1);if(e.key==='ArrowRight')show(cur+1);});
  var sx=null;box.addEventListener('touchstart',function(e){sx=e.touches[0].clientX},{passive:true});
  box.addEventListener('touchend',function(e){if(sx===null)return;var dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)show(cur+(dx<0?1:-1));sx=null;});
})();
