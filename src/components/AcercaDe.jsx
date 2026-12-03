import React from 'react'
import { version } from '../../package.json'
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle
} from '@/components/ui/dialog'

const REPO = 'https://github.com/lobmar146/gridie-blocks'
const LICENCIA = `${REPO}/blob/main/LICENSE`
const WEB = 'https://gridie.exactas.unlpam.edu.ar/'

// Programas y bibliotecas de otros que GrIDIE Blocks usa o trae adentro.
// Cada uno conserva su propia licencia (ver el archivo LICENSE).
const TERCEROS = [
  {
    nombre: 'Blockly',
    para: 'el editor de bloques',
    autor: 'Google y Raspberry Pi Foundation',
    licencia: 'Apache-2.0',
    url: 'https://github.com/RaspberryPiFoundation/blockly'
  },
  {
    nombre: 'ORBE',
    para: 'el simulador (motor, visor 3D y piezas)',
    autor: 'Alejandro Wurts',
    licencia: 'MIT o Apache-2.0',
    url: 'https://github.com/orbefab/orbe'
  },
  {
    nombre: 'Arduino CLI',
    para: 'compilar y subir el programa a la placa',
    autor: 'Arduino',
    licencia: 'GPL-3.0',
    url: 'https://github.com/arduino/arduino-cli'
  },
  {
    nombre: 'Núcleo Arduino AVR y biblioteca Servo',
    para: 'el código que corre en el Arduino Uno',
    autor: 'Arduino y colaboradores',
    licencia: 'LGPL-2.1',
    url: 'https://github.com/arduino/ArduinoCore-avr'
  },
  {
    nombre: 'AVR-GCC y AVRDUDE',
    para: 'las herramientas de compilación y carga',
    autor: 'Free Software Foundation y proyecto AVRDUDE',
    licencia: 'GPL',
    url: 'https://github.com/avrdudes/avrdude'
  },
  {
    nombre: 'Electron',
    para: 'la aplicación de escritorio',
    autor: 'OpenJS Foundation',
    licencia: 'MIT',
    url: 'https://github.com/electron/electron'
  },
  {
    nombre: 'React, Three.js y React Three Fiber',
    para: 'la interfaz y la escena 3D',
    autor: 'Meta, autores de three.js y Poimandres',
    licencia: 'MIT',
    url: 'https://github.com/mrdoob/three.js'
  },
  {
    nombre: 'Radix UI, Tailwind CSS, Lucide y otras',
    para: 'componentes, estilos e íconos',
    autor: 'sus respectivos autores',
    licencia: 'MIT / ISC',
    url: `${REPO}/blob/main/package.json`
  }
]

const Enlace = ({ href, children }) => (
  <a
    href={href}
    target="_blank"
    rel="noreferrer"
    className="text-sky-400 underline-offset-2 hover:underline"
  >
    {children}
  </a>
)

const Seccion = ({ titulo, children }) => (
  <section className="space-y-2">
    <h3 className="text-sm font-semibold uppercase tracking-wide text-gray-400">
      {titulo}
    </h3>
    {children}
  </section>
)

