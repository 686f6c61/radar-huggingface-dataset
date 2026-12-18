# open-edge-platform/gemma-3-4b-it-int4-ov-dls

## Resumen

`open-edge-platform/gemma-3-4b-it-int4-ov-dls` es una distribucion pre-cuantizada en INT4 y exportada a OpenVINO IR del modelo vision-lenguaje Gemma 3 4B Instruct de Google, publicada por Intel (open-edge-platform) como artefacto de ejemplo para descripcion de video en entornos de ciudad inteligente. No es un modelo nuevo: es un empaquetado de despliegue orientado a inferencia en hardware Intel (CPU, GPU integrada y NPU) mediante OpenVINO GenAI y DLStreamer, sin necesidad de exportar ni cuantizar localmente.

El caso de uso principal es la generacion de descripciones en lenguaje natural de flujos de video de trafico urbano: el modelo recibe fotogramas y un prompt textual y produce subtitulos continuos sobre vehiculos, peatones y circulacion. La relevancia practica reside en que ofrece un VLM de 4B parametros en INT4 ejecutable en equipos de borde, lo que permite desplegar analitica visual conversacional sin GPU de datacenter.

El repositorio tiene 65 descargas y 0 likes en el momento de la consulta, un tamano reportado de 0.0 GB (los pesos se descargan mediante un script desde repositorios gated de OpenVINO) y licencia MIT para el empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), base Gemma 3 4B Instruct de Google |
| Parametros totales | 4B (heredados del modelo base `google/gemma-3-4b-it`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 (weight-compressed); artefacto NPU optimizado adicional (`gemma-3-4b-it-int4-cw-ov`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (empaquetado); el modelo base Gemma 3 tiene su propia licencia de Google |
| Formato de pesos | OpenVINO IR (pre-exportado, sin exportacion local) |
| Motor de inferencia | OpenVINO GenAI; DLStreamer |
| Hardware soportado | OpenVINO GenAI: GPU, CPU, NPU; DLStreamer: GPU, CPU |
| Tarea | Image-text-to-text; descripcion libre de video mediante prompt en lenguaje natural |
| Libreria | openvino |
| Tamano del repo | 0.0 GB (descarga via script desde repos gated) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 4B Instruct de Google, un transformer multimodal que combina un codificador de vision con un modelo de lenguaje para tareas de comprension imagen-texto. Esta distribucion concreta no aporta entrenamiento nuevo: aplica cuantizacion INT4 con compresion de pesos sobre el checkpoint original y lo exporta a OpenVINO IR para ejecucion con OpenVINO GenAI y DLStreamer.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas de esta variante mas alla de la cuantizacion INT4 y la optimizacion para NPU del artefacto alternativo. El flujo de trabajo documentado incluye un script `export_and_quantize.sh` que descarga los artefactos pre-exportados desde los repositorios gated `OpenVINO/gemma-3-4b-it-int4-ov` (CPU/GPU) y `OpenVINO/gemma-3-4b-it-int4-cw-ov` (NPU).

## Capacidades

- Generacion de texto descriptivo a partir de imagenes y fotogramas de video (image-text-to-text).
- Descripcion zero-shot de eventos en video: vehiculos, peatones, flujo de trafico y actividad en cruces.
- Respuesta a prompts en lenguaje natural sobre contenido visual (visual question answering conversacional sobre camaras en directo).
- Procesamiento de video en streaming con generacion periodica de subtitulos y superposicion de banner de caption sobre los fotogramas.
- Ejecucion en CPU, GPU y NPU mediante OpenVINO GenAI, y en CPU/GPU mediante DLStreamer.
- Capacidades multilingues limitadas al ingles segun la metadata del repositorio.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo procesa el flujo de una camara de trafico y genera descripciones continuas de vehiculos, peatones y circulacion, lo que permite indexar y buscar eventos en video mediante texto.
- Triaje de incidentes: ante escenas anormales en la calle, el modelo produce una descripcion textual automatica que se puede enrutar a operadores para priorizar la intervencion.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, util para informes periodicos sin etiquetado manual.
- Asistencia a operadores: preguntas y respuestas visuales en tiempo real sobre camaras en directo, de modo que un operador consulte en lenguaje natural que ocurre en una interseccion.
- Despliegue en borde sin datacenter: al ejecutarse en INT4 sobre CPU, GPU integrada o NPU con OpenVINO, es adecuado para equipos de campo con restricciones termicas y de consumo.
- Prototipado de pipelines de video con DLStreamer: el repositorio incluye un video de ejemplo de 10 segundos y scripts listos para ejecutar, lo que acelera la validacion de integraciones de analitica visual.
- Generacion de subtitulos y metadatos para archivos de video: descripcion automatica de clips para accesibilidad o catalogacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; al tratarse de un modelo de 4B parametros en INT4, la huella de pesos es del orden de pocos GB, aunque la cifra exacta no se documenta.
- Hardware soportado oficialmente: OpenVINO GenAI en GPU, CPU y NPU; DLStreamer en GPU y CPU.
- NPU: requiere el artefacto especifico `OpenVINO/gemma-3-4b-it-int4-cw-ov` y seleccionar `DEVICE = "NPU"` en `openvino_sample.py`.
- GPU de consumo: no se especifican modelos concretos (RTX, Arc, etc.) en la informacion proporcionada.
- Opciones de despliegue: OpenVINO GenAI (Python, `openvino_genai`) y DLStreamer (imagen oficial 2026.2.0 o build nativo enlazado a OpenVINO 2026.4.1).
- Requisitos de software: Python 3.11+, FFmpeg para transcodificar el video de ejemplo, drivers de dispositivo y dependencias Python de OpenVINO/DLStreamer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `open-edge-platform/gemma-3-4b-it-int4-ov-dls` (este) | 4B | No disponible | OpenVINO IR INT4 | MIT (empaquetado) | Hugging Face, repos gated para pesos |
| `OpenVINO/gemma-3-4b-it-int4-ov` | 4B | No disponible | OpenVINO IR INT4 | Segun modelo base | Hugging Face (gated) |
| `OpenVINO/gemma-3-4b-it-int4-cw-ov` | 4B | No disponible | OpenVINO IR INT4 (optimizado NPU) | Segun modelo base | Hugging Face (gated) |
| `google/gemma-3-4b-it` | 4B | No disponible | PyTorch/safetensors | Licencia Gemma 3 | Hugging Face |

La diferencia entre las tres variantes OpenVINO es el objetivo de hardware (CPU/GPU frente a NPU) y el envoltorio de ejemplo; todas derivan del mismo modelo base de Google.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al heredar el comportamiento de Gemma 3 4B, pueden persistir sesgos del modelo base.
- Riesgo de alucinacion: como todo VLM, puede describir objetos o eventos inexistentes en el fotograma; en vigilancia y triaje de incidentes conviene validacion humana.
- Limitaciones de idioma: la metadata declara solo ingles; las descripciones y prompts en otros idiomas pueden degradarse.
- Restricciones de licencia: el empaquetado es MIT, pero el modelo base Gemma 3 tiene su propia licencia de Google que debe revisarse para uso comercial; ademas, los repositorios de pesos de OpenVINO estan gated y requieren aceptar condiciones y autenticacion con `hf auth login`.
- Dependencia de hardware Intel: la ejecucion optimizada presupone OpenVINO y, para NPU, el artefacto especifico; DLStreamer no soporta NPU en este ejemplo.
- Contexto y ventana de video: no se documenta la longitud de contexto ni el numero de fotogramas por inferencia, lo que limita planificar cargas de streaming.
- Madurez: 65 descargas y 0 likes indican un artefacto de ejemplo poco adoptado; la validacion previa se hizo con un stack de desarrollo RC1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/open-edge-platform/gemma-3-4b-it-int4-ov-dls
- Repositorio de ejemplo: https://huggingface.co/open-edge-platform/gemma-3-4b-it-int4-ov-dls-sample
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Artefacto OpenVINO CPU/GPU: https://huggingface.co/OpenVINO/gemma-3-4b-it-int4-ov
- Artefacto OpenVINO NPU: https://huggingface.co/OpenVINO/gemma-3-4b-it-int4-cw-ov
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- FFmpeg: https://ffmpeg.org/
