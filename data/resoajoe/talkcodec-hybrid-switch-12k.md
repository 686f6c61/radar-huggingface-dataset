# resoajoe/talkcodec-hybrid-switch-12k

## Resumen

`resoajoe/talkcodec-hybrid-switch-12k` es un códec de vídeo orientado a talking heads y a bitrates extremadamente bajos, publicado por el usuario `resoajoe` bajo licencia MIT. Propone un esquema híbrido de dos modos: el modo 0 codifica cuadros estables de hablante con 24 bytes por cuadro (5,76 kbps) mediante un "personal codec", mientras que el modo 1 realiza una actualización de clave dinámica en formato WebP cuando el emisor detecta oclusiones o caídas de PSNR. El modelo se distribuye como grafo ONNX de 1,43 MB (encoder y decoder de referencia basados en `akiyo`).

La relevancia práctica del proyecto está en su comparativa publicada frente a `ffmpeg libx264`: sobre cuatro vídeos humanos reales de Xiph.org, el modelo reporta una media de 29,62 dB de PSNR y 0,8501 de SSIM con 20,0 kbps, frente a 25,23 dB con 21,4 kbps de `libx264` a objetivo 15k y 28,12 dB con 35,7 kbps a objetivo 30k. El repositorio no incluye pesos de un modelo de lenguaje ni una arquitectura transformer: se trata de un artefacto de compresión de vídeo.

No hay datos publicados sobre idiomas, contexto, cuantización ni benchmarks estándar de IA (MMLU, HumanEval, GSM8K). La información disponible se limita a la model card, los tags y los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec de vídeo híbrido de dos modos (personal codec + refresco de clave WebP dinámico), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (bundle de 1,43 MB, encoder y decoder de referencia) |

Otros datos del repositorio: tamaño del repo 0,0 GB, 0 descargas y 0 likes en el momento de la consulta; fecha de creación y actualización 2027-01-01.

## Arquitectura y entrenamiento

La model card describe un esquema de conmutación automática entre dos modos de codificación. El modo 0 es un "personal codec" que envía 24 bytes por cuadro (5,76 kbps) en cuadros estables de hablante. El modo 1 es un refresco de clave dinámico en WebP que se activa en el lado del emisor cuando se detectan oclusiones o caídas de PSNR, como ocurre en `suzie` al acercar un teléfono a la cara o en `mother_daughter` por movimiento de dos personas. No se detalla la arquitectura interna de la red ni el proceso de entrenamiento: no se indican número de tokens, tamaño del dataset, técnicas de ajuste (RLHF, DPO) ni detalles de atención o decodificación especulativa.

El proyecto se presenta como "Wave 9.3 (Zero Synthetic Warps — 4 Real Xiph.org Human Videos)", lo que indica que la evaluación se realizó con cuatro vídeos humanos reales de Xiph.org sin warps sintéticos. La metodología declarada es de onboarding con el primer 75 % de los cuadros y evaluación estricta sobre el 25 % final, no visto. El parity reportado del bundle ONNX es 4,77e-06.

## Capacidades

- Compresión de vídeo de talking heads a bitrates ultra bajos (aproximadamente 12 a 32 kbps según el vídeo).
- Conmutación automática entre modo personal (5,76 kbps) y refresco de clave WebP ante oclusiones.
- Codificación de vídeo de una y dos personas (`akiyo`, `claire`, `mother_daughter`, `suzie`).
- Ejecución mediante ONNX, con encoder y decoder de referencia incluidos en un bundle de 1,43 MB.
- Evaluación con métricas objetivas de calidad: PSNR y SSIM.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Videollamada de banda extremadamente estrecha: el modo 0 mantiene un hablante estable con 24 bytes por cuadro, adecuado para enlaces de 5 a 10 kbps donde un códec convencional degradaría demasiado la imagen.
- Transmisión satelital o enlace móvil degradado: la conmutación a refresco WebP permite recuperar la imagen tras oclusiones o movimiento sin reservar ancho de banda constante.
- Sistemas de vigilancia o telepresencia con presupuesto de red muy limitado: el códec reduce el coste de almacenamiento y transmisión a decenas de kbps por flujo.
- Integración en pipelines ONNX existentes: el bundle de 1,43 MB puede cargarse en runtimes ONNX sin dependencias de un framework de vídeo completo.
- Investigación en compresión personalizada: sirve como referencia reproducible para comparar codecs híbridos frente a `libx264` en el rango de 10 a 40 kbps.
- Prototipado de codecs basados en avatares o talking heads: los resultados por vídeo permiten calibrar umbrales de conmutación de modo según PSNR.

