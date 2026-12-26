kw = lambda t: f'<span style="text-transform:none">{t}</span>'
def R_(url,button,ek,eh,chips,eimg,note,ai,scenes): return dict(url=url,button=button,end_kicker=ek,end_h=eh,end_chips=chips,end_img=eimg,note=note,ai=ai,scenes=[dict(img=a,k=b,h=c,s=d) for a,b,c,d in scenes])
REELS = {
 'cells': R_('energy.eementor.co/pages/custom-battery-packs','See the cells','Named, genuine cells','Know what\'s<br><em>inside</em>',['Datasheet','SDS / MSDS','Batch traceable'],'cell_40t.jpg','Which cell do you build with most? Tell us in the comments',False,[
   ('cell_40t.jpg','Cells we build with','Every cell<br><em>has a name</em>',''),
   ('cell_mj1.jpg','Energy cell',f'{kw("LG MJ1")}<br><em>{kw("3500 mAh")}</em>',f'18650 · up to 10 A continuous'),
   ('cell_p28a.jpg','High-drain cell',f'{kw("Molicel P28A")}<br><em>{kw("35 A")}</em>','18650 · 2800 mAh'),
   ('cell_40pl.jpg','21700 high-drain',f'{kw("EVE 40PL")}<br><em>{kw("70 A")}</em>','21700 · 4000 mAh'),
   ('cell_ga.jpg','With every pack','Datasheet<br><em>&amp; SDS</em>','For the exact cells used in your pack')]),
 'enclosure': R_('energy.eementor.co/pages/custom-battery-packs','Request a review','Enclosures','Three options,<br><em>your envelope</em>',['PVC','ABS hard plastic','Steel'],'abs_52v.jpg','PVC, ABS or steel: which would your project need? Tell us in the comments',False,[
   ('li_pvc_52v.jpg','Enclosures','Same pack,<br><em>three shells</em>',''),
   ('li_pvc_52v.jpg','Option one','PVC<br><em>wrap</em>','When the pack goes inside your own housing'),
   ('abs_52v.jpg','Option two','ABS<br><em>hard plastic</em>','A hard case of its own'),
   ('li_steel_52v.jpg','Option three','Steel<br><em>case</em>','For mounting on a machine or vehicle'),
   ('lipo_abs.jpg','Fit','Your<br><em>envelope</em>','Fitted to your maximum size, with your connector')]),
 'smart': R_('energy.eementor.co/pages/deep-cycle-batteries','See smart models','Smart LiFePO4','Check it<br><em>from your phone</em>',['Bluetooth / Wi-Fi','RS485 &amp; CAN','25.6V to 51.2V'],'deep_smart3.webp','Would you rather check your battery by app or on a display? Tell us in the comments',True,[
   ('deep_smart3.webp','Smart LiFePO4','How full is<br><em>your battery?</em>',''),
   ('deep_smart3.webp','Monitoring','Bluetooth<br><em>or Wi-Fi</em>',f'Smart {kw("25.6V")} to {kw("51.2V")} models'),
   ('ess_smart.webp','For systems',f'{kw("RS485")}<br><em>&amp; {kw("CAN")}</em>',f'On the {kw("51.2V")} smart models'),
   ('deep_cold5.webp','Cold climates','Self-heating<br><em>&amp; LCD</em>',f'{kw("12.8V")} models, Bluetooth and Wi-Fi optional'),
   ('ess_smart.webp','Where they work','Homes, carts,<br><em>machines</em>','Home storage, golf carts, cleaning machines, telecom backup')]),
 'testing': R_('energy.eementor.co/pages/custom-battery-packs','Request a review','Before production','Tested before<br><em>you scale</em>',['No prototype MOQ','Your validation','Test report'],'diag_test.png','What do you test first on a new battery? Tell us in the comments',True,[
   ('li_open_52v.jpg','Before production','How a custom pack<br><em>is checked</em>',''),
   ('li_open_52v.jpg','Step one','A working<br><em>prototype</em>','Built to the agreed spec, no minimum order'),
   ('diag_test.png','Our checks','Capacity, protection,<br><em>temperature</em>','Before it ships to you'),
   ('packs_48v52v.png','Your checks','Validation in<br><em>your application</em>','Then the specification is locked'),
   ('diag_test.png','Production','Datasheet,<br><em>then batches</em>','A test report with every shipment')]),
 'garden': R_('energy.eementor.co/pages/garden-equipment-batteries','Request a review','Garden &amp; outdoor equipment','Ready for<br><em>spring</em>',['High-drain cells','Outdoor use','Your slide interface'],'app_garden.jpg','Mower, trimmer or blower: what are you building? Tell us in the comments',True,[
   ('app_garden.jpg','Garden equipment','Spring starts<br><em>with a prototype</em>',''),
   ('cell_40pl.jpg','Power','High-drain<br><em>cells</em>','For your continuous and peak discharge'),
   ('app_garden.jpg','Runtime','Sized for<br><em>the job</em>','From motor power and working time per charge'),
   ('abs_52v.jpg','Fit','Your<br><em>interface</em>','Housing, terminals and connector fitted to your equipment'),
   ('li_exploded_52v.jpg','Outdoors','Built for<br><em>the weather</em>','Enclosure and connectors specified for your conditions')]),
}
_EL = '/home/claude/claude/tts/out'
for _n, _r in REELS.items():
    for _i, _s in enumerate(_r['scenes']):
        _s['vo'] = [('file', f'{_EL}/will_{_n}/s{_i+1}.mp3', 1.0)]
    _r['end_vo'] = [('file', f'{_EL}/will_{_n}/end.mp3', 1.0)]
