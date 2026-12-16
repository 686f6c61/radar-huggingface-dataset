# rigstudio/ffmpeg-source

## Resumen

`rigstudio/ffmpeg-source` no es un modelo de inteligencia artificial, sino un repositorio de cumplimiento de licencia publicado por Blackwhip Private Limited (responsable de la aplicación Editrig). Contiene el código fuente completo correspondiente de las bibliotecas FFmpeg que la aplicación distribuye en su instalador para Linux x64, tal y como exige la GNU Lesser General Public License (LGPL) v2.1 o posterior.

El repositorio aloja el tarball oficial de FFmpeg 8.1.3 sin modificar, su firma GPG, el script de compilación empleado por Editrig (`build/build-ffmpeg-linux.sh`), el registro de build con los commits exactos de cada biblioteca dependiente y los textos de licencia. No incluye pesos, tokenizadores ni código de inferencia: es exclusivamente material de cumplimiento legal y reproducibilidad de build.

Su relevancia es de tipo legal y de ingeniería de software, no de IA: permite a terceros reconstruir las bibliotecas LGPL que Editrig enlaza dinámicamente y sustituirlas en la carpeta de instalación, algo obligatorio bajo LGPL. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0.0 GB según los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es código fuente de FFmpeg 8.1.3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | LGPL-2.1 or later (etiqueta `lgpl-2.1`) |
| Formato de pesos | no disponible (archivos: `ffmpeg-8.1.3.tar.xz`, `ffmpeg-8.1.3.tar.xz.asc`, `build/build-ffmpeg-linux.sh`, `build/ffmpeg-n8.1.3-editrig-linux64-lgpl-shared.build.json`, `licenses/LGPL-2.1.txt`, `licenses/FFmpeg-LICENSE.md`) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Contiene el código fuente de FFmpeg 8.1.3, una biblioteca multimedia en C que implementa demuxers, decodificadores, filtros y muxers para audio y vídeo. El tarball procede de `ffmpeg.org/releases` sin modificar y está verificado contra la clave de firma de release de FFmpeg (`FCF9 86EA 15E6 E293 A564 4F10 B432 2F04 D676 58D8`, firma `ffmpeg-8.1.3.tar.xz.asc`).

El build que cubre el repositorio es `ffmpeg-n8.1.3-editrig-linux64-lgpl-shared.tar.xz` (Linux x64, distribuido en el instalador de Editrig, SHA-256 `597d13b5e19b72678b03378febf17138c70e2a0c297fbd3145c772fe48d63d1e`, 17.478.776 bytes). El script `build/build-ffmpeg-linux.sh` descarga el tarball, comprueba su firma, obtiene cada biblioteca en el commit fijado y falla si una etiqueta se ha movido. No se habilitan componentes GPL ni nonfree (`--enable-gpl`, `--enable-nonfree`, `--enable-version3` desactivados) y no hay encoder software de H.264 ni HEVC (sin libopenh264, libx264 ni libx265). Las bibliotecas incluidas (zlib, libvpx, SVT-AV1, libaom, Opus, dav1d, libwebp, libvpl, libdrm, libva, AMF y nv-codec-headers) están bajo licencias permisivas y sus fuentes se referencian por commit en el script de build.

## Capacidades

