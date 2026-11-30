"""WhatsApp düğmeleri için küçük yardımcı (tüm sayfalarda):
1) Masaüstünde wa.me bağlantısı WhatsApp Desktop uygulamasını doğrudan açar (whatsapp://);
   uygulama açılmazsa "WhatsApp Web'de aç" seçeneği gösterilir.
2) Mesai dışında (Pzt–Cmt 08:30–18:30, İstanbul saati) WhatsApp'a tıklayan müşteriye,
   mesajının ulaşacağını ve ilk mesai saatinde dönüş yapılacağını kısa bir notla söyler.
(Eski "60 dk sonra diğer temsilci" kutusu kaldırıldı.)"""
import json

T = {
 'tr': dict(nw='WhatsApp uygulaması açılmadı mı?', web='WhatsApp Web’de aç', close='Kapat',
            off='Şu an mesai dışındayız (Pzt–Cmt 08:30–18:30). Mesajınız bize ulaşır; ilk mesai saatinde dönüş yaparız.'),
 'en': dict(nw='WhatsApp app didn’t open?', web='Open in WhatsApp Web', close='Close',
            off='We’re currently outside office hours (Mon–Sat 08:30–18:30, Istanbul time). Your message will reach us and we’ll reply first thing.'),
 'de': dict(nw='WhatsApp-App hat sich nicht geöffnet?', web='In WhatsApp Web öffnen', close='Schließen',
            off='Wir sind gerade außerhalb der Geschäftszeiten (Mo–Sa 08:30–18:30, Istanbuler Zeit). Ihre Nachricht kommt an – wir antworten zu Arbeitsbeginn.'),
 'fr': dict(nw='L’application WhatsApp ne s’est pas ouverte ?', web='Ouvrir dans WhatsApp Web', close='Fermer',
            off='Nous sommes actuellement hors horaires (lun.–sam. 08:30–18:30, heure d’Istanbul). Votre message nous parviendra ; nous répondrons dès l’ouverture.'),
 'nl': dict(nw='Opende de WhatsApp-app niet?', web='Openen in WhatsApp Web', close='Sluiten',
            off='We zijn nu buiten kantooruren (ma–za 08:30–18:30, tijd Istanbul). Uw bericht komt aan; we reageren zodra we open zijn.'),
 'ar': dict(nw='لم يُفتح تطبيق واتساب؟', web='افتح في واتساب ويب', close='إغلاق',
            off='نحن الآن خارج ساعات العمل (الإثنين–السبت 08:30–18:30 بتوقيت إسطنبول). ستصلنا رسالتك وسنرد عليك في أول ساعات العمل.'),
 'ka': dict(nw='WhatsApp აპლიკაცია არ გაიხსნა?', web='გახსნა WhatsApp Web-ში', close='დახურვა',
            off='ახლა სამუშაო საათების გარეთ ვართ (ორშ–შაბ 08:30–18:30, სტამბოლის დროით). თქვენი შეტყობინება მოგვივა და სამუშაო დღის დასაწყისშივე გიპასუხებთ.'),
}

JS = r"""(function(){var C=window.WAFB;if(!C)return;var ua=navigator.userAgent,DESK=!/Android|iPhone|iPad|iPod|Mobile/i.test(ua)&&!(/Macintosh/.test(ua)&&navigator.maxTouchPoints>1);
try{localStorage.removeItem('wafb')}catch(e){}
function off(){try{var p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Istanbul',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date()),o={};p.forEach(function(x){o[x.type]=x.value});var m=(+o.hour%24)*60+(+o.minute);return o.weekday==='Sun'||m<510||m>=1110}catch(e){return false}}
function toast(id,html,ms){var o=document.getElementById(id);if(o)o.remove();var n=document.createElement('div');n.id=id;n.setAttribute('role','status');n.style.cssText='position:fixed;left:50%;transform:translateX(-50%);z-index:9999;background:#1d1d1f;color:#fff;border-radius:18px;padding:12px 12px 12px 18px;font:14px/1.4 inherit;display:flex;gap:12px;align-items:center;box-shadow:0 8px 30px rgba(0,0,0,.25);max-width:min(560px,calc(100vw - 32px));bottom:'+(id==='wadk'?'24px':'96px');
n.innerHTML=html+'<button aria-label="'+C.t.close+'" style="background:none;border:0;color:#aaa;font-size:15px;cursor:pointer;flex:none">✕</button>';n.querySelector('button').onclick=function(){n.remove()};document.body.appendChild(n);setTimeout(function(){if(n.parentNode)n.remove()},ms);return n}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var u=null;try{u=new URL(a.href)}catch(x){}if(!u||(u.hostname!=='wa.me'&&u.hostname!=='api.whatsapp.com'))return;
if(off())toast('waoff','<span>'+C.t.off+'</span>',9000);
if(!DESK||e.defaultPrevented)return;e.preventDefault();var ph=(u.hostname==='wa.me'?u.pathname:(u.searchParams.get('phone')||'')).replace(/\D/g,''),tx=u.searchParams.get('text')||'',q='phone='+ph+(tx?'&text='+encodeURIComponent(tx):'');
var bl=0,fb=function(){bl=1};window.addEventListener('blur',fb);document.addEventListener('visibilitychange',fb);location.href='whatsapp://send?'+q;
setTimeout(function(){window.removeEventListener('blur',fb);document.removeEventListener('visibilitychange',fb);if(bl)return;var n=toast('wadk','<span>'+C.t.nw+'</span><a href="https://web.whatsapp.com/send?'+q+'" target="_blank" rel="noopener" style="background:#25d366;color:#fff;border-radius:999px;padding:7px 14px;font-weight:600;text-decoration:none;white-space:nowrap">'+C.t.web+'</a>',12000);n.querySelector('a').onclick=function(){setTimeout(function(){n.remove()},300)}},1500)},true);})();"""


def markup(L, *_):
    return f'<script>window.WAFB={json.dumps(dict(t=T.get(L, T["en"])), ensure_ascii=False)};{JS}</script>'
