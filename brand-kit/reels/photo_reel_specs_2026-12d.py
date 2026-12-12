kw = lambda t: f'<span style="text-transform:none">{t}</span>'
def R_(url,button,ek,eh,chips,eimg,note,ai,scenes): return dict(url=url,button=button,end_kicker=ek,end_h=eh,end_chips=chips,end_img=eimg,note=note,ai=ai,scenes=[dict(img=a,k=b,h=c,s=d) for a,b,c,d in scenes])
REELS = {
 'compact': R_('energy.eementor.co/pages/deep-cycle-batteries','Choose a model',f'Compact {kw("LiFePO4")}',f'{kw("6.4V")} &amp; {kw("12.8V")},<br><em>small and light</em>',['4Ah to 30Ah','Type-C on selected models','Up to 4S4P'],'deep_compact5.webp','What would you power with a small one? Tell us in the comments',True,[
   ('deep_compact3.webp',f'Compact {kw("LiFePO4")}','Small battery,<br><em>big job</em>',''),
   ('deep_compact5.webp','Two voltages',f'{kw("6.4V")} and<br><em>{kw("12.8V")}</em>','Nine models from 4Ah to 30Ah'),
   ('deep_compact3.webp','Weight','From<br><em>0.25 kg</em>','EE-LFP0604 · 6.4V 4Ah'),
   ('deep_compact5.webp','Charging','Type-C<br><em>charging</em>','On selected models'),
   ('deep_compact3.webp','Where they go','Ride-on cars,<br><em>alarms, fish finders</em>','Emergency lights, weather stations, ham radio, mini UPS')]),
 'bms': R_('energy.eementor.co/pages/custom-battery-packs','Request a review','Battery management system','The pack\'s<br><em>quiet guardian</em>',['Protection','Balancing','CAN · RS485 · UART'],'li_exploded_52v.jpg','Which interface does your system use? Tell us in the comments',False,[
   ('li_exploded_52v.jpg','Battery management','What does<br><em>the BMS do?</em>',''),
   ('diag_bms.png','Protection','Stops<br><em>the extremes</em>','Over-charge, over-discharge, over-current, short circuit'),
   ('diag_bms.png','Temperature','Watches<br><em>the heat</em>','Temperature protection'),
   ('li_open_52v.jpg','Balancing','Keeps cells<br><em>in step</em>','Cell balancing across the series groups'),
   ('connectors.jpg','Communication','Talks to<br><em>your system</em>','CAN, RS485, UART, SMBus or Bluetooth')]),
 'table': R_('energy.eementor.co/pages/custom-battery-packs','Request a review','What we bring to the table','Our side<br><em>of the table</em>',['Named cells','QC report','No prototype MOQ'],'hero_pack.webp','What do you bring to the table? Tell us in the comments',False,[
   ('hero_pack.webp','Trend','What we bring<br><em>to the table</em>',''),
   ('cell_p42a.jpg','Named cells','Genuine,<br><em>named cells</em>','Samsung, LG, Molicel, Murata, Panasonic, EVE'),
   ('diag_docs.png','Every shipment','A QC<br><em>report</em>','With batch and date-code traceability'),
   ('lipo_unwrapped.jpg','Prototypes','No<br><em>minimum order</em>','Order the units your testing needs'),
   ('diag_studio.png','Design tool','Battery<br><em>Design Studio</em>','Design your pack in 3D, in your browser')]),
 'eskate': R_('energy.eementor.co/pages/electric-skateboard','Request a review','Board batteries','Big power,<br><em>flat pack</em>',['Flat layouts','High-drain cells','Bluetooth / UART'],'app_eskate.jpg','Board or e-foil: what do you ride? Tell us in the comments',True,[
   ('app_eskate.jpg','Skateboards &amp; e-foils','Big power,<br><em>flat space</em>',''),
   ('cell_40t.jpg','High-drain cells','Made for<br><em>acceleration</em>','Selected for your continuous and peak current'),
   ('app_eskate.jpg','Flat layout','Shaped to<br><em>your deck</em>','Cells arranged to the height and shape of your enclosure'),
   ('cell_p42a.jpg','Range','Range or<br><em>ride time</em>','Capacity sized from your consumption'),
   ('app_eskate.jpg','Smart','Data to<br><em>your remote</em>','Bluetooth or UART where your remote or app needs it')]),
 'lights': R_('energy.eementor.co/pages/deep-cycle-batteries','Choose a model','Holiday lights, off-grid',f'≈ <em>25 hours</em><br>at {kw("50 W")}',['12.8V 100Ah','1,280 Wh','Example values'],'diag_lights.png','How many hours would your lights need? Tell us in the comments',True,[
   ('diag_lights.png','Holiday lights','Lights on,<br><em>no socket?</em>',''),
   ('ess_smart.webp','One battery',f'{kw("12.8V")} · {kw("100Ah")}<br><em>= {kw("1,280 Wh")}</em>','LiFePO4 with 100% usable capacity'),
   ('diag_lights.png','The lights',f'<em>{kw("50 W")}</em><br>of LEDs','Example load'),
   ('diag_lights.png','The math','About<br><em>25 hours</em>','1,280 Wh ÷ 50 W, before converter losses'),
   ('ess_smart.webp','Check it','Charge level<br><em>on your phone</em>','Smart models with Bluetooth or Wi-Fi')]),
}
_EL = '/home/claude/claude/tts/out'
for _n, _r in REELS.items():
    for _i, _s in enumerate(_r['scenes']):
        _s['vo'] = [('file', f'{_EL}/will_{_n}/s{_i+1}.mp3', 1.0)]
    _r['end_vo'] = [('file', f'{_EL}/will_{_n}/end.mp3', 1.0)]
