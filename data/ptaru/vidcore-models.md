# ptaru/vidcore-models

## Resumen

VidCore Models es un repositorio de paquetes de modelos opcionales para VidCore, una aplicacion de procesamiento de video para macOS. No se trata de un modelo de lenguaje generativo, sino de una coleccion de tres paquetes de modelos de vision por computador convertidos a CoreML y Metal para tareas de mejora de video: superresolucion (upscaling) y colorizacion. El autor del repositorio es el usuario ptaru, y los pesos originales provienen de proyectos upstream de terceros (CuNNy, FSRCNNX y DDColor).

Cada paquete se distribuye como un archivo Apple Archive (`.aar` con compresion LZFSE) que la aplicacion VidCore descarga bajo demanda desde su menu de ajustes y verifica mediante SHA-256 contra un `manifest.json` antes de instalarlo. El repositorio tiene un tamano de 0,4 GB y no registra descargas ni likes en el momento de la consulta.

La relevancia de este repositorio es acotada: sirve como canal de distribucion de artefactos binarios para una aplicacion concreta, no como modelo reutilizable de forma general. Las licencias son mixtas y heredan las de los proyectos upstream (LGPL-3.0, GPL-3.0 y Apache-2.0), lo que condiciona su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales convolucionales para superresolucion (CuNNy DS/NVL/SOFT, FSRCNNX 8-0-4-1) y colorizacion (DDColor Artistic temporal); convertidas a CoreML y shaders Metal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen como `.mlmodelc` y shaders Metal compilados) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | mixta: LGPL-3.0 (CuNNy), GPL-3.0 (FSRCNNX), Apache-2.0 (DDColor) |
| Formato de pesos | CoreML (`.mlmodelc`) y shaders Metal, empaquetados en Apple Archive (`.aar`, LZFSE) |

## Arquitectura y entrenamiento

Los paquetes incluidos corresponden a arquitecturas convolucionales de vision. CuNNy aporta tres variantes de upscaler (DS, NVL y SOFT) convertidas a CoreML; FSRCNNX 8-0-4-1 se distribuye como shader Metal; y DDColor Artistic temporal es un modelo de colorizacion CoreML acompanado de un shader de refinamiento de croma. Las conversiones se realizan mediante los scripts `Scripts/Rendering/convert-cunny-coreml.py` y `convert-ddcolor-coreml.py`, que reproducen los modelos CoreML a partir de las fuentes upstream.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada, ya que los modelos originales fueron entrenados por sus autores upstream y este repositorio solo contiene las conversiones. No se documentan innovaciones tecnicas adicionales mas alla de la conversion a CoreML y Metal para aceleracion en hardware Apple.

## Capacidades

- Superresolucion de video mediante upscalers CuNNy en tres variantes (DS, NVL, SOFT) ejecutados como modelos CoreML.
- Upscaling mediante FSRCNNX 8-0-4-1 implementado como shader Metal.
- Colorizacion de video con DDColor Artistic temporal, orientada a metraje en blanco y negro.
- Refinamiento de croma mediante un shader complementario que acompana al modelo DDColor.
- Verificacion de integridad de los paquetes mediante SHA-256 antes de la instalacion.
- Descarga bajo demanda desde la interfaz de la aplicacion VidCore.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Restauracion de metraje antiguo en blanco y negro: el paquete DDColor permite colorizar video historico o de archivo dentro de VidCore, con el shader de refinamiento de croma para reducir artefactos de color.
- Mejora de resolucion de video de baja calidad: los upscalers CuNNy (DS, NVL o SOFT) permiten aumentar la resolucion de clips SD a HD o superior, eligiendo la variante segun el equilibrio deseado entre velocidad y calidad.
- Escalado en tiempo real con Metal: el shader FSRCNNX 8-0-4-1 se ejecuta sobre la GPU mediante Metal, adecuado para previsualizacion o procesamiento interactivo en equipos Apple.
- Postproduccion de material de archivo para documentales: combinacion de colorizacion y upscaling para preparar metraje historico antes de su integracion en un montaje.
- Mejora de contenido para redes sociales: upscaling de clips grabados a baja resolucion antes de su publicacion, aprovechando la aceleracion CoreML en Mac.
- Flujos de trabajo locales sin conexion: al descargarse una sola vez y verificarse por hash, los paquetes permiten procesar video en local sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Requiere hardware Apple compatible con CoreML y Metal (Mac con GPU integrada o discreta de Apple, o Apple Silicon).
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el repositorio no especifica modelos de GPU concretos.
- Compatibilidad con GPU de consumo: orientado a hardware Apple; no se documenta soporte para GPU NVIDIA o AMD en este repositorio.
- Opciones de despliegue: integracion exclusiva en la aplicacion VidCore; los modelos se ejecutan via CoreML y shaders Metal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VidCore Models (este repo) | Paquetes de upscaling y colorizacion para VidCore | no disponible | no aplica | Mixta (LGPL-3.0, GPL-3.0, Apache-2.0) | Hugging Face, integrado en VidCore |
| CuNNy (upstream) | Upscaler convolucional | no disponible | no aplica | LGPL-3.0 | GitHub (funnyplanter/CuNNy) |
| FSRCNNX (upstream) | Upscaler convolucional | no disponible | no aplica | GPL-3.0 | GitHub (igv/FSRCNN-TensorFlow) |
| DDColor (upstream) | Colorizacion | no disponible | no aplica | Apache-2.0 | GitHub (piddnad/DDColor) |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Licencias mixtas con componentes GPL-3.0 y LGPL-3.0, lo que impone obligaciones de copyleft y puede restringir su integracion en productos propietarios.
- Los paquetes estan disenados exclusivamente para la aplicacion VidCore y su formato (`.aar` con `.mlmodelc` y shaders Metal) no es directamente reutilizable fuera de ese entorno.
- Dependencia de hardware Apple: CoreML y Metal no se ejecutan en plataformas no Apple.
- Riesgo de artefactos visuales en la colorizacion y el upscaling, inherente a los modelos de vision; no se documentan evaluaciones de calidad en la informacion disponible.
- No se dispone de informacion sobre sesgos, limites de resolucion de entrada o condiciones de uso comercial especificas mas alla de las licencias upstream.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ptaru/vidcore-models
- CuNNy (upstream): https://github.com/funnyplanter/CuNNy
- FSRCNN-TensorFlow (upstream): https://github.com/igv/FSRCNN-TensorFlow
- DDColor (upstream): https://github.com/piddnad/DDColor