export const AcercaDe = ({ abierto, alCambiar }) => (
  <Dialog open={abierto} onOpenChange={alCambiar}>
    <DialogContent className="flex max-h-[90dvh] max-w-2xl flex-col gap-0 p-0">
      <DialogHeader className="border-b p-5 pr-12 text-left">
        <DialogTitle>Acerca de GrIDIE Blocks</DialogTitle>
        <DialogDescription>Versión {version}</DialogDescription>
      </DialogHeader>
      <div className="space-y-6 overflow-y-auto p-5 text-sm leading-relaxed text-gray-200">
        <Seccion titulo="Qué es">
          <p>
            GrIDIE Blocks es un entorno de programación con bloques para
            Arduino Uno, pensado para el Taller de Introducción a la
            Programación. Esconde los tecnicismos de la electrónica («Encender
            Led» en lugar de digitalWrite) para que el foco esté en las ideas
            de la programación: comandos, procedimientos, repetitivas y
            alternativa condicional. Se puede subir el programa a una placa
            real o probarlo en el simulador, sin placa.
          </p>
        </Seccion>

        <Seccion titulo="Autoría">
          <p>
            <strong>GrIDIE Blocks</strong>. Autores: Grupo GrIDIE, Facultad de
            Ciencias Exactas y Naturales, Universidad Nacional de La Pampa
            (UNLPam).
          </p>
          <dl className="grid grid-cols-[auto_1fr] gap-x-3 gap-y-1">
            <dt className="text-gray-400">Desarrollador principal</dt>
            <dd>Martín Lobos</dd>
            <dt className="text-gray-400">Colaborador</dt>
            <dd>Lucas Díaz</dd>
            <dt className="text-gray-400">Directores</dt>
            <dd>Gustavo Astudillo y Silvia Bast</dd>
          </dl>
          <p>
            Página oficial: <Enlace href={WEB}>{WEB.replace('https://', '').replace(/\/$/, '')}</Enlace>
          </p>
        </Seccion>

        <Seccion titulo="Licencia">
          <p>
            GrIDIE Blocks es software libre bajo la{' '}
            <Enlace href={LICENCIA}>licencia MIT</Enlace>. Cualquiera puede
            usarlo, copiarlo, modificarlo y compartirlo, también dentro de
            otros proyectos, con una sola condición: mantener la mención de
            autoría de GrIDIE Blocks y el texto de la licencia.
          </p>
          <p>
            Se ofrece tal cual, sin garantías de ningún tipo. Los detalles
            están en la licencia.
          </p>
          <p>
            Código fuente: <Enlace href={REPO}>{REPO.replace('https://', '')}</Enlace>
          </p>
        </Seccion>

        <Seccion titulo="Software de terceros">
          <p>
            GrIDIE Blocks se apoya en estos proyectos libres. Gracias a sus
            autores.
          </p>
          <ul className="divide-y divide-gray-700 rounded-md border border-gray-700">
            {TERCEROS.map(t => (
              <li
                key={t.nombre}
                className="flex flex-col gap-0.5 p-3 sm:flex-row sm:items-baseline sm:justify-between sm:gap-4"
              >
                <div>
                  <Enlace href={t.url}>{t.nombre}</Enlace>
                  <span className="text-gray-400"> · {t.para}</span>
                  <div className="text-xs text-gray-400">{t.autor}</div>
                </div>
                <span className="shrink-0 text-xs font-medium text-gray-300">
                  {t.licencia}
                </span>
              </li>
            ))}
          </ul>
        </Seccion>
      </div>
    </DialogContent>
  </Dialog>
)

// Pie de página del inicio: versión, licencia, página oficial y el botón para abrir «Acerca de».
export const PieDePagina = () => {
  const [abierto, setAbierto] = React.useState(false)
  return (
    <footer className="mt-6 flex flex-wrap items-center justify-center gap-x-3 gap-y-1 border-t pt-4 text-center text-xs text-gray-400">
      <span>GrIDIE Blocks v{version}</span>
      <span aria-hidden="true">·</span>
      <span>
        Software libre bajo{' '}
        <Enlace href={LICENCIA}>licencia MIT</Enlace>
      </span>
      <span aria-hidden="true">·</span>
      <button
        type="button"
        onClick={() => setAbierto(true)}
        className="text-sky-400 underline-offset-2 hover:underline"
      >
        Acerca de y licencias
      </button>
      <span aria-hidden="true">·</span>
      <Enlace href={WEB}>Página oficial</Enlace>
      <span aria-hidden="true">·</span>
      <Enlace href={REPO}>Código fuente</Enlace>
      <AcercaDe abierto={abierto} alCambiar={setAbierto} />
    </footer>
  )
}

export default PieDePagina
