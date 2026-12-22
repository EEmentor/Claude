kw = lambda t: f'<span style="text-transform:none">{t}</span>'
def R_(url,button,ek,eh,chips,eimg,note,ai,scenes): return dict(url=url,button=button,end_kicker=ek,end_h=eh,end_chips=chips,end_img=eimg,note=note,ai=ai,scenes=[dict(img=a,k=b,h=c,s=d) for a,b,c,d in scenes])
REELS = {
 'rack': R_('energy.eementor.co/pages/energy-storage','See the modules','Rack-mounted modules','Start small,<br><em>stack up</em>',['48V / 51.2V','2.5 to 20 kWh','Most inverter brands'],'ess_rack.webp','How many kWh would your setup need? Tell us in the comments',True,[
   ('ess_rack.webp','Rack-mounted modules','Storage that<br><em>grows with you</em>',''),
   ('ess_rack.webp','Voltage',f'{kw("48V")} or<br><em>{kw("51.2V")}</em>','Stackable LiFePO4 modules'),
   ('ess_rack.webp','Capacity',f'{kw("2.5")} to<br><em>{kw("20 kWh")}</em>','Add modules when you need more'),
   ('ess_rack.webp','Compatibility','Works with<br><em>most inverters</em>','And most charge controllers'),
   ('ess_rack.webp','Custom','Bigger<br><em>projects?</em>','Our engineers can develop a custom system')]),
 'cabinet': R_('energy.eementor.co/pages/energy-storage','See the cabinets','Cabinet battery systems','Storage at<br><em>business scale</em>',['14 models','51.2V or 153.6V','Up to 30.72 kWh'],'ess_cabinet.webp','Low or high voltage: which does your site use? Tell us in the comments',True,[
   ('ess_cabinet.webp','Cabinet systems','When one battery<br><em>isn\'t enough</em>',''),
   ('ess_cabinet.webp','The range','<em>14</em><br>cabinet models','Low-voltage and high-voltage cabinets'),
   ('diag_lvhv.png','Low voltage',f'{kw("51.2V")}<br><em>16S</em>','EE-48300-16S-CBL · 300 Ah · 15.36 kWh'),
   ('diag_lvhv.png','High voltage',f'{kw("153.6V")}<br><em>48S</em>','EE-153100-48S-CBH · 100 Ah · 15.36 kWh'),
   ('ess_cabinet.webp','Why it matters','Higher voltage,<br><em>lower current</em>','Same power, about a third of the current')]),
 'portal': R_('energy.eementor.co/blogs/news/what-to-expect-when-you-order-documents-warranty-portal','Read the guide','After you order','Documents,<br><em>tracking, warranty</em>',['Serial + QR label','Test report','12-month warranty'],'diag_docs.png','What document do you always ask suppliers for? Tell us in the comments',False,[
   ('diag_docs.png','After you order','What happens<br><em>next?</em>',''),
   ('hero_pack.webp','Every battery','Serial number<br><em>&amp; QR label</em>','Production data and test results recorded per serial'),
   ('diag_docs.png','Every shipment','A test<br><em>report</em>','Batch and date-code traceable'),
   ('packs_48v52v.png','Customer portal','Documents<br><em>online</em>','Invoices, packing list and model documents'),
   ('hero_pack.webp','Warranty','Register<br><em>12 months</em>','Online, from the same portal')]),
 'cake': R_('energy.eementor.co/pages/custom-battery-packs','Start a project','Our 2026 cake','Five candles<br><em>for 2026</em>',['Studio','19 applications','Portal'],'diag_cake.png','What was your biggest win of 2026? Tell us in the comments',True,[
   ('diag_cake.png','Trend','Our 2026<br><em>accomplishment cake</em>',''),
   ('diag_studio.png','Candle one','Battery<br><em>Design Studio</em>','Design your pack in 3D, in your browser'),
   ('app_robots.jpg','Candle two','19<br><em>applications</em>','From drones to forklifts, each with its own page'),
   ('diag_prismatic.png','Candle three',f'Prismatic<br><em>{kw("LiFePO4")}</em>','EVE LF280K and LF304, now in the Studio'),
   ('diag_docs.png','Candle four','Customer<br><em>portal</em>','Documents, tracking and warranty online')]),
 'quote27': R_('energy.eementor.co/pages/custom-battery-packs','Request a quote','Start 2027 with a quote','Five things,<br><em>one request</em>',['Reply in 24–48 h','No prototype MOQ','Up to 5 files'],'diag_5things.png','What are you building in 2027? Tell us in the comments',False,[
   ('diag_5things.png','New year, new project','Five things<br><em>to send us</em>',''),
   ('diag_5things.png','One and two','Voltage<br><em>&amp; capacity</em>','Or the runtime you need'),
   ('diag_5things.png','Three','Continuous<br><em>&amp; peak current</em>','What your load really draws'),
   ('diag_5things.png','Four and five','Size,<br><em>interface</em>','Space limits, connector and communication'),
   ('ds_pack.png','Files','Attach<br><em>drawings</em>','Up to 5 files: drawings, datasheets, photos')]),
}
_EL = '/home/claude/claude/tts/out'
for _n, _r in REELS.items():
    for _i, _s in enumerate(_r['scenes']):
        _s['vo'] = [('file', f'{_EL}/will_{_n}/s{_i+1}.mp3', 1.0)]
    _r['end_vo'] = [('file', f'{_EL}/will_{_n}/end.mp3', 1.0)]
