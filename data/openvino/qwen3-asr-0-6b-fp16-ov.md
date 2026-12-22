# OpenVINO/Qwen3-ASR-0.6B-fp16-ov

## Resumen

Qwen3-ASR-0.6B-fp16-ov es la conversion a formato OpenVINO IR (Intermediate Representation) del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B, desarrollado originalmente por Qwen (Alibaba) y convertido por el equipo de OpenVINO. El modelo resuelve la tarea de transcripcion de audio a texto (ASR) con un tamano compacto de 0,6 mil millones de parametros, lo que lo hace adecuado para despliegue en CPU y dispositivos con recursos limitados.

La relevancia de esta version radica en su formato OpenVINO, que permite ejecutar inferencia optimizada sobre hardware Intel (CPU, iGPU, NPU) sin necesidad de GPU dedicada, integrandose con Optimum Intel y OpenVINO GenAI. El repositorio ocupa 1,9 GB y los pesos estan en precision fp16. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3-ASR-0.6B; detalles en la model card original) |
| Parametros totales | 0,6 mil millones (segun el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (unica variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation) |

## Arquitectura y entrenamiento

La model card de esta conversion no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original; remite a la model card de Qwen/Qwen3-ASR-0.6B para esa informacion. Lo que si se documenta es que el modelo es un sistema de reconocimiento automatico del habla (pipeline `automatic-speech-recognition`) que procesa audio a 16 kHz y genera texto mediante un procesador multimodal con plantilla de chat, incluyendo etiquetas especiales del tipo `<asr_text>` para delimitar la salida transcrita.

El proceso de conversion a OpenVINO IR no implica reentrenamiento: se trata de una transformacion de los pesos y el grafo computacional para su ejecucion con el runtime de OpenVINO. La conversion es compatible con OpenVINO 2026.5.0 o superior y Optimum Intel 2.4.0 o superior.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en formato de chat multimodal.
- Procesamiento de audio a 16 kHz mediante el procesador `AutoProcessor`.
- Ejecucion en CPU con OpenVINO, sin requerir GPU.
- Integracion con Optimum Intel (`OVModelForSpeechSeq2Seq`) y con OpenVINO GenAI (`ASRPipeline`).
- Generacion con `max_new_tokens` configurable y decodificacion determinista (`do_sample=False` en el ejemplo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes o vision: no disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas en CPU: el modelo puede procesar audio de 16 kHz directamente en CPU mediante OpenVINO, lo que permite desplegar transcripcion en servidores sin GPU o en equipos de sobremesa con Intel.
- Subtitulado de contenido audiovisual en pipelines locales: al ejecutarse en CPU con OpenVINO, puede integrarse en flujos de postproduccion que generan subtitulos sin depender de servicios en la nube.
- Asistentes de voz en dispositivos edge: su tamano de 0,6B y su formato OpenVINO lo hacen viable en dispositivos con NPU o iGPU Intel para dictado y comandos de voz.
- Procesamiento por lotes de grabaciones: el bajo coste computacional en CPU permite transcribir grandes volumenes de audio en segundo plano con OpenVINO GenAI.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en aplicaciones de escritorio o web que corren en hardware Intel.
- Integracion en aplicaciones Python con Optimum Intel: el ejemplo oficial muestra como cargar el modelo con `OVModelForSpeechSeq2Seq` y transcribir audio descargado por URL, lo que facilita prototipado rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; el repositorio ocupa 1,9 GB en fp16, por lo que la memoria RAM necesaria para cargar los pesos es del orden de 2 GB (estimacion a partir del tamano del repo).
- GPU recomendadas: no se especifican; el modelo esta optimizado para hardware Intel (CPU, iGPU, NPU) mediante OpenVINO.
- Cabe en consumer GPU: no disponible (el formato OpenVINO IR esta orientado a hardware Intel, no a CUDA).
- Opciones de despliegue: Optimum Intel (`OVModelForSpeechSeq2Seq`), OpenVINO GenAI (`ASRPipeline`), OpenVINO runtime 2026.5.0 o superior.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-fp16-ov | 0,6B | No disponible | Apache 2.0 | OpenVINO IR | Conversion para hardware Intel |
| Qwen3-ASR-0.6B (original) | 0,6B | No disponible | Apache 2.0 | No disponible | Modelo base en PyTorch/Transformers |
| Otras alternativas ASR | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La model card de esta conversion remite a la model card original para las limitaciones; no se detallan sesgos, tasas de alucinacion ni limitaciones de idioma en la informacion disponible.
- Requiere OpenVINO 2026.5.0 o superior y Optimum Intel 2.4.0 o superior; versiones anteriores no son compatibles.
- El formato OpenVINO IR esta orientado a hardware Intel; no es directamente ejecutable en GPU NVIDIA con CUDA.
- La precision fp16 puede afectar ligeramente la calidad frente a versiones en mayor precision, aunque no se documenta el impacto.
- No se especifican los idiomas soportados; debe consultarse la model card original antes de usarlo en produccion multilingue.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/Qwen3-ASR-0.6B-fp16-ov
- Modelo original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Documentacion OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- OpenVINO Notebooks (ejemplo Qwen3-ASR): https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/qwen3-asr
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
