# researchbyayan/BioEZ-assets

## Resumen

BioEZ-assets no es un modelo de lenguaje, sino un repositorio de activos de terceros para la aplicacion de escritorio BioEZ, desarrollada por researchbyayan y orientada a biologia y educacion. El repositorio agrupa 33 modelos 3D interactivos de anatomia, organos y celulas en formato GLB (descargados bajo demanda al abrir cada diagrama), archivos de dictado por voz sin conexion basados en whisper.cpp v1.9.6 con el modelo Whisper `tiny.en` cuantizado en q5_1, y binarios `oligotm` y `ntthal` compilados desde primer3 v2.6.1 para termodinamica de cebadores.

Su relevancia tecnica reside en la estrategia de empaquetado: mantiene pequenos los instaladores de BioEZ fijando cada archivo descargado por checksum SHA-256 y revision de commit en `shared/hf-assets-manifest.json`, con archivos direccionados por contenido e historial retenido para no romper versiones antiguas. El repositorio ocupa aproximadamente 0,1 GB y no publica pipeline, idiomas ni licencia unica: los componentes tienen licencias dispares (CC BY 4.0, MIT, GPL-2.0-or-later y 3D Slicer License, seccion B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de activos, no modelo) |
| Parametros totales | no disponible (`ggml-tiny.en-q5_1.bin` es Whisper tiny.en cuantizado q5_1) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q5_1 (modelo de dictado Whisper tiny.en) |
| Idiomas soportados | no disponible (Whisper `tiny.en` es solo ingles) |
| Licencia | other (por componente: CC BY 4.0, MIT, GPL-2.0-or-later, 3D Slicer License seccion B) |
| Formato de pesos | GLB (modelos 3D), tar.gz con `whisper-cli` y `ggml-tiny.en-q5_1.bin`, tar.gz con binarios `oligotm` y `ntthal`, y tarball de codigo fuente de primer3 |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio. Los modelos 3D provienen de BodyParts3D 3.0 y 4.0 (cuatro GLB: cuerpo humano, corazon, esqueleto y musculos), del CCF 3D Reference Object Library v1.2 (v1.1 en glandulas mamarias) de HuBMAP Human Reference Atlas para el cuerpo femenino y los modelos de organos, del SPL Inner Ear Atlas (release 2018-02, `organ-ear.glb`) y de trabajo original BioEZ bajo MIT (celula animal, celula vegetal y bacteria). Los GLB se simplifican y suavizan para BioEZ.

El componente de voz empaqueta `whisper-cli` de whisper.cpp (release v1.9.6, commit `96ec4d9823e9d0211944172da35f9f29134af990`, MIT) junto con `ggml-tiny.en-q5_1.bin` procedente de `ggerganov/whisper.cpp` (commit `5359861c739e955e79d9a303bcbc70fb988958b1`, SHA-256 `c77c5766f1cef09b6b7d47f21b546cbddd4157886b3b5d6d4f709e91e66c7c2b`, MIT). El componente de termodinamica de cebadores compila `oligotm` y `ntthal` desde primer3 v2.6.1 (GPL-2.0-or-later) e incluye el codigo fuente correspondiente en `sources/primer3-v2.6.1.tar.gz` por cumplimiento de la seccion 3 de GPLv2. Plataformas soportadas: `mac-arm64`, `mac-x64`, `windows-x64` y `linux-x64`. Se omite deliberadamente ViennaRNA (`RNAfold`) por los terminos de su licencia `COPYING` al redistribuirse junto a un producto con planes de pago.

## Capacidades

- Descarga bajo demanda de 33 modelos 3D interactivos de anatomia, organos y celulas en GLB al abrir un diagrama.
- Dictado por voz sin conexion en el dispositivo mediante `whisper-cli` y Whisper `tiny.en` cuantizado q5_1.
- Termodinamica local de cebadores: calculo de temperatura de fusion (`oligotm`) y dimerizacion (mostrado como `ntthal`) con primer3 v2.6.1.
- Verificacion de integridad mediante checksum SHA-256 y fijado de revision por commit.
- Archivos direccionados por contenido con retencion de versiones antiguas para compatibilidad con builds previos de BioEZ.
- No dispone de generacion de texto, tool calling, agentes, vision general ni capacidades multilingues.

