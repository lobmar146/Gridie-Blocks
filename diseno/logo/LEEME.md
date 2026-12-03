# Logo de GrIDIE Blocks

La palabra del inicio con "GrID" adentro de un bloque de Blockly, y el ícono con el bloque "Gr" y el LED prendido.

- `gen.py` arma los SVG (`python3 gen.py`, necesita `pip install fonttools` y la fuente Inter ExtraBold).
  Pasa las letras a trazos, así se ven igual en cualquier compu.
- `icono.svg` es la fuente del ícono. Con él se hicieron `public/favicon.ico`, `public/favicon.svg`,
  `public/apple-touch-icon.png`, `public/icono-192.png`, `public/icono-512.png` y `assets/icon.png` / `assets/icon.icns`
  (ícono de la app de escritorio).
- `miniatura.svg` es la imagen de vista previa del link (WhatsApp, redes): solo el logo, exportada a `public/og-image.png` (1200×630).
- `public/logo-gridie-blocks.svg` (inicio) y `public/logo-gridie.svg` (encabezado de los desafíos) salen de `gen.py`.
