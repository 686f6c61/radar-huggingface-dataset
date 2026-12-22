# OpenVINO/Qwen3-ASR-1.7B-fp16-ov

## Resumen

OpenVINO/Qwen3-ASR-1.7B-fp16-ov es la conversion a formato OpenVINO IR (Intermediate Representation) del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B, desarrollado originalmente por Qwen (Alibaba) y adaptado por el equipo de OpenVINO (Intel) para su ejecucion optimizada sobre hardware Intel. El modelo resuelve la tarea de transcripcion de audio a texto (automatic-speech-recognition) con 1.700 millones de parametros en precision fp16.

La relevancia de esta variante radica en que permite desplegar un modelo ASR de tamano medio en CPU y aceleradores Intel sin necesidad de GPU dedicada, usando el runtime de OpenVINO y las integraciones de Optimum Intel y OpenVINO GenAI. El repositorio ocupa 4,7 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. La model card no detalla arquitectura interna, idiomas soportados ni datos de entrenamiento; esa informacion debe consultarse en el modelo base Qwen/Qwen3-ASR-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR-1.7B; arquitectura interna no detallada en la model card) |
| Parametros totales | 1.700 millones (1.7B, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (esta variante); no se listan otras cuantizaciones en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation); libreria openvino |

## Arquitectura y entrenamiento

La model card de esta variante no describe la arquitectura interna del modelo, los datos de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO. Se trata de una conversion de formato del modelo Qwen/Qwen3-ASR-1.7B a OpenVINO IR en precision fp16, no de un modelo entrenado desde cero por OpenVINO.

La unica innovacion tecnica documentada en esta ficha es la propia conversion a OpenVINO IR, que permite ejecutar la inferencia con el runtime de OpenVINO 2026.5.0 o superior y con Optimum Intel 2.4.0 o superior. El pipeline de inferencia usa OVModelForSpeechSeq2Seq (Optimum Intel) o ASRPipeline (OpenVINO GenAI), con entrada de audio a 16 kHz y generacion autoregresiva con max_new_tokens configurable. Para detalles de arquitectura y entrenamiento hay que remitirse al modelo base.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto, tarea principal del pipeline automatic-speech-recognition.
- Generacion autoregresiva de la transcripcion con control de longitud mediante max_new_tokens (el ejemplo de la model card usa 256).
- Procesamiento de audio a 16 kHz con decodificacion sin muestreo (do_sample=False en el ejemplo).
- Integracion con plantillas de chat mediante AutoProcessor.apply_chat_template, lo que sugiere soporte de prompts estructurados con contenido de tipo audio.
- Ejecucion en CPU con OpenVINO (device="CPU" en los ejemplos); no se documentan otras capacidades como vision, tool calling, agentes o modo thinking.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y llamadas en local: el modelo puede ejecutarse en CPU con OpenVINO sin GPU, lo que permite transcribir audio de 16 kHz en equipos Intel de escritorio o portatiles para actas y resumenes posteriores.
- Subtitulado de video en pipelines de edicion: al ser un modelo de 1.7B en fp16, puede integrarse en flujos que segmentan audio y generan texto por fragmentos con max_new_tokens acotado.
- Procesamiento por lotes en servidores sin GPU: con Optimum Intel u OpenVINO GenAI se puede desplegar en granjas de CPU para transcribir archivos de audio de forma asincrona.
- Asistentes de voz en el borde: la variante OpenVINO IR esta pensada para hardware Intel, por lo que encaja en aplicaciones de voz en dispositivos con CPU Intel y requisitos de privacidad (procesamiento local).
- Accesibilidad y dictado: transcripcion de notas de voz o dictado en aplicaciones de escritorio que ya usan el runtime de OpenVINO.
- Pipeline de analitica de audio: combinado con un LLM posterior, la salida de texto del ASR puede alimentar busqueda, clasificacion o resumen de contenidos grabados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante no incluye metricas de WER, MMLU ni comparativas numericas; solo remite a la model card del modelo base para limitaciones y detalles.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 4,7 GB en disco en fp16; la inferencia en CPU requiere espacio en RAM del orden del tamano del modelo mas overhead del runtime (no se da una cifra oficial en la model card).
- GPU recomendadas: no se documentan GPU; los ejemplos oficiales usan device="CPU". Al ser OpenVINO, el objetivo son CPU Intel y aceleradores Intel compatibles con OpenVINO 2026.5.0 o superior.
- Cabe en consumer GPU: no disponible (la variante esta orientada a CPU con OpenVINO; no se indica compatibilidad con GPU consumer).
- Opciones de despliegue: Optimum Intel (OVModelForSpeechSeq2Seq) y OpenVINO GenAI (ASRPipeline); requisitos: openvino>=2026.5.0, optimum-intel>=2.4.0, openvino-tokenizers>=2026.5.0.0, transformers==4.57.6 y qwen-asr==0.0.6 para la ruta de Optimum Intel.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| OpenVINO/Qwen3-ASR-1.7B-fp16-ov | 1.7B | no disponible | Apache 2.0 | OpenVINO IR | Conversion fp16 para CPU Intel |
| Qwen/Qwen3-ASR-1.7B | 1.7B | no disponible | Apache 2.0 | pesos originales (no detallado) | Modelo base del que deriva esta variante |
| Otras variantes OpenVINO de ASR | no disponible | no disponible | no disponible | OpenVINO IR | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion facilitada; la comparativa se limita al modelo base y a la propia variante OpenVINO.

## Limitaciones y advertencias

- La model card de esta variante no documenta sesgos, tasas de alucinacion ni limitaciones especificas; remite explicitamente a la model card del modelo base Qwen/Qwen3-ASR-1.7B.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue sin consultar el modelo base.
- Longitud de contexto y duracion maxima de audio: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de sus terminos; el aviso legal de Intel anade que el software no debe usarse en aplicaciones que causen impactos adversos en derechos humanos.
- Dependencias de version estrictas: requiere OpenVINO 2026.5.0 o superior, Optimum Intel 2.4.0 o superior y transformers==4.57.6 en la ruta de Optimum Intel; versiones distintas pueden romper la inferencia.
- El ejemplo de decodificacion depende de un separador concreto (la etiqueta asr_text) en la salida; cambios en el tokenizador o en el processor pueden afectar al parseo.
- Al ser una conversion de formato, cualquier limitacion del modelo base en precision, sesgo o calidad de transcripcion se hereda en esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/Qwen3-ASR-1.7B-fp16-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-optimum-intel.html
- OpenVINO GenAI (repositorio): https://github.com/openvinotoolkit/openvino.genai
- Documentacion de inferencia con GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Notebook de transcripcion con Qwen3-ASR: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/qwen3-asr
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