## Casos de uso

- Visualizacion anatomica educativa: la aplicacion descarga `human-body.glb`, `human-heart.glb`, `human-skeleton.glb` y `human-muscles.glb` al primer acceso, evitando incluir todo el catalogo en el instalador.
- Estudio de organos y celulas en aulas: los GLB de organos de HuBMAP y las celulas animal, vegetal y bacteria permiten diagramas 3D interactivos sin conexion tras la descarga inicial.
- Dictado de notas de laboratorio sin conexion: el archivo `dictation/<target>/<sha256>.tar.gz` incluye `whisper-cli` y `ggml-tiny.en-q5_1.bin`, de modo que la transcripcion ocurre localmente sin enviar audio a un servicio externo.
- Diseno y comprobacion de cebadores en pipelines locales: `oligotm` calcula la temperatura de fusion y `ntthal` evalua estructuras secundarias sin depender de un servidor.
- Distribucion reproducible para equipos de investigacion: el manifest SHA-256 permite auditar exactamente que activos consume cada version de BioEZ.
- Cumplimiento de licencias en productos con planes de pago: el repositorio documenta y acompana los textos legales de cada componente (3D Slicer License, MIT, GPLv2) y omite ViennaRNA para evitar una redistribucion incompatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los GLB son geometria 3D y el modelo de dictado (Whisper tiny.en q5_1) es muy pequeno, adecuado para CPU.
- GPU recomendadas: no disponible; el dictado esta pensado para ejecutarse en el dispositivo, presumiblemente en CPU.
- Cabe en hardware de consumo: no disponible como dato explicito, aunque el modelo cuantizado y `whisper-cli` apuntan a equipos de escritorio sin GPU dedicada.
- Opciones de despliegue: aplicacion de escritorio BioEZ; el componente de voz usa `whisper-cli` de whisper.cpp; los binarios de primer3 son ejecutables independientes (`oligotm`, `ntthal`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje y no se han proporcionado alternativas comparables.

## Limitaciones y advertencias

- Licencias heterogeneas: no existe una licencia unica; cada componente debe cumplirse por separado (CC BY 4.0, MIT, GPL-2.0-or-later y 3D Slicer License, seccion B).
- El modelo de dictado es Whisper `tiny.en`, por lo que la precision en ingles es limitada frente a variantes mayores y no soporta otros idiomas.
- `organ-ear.glb` se licencia para fines educativos y de investigacion; no esta destinado a uso clinico.
- ViennaRNA (`RNAfold`) no se incluye deliberadamente, de modo que las funciones de plegado de ARN no estan cubiertas por este repositorio.
- Los binarios de primer3 estan bajo GPL-2.0-or-later, lo que impone obligaciones de redistribucion de codigo fuente (cubiertas con `sources/primer3-v2.6.1.tar.gz`).
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte no verificados.
- Sin datos de pipeline, idiomas ni benchmarks que permitan evaluar calidad de forma objetiva.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/researchbyayan/BioEZ-assets
- Repositorio de la aplicacion BioEZ: https://github.com/researchbyayan/BioEZ
- BodyParts3D, licencia: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html
- HuBMAP CCF 3D Reference Object Library: https://hubmapconsortium.github.io/ccf/pages/ccf-3d-reference-library.html
- SPL Inner Ear Atlas (Open Anatomy): https://www.openanatomy.org/atlas-pages/atlas-spl-inner-ear.html
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Modelo Whisper cuantizado de referencia: https://huggingface.co/ggerganov/whisper.cpp
- primer3 v2.6.1: https://github.com/primer3-org/primer3/releases/tag/v2.6.1
