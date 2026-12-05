kw = lambda t: f'<span style="text-transform:none">{t}</span>'
REELS = {
 'cold': dict(url='energy.eementor.co/pages/deep-cycle-batteries', button='Choose a model', end_kicker='Cold-weather LiFePO4',
  end_h=f'{kw("12.8V")}, built<br><em>for winter</em>', end_chips=['50Ah to 200Ah', 'Self-heating (LCD)', 'Bluetooth / Wi-Fi'], end_img='deep_cold5.webp',
  note='How cold does it get where your battery lives? Tell us in the comments', ai=True,
  scenes=[
   dict(img='deep_cold3.webp', k='Cold-weather LiFePO4', h='Winter is hard<br><em>on batteries</em>', s=''),
   dict(img='deep_cold5.webp', k='Low-temperature', h='Charging<br><em>in the cold</em>', s='Low-temperature charging models'),
   dict(img='deep_cold3.webp', k='Self-heating', h='It warms<br><em>itself up</em>', s='Self-heating on the LCD models'),
   dict(img='deep_cold5.webp', k='At a glance', h='LCD power<br><em>display</em>', s='Bluetooth and Wi-Fi app as options'),
   dict(img='deep_cold3.webp', k='The range', h=f'{kw("50Ah")} to<br><em>{kw("200Ah")}</em>', s='12.8V drop-in models with built-in BMS'),
  ]),
 'tools': dict(url='energy.eementor.co/pages/power-tool-batteries', button='Request a review', end_kicker='Power tool batteries',
  end_h='High current,<br><em>small pack</em>', end_chips=['High-drain cells', 'Fits your interface', 'No prototype MOQ'], end_img='app_powertools.jpg',
  note='Which tool works your batteries hardest? Tell us in the comments', ai=True,
  scenes=[
   dict(img='app_powertools.jpg', k='Power tool batteries', h='Small pack,<br><em>huge current</em>', s=''),
   dict(img='cell_p42a.jpg', k='High-drain cells', h=f'<em>{kw("45 A")}</em> from<br>one cell', s='Molicel P42A · 21700 · 4200 mAh'),
   dict(img='app_powertools.jpg', k='Heat', h='Heavy use<br><em>warms the cells</em>', s='Current limits and temperature protection set for your duty cycle'),
   dict(img='connectors.jpg', k='Interface', h='Fits your<br><em>tool slide</em>', s='Housing, terminals and connector fitted to your interface'),
   dict(img='cell_40t.jpg', k='Platform', h='Your voltage,<br><em>your runtime</em>', s='Series count for your platform, parallel groups for runtime'),
  ]),
 'prismatic': dict(url='energy.eementor.co/pages/battery-design-studio', button='Try the Studio', end_kicker='Battery Design Studio',
  end_h=f'Prismatic {kw("LiFePO4")},<br><em>in 3D</em>', end_chips=['EVE LF280K · 280 Ah', 'EVE LF304 · 304 Ah', 'Up to 24S / 30P'], end_img='diag_prismatic.png',
  note='What would you build with 280 Ah cells? Tell us in the comments', ai=False,
  scenes=[
   dict(img='diag_prismatic.png', k='New in the Studio', h=f'Prismatic<br><em>{kw("LiFePO4")} cells</em>', s=''),
   dict(img='diag_prismatic.png', k='Big cells', h=f'<em>{kw("280 Ah")}</em><br>in one cell', s='EVE LF280K · 3.2 V'),
   dict(img='diag_prismatic.png', k='Even bigger', h=f'<em>{kw("304 Ah")}</em><br>EVE LF304', s='Also 3.2 V nominal'),
   dict(img='diag_prismatic.png', k='16 in series', h=f'{kw("51.2 V")}<br><em>≈ {kw("14.3 kWh")}</em>', s='16 × LF280K · stacked face to face'),
   dict(img='ds_config.png', k='Your own cell', h='Or enter<br><em>your cell data</em>', s='Voltage, capacity, current, size and weight'),
  ]),
 'starter': dict(url='energy.eementor.co/pages/deep-cycle-batteries', button='Choose a model', end_kicker=f'{kw("LiFePO4")} starter batteries',
  end_h='Strong start,<br><em>light weight</em>', end_chips=['Up to 1800A CCA', 'Up to 70% lighter', '2,000+ cycles'], end_img='deep_starter5.webp',
  note='Motorcycle, car, jet ski or mower? Tell us in the comments', ai=True,
  scenes=[
   dict(img='deep_starter3.webp', k='Starter batteries', h='Turn the key.<br><em>It starts.</em>', s=''),
   dict(img='deep_starter5.webp', k='Cranking power', h=f'Up to<br><em>{kw("1800A")} CCA</em>', s='EE-LFP1280SC · 12.8V 80Ah car battery'),
   dict(img='deep_starter5.webp', k='Motorcycles', h=f'<em>{kw("180A")}</em> to<br><em>{kw("700A")}</em> CCA', s='Motorcycle models from 0.6 kg'),
   dict(img='deep_starter3.webp', k='Weight', h='Up to <em>70%</em><br>lighter', s='Compared with lead-acid'),
   dict(img='deep_starter5.webp', k='Life', h=f'<em>{kw("2,000+")}</em><br>cycles', s='Plug-and-play, no activation'),
  ]),
 'unwrap': dict(url='energy.eementor.co/pages/energy-storage', button='See the range', end_kicker='Energy storage',
  end_h='Which one would<br><em>you unwrap?</em>', end_chips=['Drop-in', 'Smart', 'Wall · Portable'], end_img='ess_wall.webp',
  note='Which one would you unwrap? Tell us in the comments', ai=False,
  scenes=[
   dict(img='ess_dropin.webp', k='Gift guide', h='Four boxes.<br><em>Pick one.</em>', s=''),
   dict(img='ess_dropin.webp', k='Box 1 · Drop-in', h=f'{kw("6Ah")} to<br><em>{kw("300Ah")}</em>', s='12V and 24V lead-acid replacement'),
   dict(img='ess_smart.webp', k='Box 2 · Smart', h='Checks in<br><em>on your phone</em>', s='Bluetooth or Wi-Fi monitoring'),
   dict(img='ess_wall.webp', k='Box 3 · Wall-mounted', h=f'Up to <em>15</em><br>in parallel', s='With or without built-in inverter'),
   dict(img='ess_portable.webp', k='Box 4 · Portable', h=f'{kw("12V")}, {kw("9V")}<br><em>&amp; USB</em>', s='Keeps a router running in a power cut'),
  ]),
}
_EL = '/home/claude/claude/tts/out'
for _n, _r in REELS.items():
    for _i, _s in enumerate(_r['scenes']):
        _s['vo'] = [('file', f'{_EL}/will_{_n}/s{_i+1}.mp3', 1.0)]
    _r['end_vo'] = [('file', f'{_EL}/will_{_n}/end.mp3', 1.0)]