## Benchmarks y rendimiento

La model card publica una comparativa frente a `ffmpeg libx264` con objetivos de 15k y 30k sobre cuatro vídeos reales de Xiph.org:

| Vídeo | talkcodec-hybrid-switch-12k | libx264 (objetivo 15k) | libx264 (objetivo 30k) |
|---|---:|---:|---:|
| `akiyo` | 31,30 dB (0,9210 SSIM) a 13,8 kbps (2 refrescos) | 24,61 dB a 20,5 kbps | 27,65 dB a 34,4 kbps |
| `claire` | 30,30 dB (0,8615 SSIM) a 12,3 kbps (3 refrescos) | 25,73 dB a 20,8 kbps | 28,75 dB a 35,1 kbps |
| `mother_daughter` | 28,60 dB (0,8048 SSIM) a 22,0 kbps (6 refrescos) | 25,90 dB a 20,5 kbps | 28,44 dB a 34,4 kbps |
| `suzie` | 28,29 dB (0,8130 SSIM) a 31,8 kbps (6 refrescos) | 24,67 dB a 23,9 kbps | 27,63 dB a 38,9 kbps |
| Media de los 4 vídeos | 29,62 dB (0,8501 SSIM) a 20,0 kbps | 25,23 dB a 21,4 kbps | 28,12 dB a 35,7 kbps |

Márgenes declarados: +4,39 dB sobre `libx264` a 1,07 veces el bitrate, y +1,51 dB frente a `libx264` a 1,79 veces el bitrate.

No se han publicado resultados de benchmarks de IA (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El bundle ONNX ocupa 1,43 MB, por lo que la inferencia es viable en CPU sin GPU dedicada.
- No se publican requisitos de VRAM ni de memoria RAM; por el tamaño del artefacto, el consumo de memoria debe ser bajo, pero no hay cifras oficiales.
- No se especifican GPU recomendadas ni compatibilidad con modelos concretos (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: runtime ONNX (ONNX Runtime u otro compatible). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card solo reporta tasas de bits (13,8 a 31,8 kbps según el vídeo) y número de refrescos (2 a 6).

## Comparativa con modelos similares

| Modelo | Tipo | Bitrate / tamaño | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resoajoe/talkcodec-hybrid-switch-12k` | Códec híbrido ONNX de dos modos | 20,0 kbps de media; bundle 1,43 MB | 29,62 dB PSNR y 0,8501 SSIM de media en 4 vídeos | MIT | Hugging Face |
| `ffmpeg libx264` (objetivo 15k) | Códec estándar de vídeo | 21,4 kbps de media | 25,23 dB de media | Licencia de FFmpeg / x264 (no MIT) | Ampliamente disponible |
| `ffmpeg libx264` (objetivo 30k) | Códec estándar de vídeo | 35,7 kbps de media | 28,12 dB de media | Licencia de FFmpeg / x264 (no MIT) | Ampliamente disponible |

La comparativa se limita a estos tres elementos porque la información disponible no incluye otros codecs comparables evaluados en el mismo conjunto de vídeos.

## Limitaciones y advertencias

- El repositorio muestra 0 descargas y 0 likes, y un tamaño de 0,0 GB con bundle declarado de 1,43 MB: conviene verificar la integridad y el contenido real de los ficheros antes de usarlo.
- La evaluación se limita a cuatro vídeos de Xiph.org con resolución y condiciones concretas; no hay evidencia de generalización a otros contenidos, resoluciones o escenas.
- El modo personal asume cuadros estables de hablante; en escenas con movimiento intenso, el número de refrescos aumenta y el bitrate sube hasta 31,8 kbps en `suzie`.
- No se documentan sesgos, comportamiento multilingüe ni robustez ante entradas fuera de distribución.
- No se detalla el proceso de entrenamiento ni la procedencia de los datos, lo que dificulta auditar posibles sesgos del modelo subyacente.
- La licencia MIT permite uso comercial, pero no se especifican patentes de terceros asociadas a los códecs o a WebP/VP8 que pudieran aplicar.
- No hay garantías de calidad subjetiva (MOS) ni evaluación perceptual más allá de PSNR y SSIM.
- Al ser un artefacto de compresión de vídeo, no debe emplearse como modelo de lenguaje ni para tareas de razonamiento, generación de texto o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/resoajoe/talkcodec-hybrid-switch-12k
- Vídeos de referencia Xiph.org: https://media.xiph.org/video/derf/
- FFmpeg (herramienta comparada): https://ffmpeg.org/
- ONNX: https://onnx.ai/