- Distribución del código fuente correspondiente de FFmpeg 8.1.3 bajo LGPL v2.1 o posterior, cumpliendo la obligación de la LGPL para bibliotecas enlazadas dinámicamente.
- Reproducibilidad de build: script `build/build-ffmpeg-linux.sh` con todas las opciones de `configure` y los tags y commits de cada biblioteca dependiente.
- Verificación criptográfica: tarball oficial, firma `.asc` y SHA-256 documentados.
- Registro de build en JSON (`build/ffmpeg-n8.1.3-editrig-linux64-lgpl-shared.build.json`) con fuente FFmpeg y commits de dependencias.
- Textos de licencia incluidos (`licenses/LGPL-2.1.txt`, `licenses/FFmpeg-LICENSE.md`).
- No ofrece generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Cumplimiento legal de la LGPL: una empresa que distribuye una aplicación de escritorio que enlaza dinámicamente FFmpeg debe publicar el código fuente correspondiente; este repositorio sirve como referencia de cómo documentar tarball, firma, script de build y registro de dependencias.
- Reconstrucción de las bibliotecas FFmpeg: un usuario de Editrig puede ejecutar `build/build-ffmpeg-linux.sh` en Linux x64 para generar sus propias bibliotecas LGPL y sustituirlas en la carpeta de instalación de la aplicación.
- Auditoría de licencias en una cadena de suministro de software: el registro JSON y la lista de bibliotecas permisivas permiten verificar que no se han habilitado componentes GPL o nonfree.
- Verificación de integridad de artefactos: los SHA-256 y la firma GPG permiten comprobar que el tarball de FFmpeg 8.1.3 no ha sido alterado antes de compilarlo.
- Referencia para equipos de ingeniería de build: el script muestra cómo fijar tags y commits de dependencias (libvpx, SVT-AV1, libaom, Opus, dav1d, libwebp, libvpl, libdrm, libva, AMF, nv-codec-headers) y fallar si una etiqueta se mueve.
- Distribución en medio físico: el autor indica que se puede solicitar una copia del código fuente en medio físico abriendo una discusión en el repositorio, práctica habitual para cumplir la LGPL en distribuciones binarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable; no hay métricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no es un modelo de IA.
- GPU recomendadas: no aplica para inferencia de un modelo. El build de FFmpeg enlaza con librerías de aceleración por hardware (libvpl, libva, libdrm, AMF y nv-codec-headers), por lo que la compilación y el uso de los códecs acelerados dependen de la GPU y de los drivers del sistema (Intel Quick Sync/oneVPL, VA-API en Linux, AMD AMF, NVIDIA NVDEC/NVENC vía nv-codec-headers).
- Cabe en consumer GPU: no aplica como modelo; el uso de aceleración por hardware en FFmpeg es compatible con GPUs de consumo con los drivers adecuados.
- Opciones de despliegue: compilación mediante `build/build-ffmpeg-linux.sh` en Linux x64; sustitución de las bibliotecas compartidas en la carpeta de instalación de Editrig. No hay despliegue con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo.
- Latencia y throughput: no disponibles; dependen del códec, la resolución y el hardware, y no se documentan en el repositorio.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el repositorio no es un modelo de IA, sino un paquete de código fuente para cumplimiento de LGPL. Como referencia de la categoría (repositorios de cumplimiento de licencia de FFmpeg en Hugging Face), no se dispone de datos de alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de visión: no debe evaluarse ni desplegarse como tal.
- El repositorio solo cubre el build `ffmpeg-n8.1.3-editrig-linux64-lgpl-shared.tar.xz` para Linux x64; no hay builds para Windows, macOS ni ARM en la información disponible.
- No se habilitan componentes GPL ni nonfree, y no hay encoder software de H.264 ni HEVC (sin libopenh264, libx264 ni libx265); si se necesita codificación H.264/HEVC por software, este build no la proporciona.
- La licencia LGPL-2.1 o posterior impone obligaciones de redistribución del código fuente correspondiente y de permitir la relinkación; el uso comercial de FFmpeg bajo LGPL es posible, pero el software propietario que lo enlaza debe cumplir esas obligaciones.
- El código propietario de Editrig es separado y de código cerrado; el repositorio no lo incluye ni lo licencia.
- Los metadatos de Hugging Face muestran 0 descargas, 0 likes y tamaño de repo 0.0 GB, lo que sugiere que los archivos pueden no estar cargados o que el repositorio es meramente referencial; conviene verificar la presencia real de los archivos antes de depender de él.
- No hay información sobre idiomas soportados ni sobre pipeline, ya que no aplica a un repositorio de código fuente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rigstudio/ffmpeg-source
- Sitio de Editrig: https://editrig.app
- Releases oficiales de FFmpeg (origen del tarball `ffmpeg-8.1.3.tar.xz`): https://ffmpeg.org/releases
- Clave de firma de release de FFmpeg: `FCF9 86EA 15E6 E293 A564 4F10 B432 2F04 D676 58D8` (firma `ffmpeg-8.1.3.tar.xz.asc`)
- Texto de la licencia LGPL 2.1: incluido en el repositorio como `licenses/LGPL-2.1.txt`
- Licencia de FFmpeg: incluida en el repositorio como `licenses/FFmpeg-LICENSE.md`
