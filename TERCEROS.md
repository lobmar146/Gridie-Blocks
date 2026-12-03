# Software de terceros

GrIDIE Blocks se distribuye bajo la [licencia MIT](LICENSE).

**Autores:** Grupo GrIDIE, Facultad de Ciencias Exactas y Naturales, Universidad Nacional de La Pampa.
Desarrollador principal: Martín Lobos. Colaborador: Lucas Díaz. Directores: Gustavo Astudillo y Silvia Bast.
Página oficial: https://gridie.exactas.unlpam.edu.ar/

La licencia MIT cubre solo el código de GrIDIE Blocks. El software de terceros que trae el
repositorio o la app de escritorio conserva su propia licencia:

- `electron/arduino*`, `electron/arduino-cli.exe`: Arduino CLI (GPL-3.0), núcleo Arduino AVR y
  biblioteca Servo (LGPL-2.1), AVR-GCC y AVRDUDE (GPL). Son programas aparte que GrIDIE Blocks
  ejecuta; sus licencias están en esas carpetas.
- `simulador/vendor` y `public/simulador`: ORBE, de Alejandro Wurts (MIT o Apache-2.0),
  https://github.com/orbefab/orbe
- Dependencias npm (Blockly: Apache-2.0; Electron, React, three.js y otras: MIT/ISC): ver la
  licencia de cada paquete.
