# OpenVINO/Qwen3-ASR-1.7B-int8-ov

## Resumen

Qwen3-ASR-1.7B-int8-ov es la conversión a formato OpenVINO IR del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B, desarrollado originalmente por Qwen (Alibaba) y empaquetado por el equipo OpenVINO de Intel. El modelo resuelve la transcripción de audio a texto en inglés y otros idiomas, y esta variante concreta aplica compresión de pesos a INT8 mediante NNCF para reducir el tamaño del repositorio a 2,4 GB y acelerar la inferencia en hardware Intel (CPU, iGPU, NPU).

La relevancia de esta ficha radica en que permite desplegar un modelo ASR de 1.700 millones de parámetros en equipos sin GPU dedicada, usando el runtime de OpenVINO y las integraciones de Optimum Intel u OpenVINO GenAI. El modelo base se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de transcripción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR-1.7B, pipeline automatic-speech-recognition) |
| Parametros totales | 1.700 millones (1.7B, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 asimetrica (INT8_ASYM) con group_size -1, mediante NNCF `compress_weights` |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation), repositorio de 2,4 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Qwen3-ASR-1.7B ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se especifica es el proceso de conversión: el modelo original en formato de Qwen se transforma a OpenVINO IR y sus pesos se comprimen a INT8 mediante `nncf.compress_weights` en modo INT8_ASYM con `group_size: -1`. Esta cuantización reduce el espacio en disco y el ancho de banda de memoria necesario durante la inferencia, a cambio de una posible pérdida menor de precisión en la transcripción.

La inferencia se realiza a través de dos rutas oficiales: Optimum Intel con el backend OpenVINO (`OVModelForSpeechSeq2Seq`) o la librería OpenVINO GenAI (`openvino_genai.ASRPipeline`). Ambas requieren OpenVINO 2026.5.0 o superior; Optimum Intel necesita además la versión 2.4.0 o superior, `transformers==4.57.6` y el paquete `qwen-asr==0.0.6`. El procesamiento de audio se hace con `librosa` a 16 kHz y el prompt se construye con la plantilla de chat del procesador, extrayendo la transcripción tras la etiqueta `<asr_text>`.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto, con el pipeline `automatic-speech-recognition`.
- Procesamiento de audio a 16 kHz mediante `librosa` y el procesador de Qwen.
- Generación de texto condicionada al audio con `max_new_tokens` configurable (el ejemplo usa 256) y decodificación determinista (`do_sample=False`).
- Ejecución en CPU, iGPU y NPU de Intel gracias al runtime OpenVINO.
- Integración con dos APIs: Optimum Intel (`OVModelForSpeechSeq2Seq`) y OpenVINO GenAI (`ASRPipeline`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio adicional o modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en equipos de escritorio: el modelo puede ejecutarse en CPU Intel con OpenVINO, sin GPU dedicada, procesando audio a 16 kHz y devolviendo texto plano listo para actas o búsqueda.
- Subtitulado y accesibilidad en aplicaciones locales: al caber en 2,4 GB en formato INT8, se puede empaquetar en aplicaciones de escritorio o edge para generar subtítulos sin depender de la nube.
- Pipelines de atención al cliente con grabaciones: transcripción por lotes de llamadas grabadas usando `ASRPipeline` de OpenVINO GenAI, con `max_new_tokens` ajustado a la duración esperada de cada segmento.
- Procesamiento en el borde (edge) con NPU Intel: despliegue en equipos con NPU integrada para dictado o comandos de voz en tiempo casi real, aprovechando la aceleración de OpenVINO.
- Integración en notebooks y prototipado: el repositorio de OpenVINO Notebooks incluye un ejemplo específico de transcripción con Qwen3-ASR, útil para validar el modelo antes de llevarlo a producción.
- Servicios de transcripción autoalojados: al ser Apache 2.0 y ejecutarse con Optimum Intel, se puede montar un microservicio interno de ASR sin costes de licencia ni envío de audio a terceros.
- Evaluación comparativa de cuantización: usar esta variante INT8 frente al modelo original Qwen3-ASR-1.7B para medir la degradación de precisión en transcripción y decidir el compromiso tamaño/calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 2,4 GB en INT8; se recomienda al menos 3-4 GB de memoria disponible para cargar el modelo y procesar audio.
- GPU recomendadas: no se especifican GPU dedicadas; el modelo está orientado a CPU, iGPU y NPU de Intel mediante OpenVINO.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; el foco declarado es hardware Intel con OpenVINO 2026.5.0 o superior.
- Opciones de despliegue: Optimum Intel con backend OpenVINO (`OVModelForSpeechSeq2Seq`), OpenVINO GenAI (`ASRPipeline`), y ejemplos en OpenVINO Notebooks. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-int8-ov | 1.7B | no disponible | OpenVINO IR INT8 | Apache 2.0 | Variante cuantizada para runtime OpenVINO |
| Qwen3-ASR-1.7B | 1.7B | no disponible | pesos originales de Qwen | Apache 2.0 | Modelo base sin cuantizar |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

La única comparación documentada es con el modelo base Qwen3-ASR-1.7B, del que esta variante es una conversión cuantizada a INT8 para OpenVINO. No se aportan datos de benchmarks ni de otros modelos ASR alternativos.

## Limitaciones y advertencias

- La model card remite a la del modelo original Qwen3-ASR-1.7B para las limitaciones; no se detallan aquí sesgos conocidos ni tasas de alucinación.
- La cuantización INT8 asimétrica puede introducir una degradación de precisión en la transcripción respecto al modelo en precisión completa; no se publican métricas que cuantifiquen esa pérdida.
- No se especifican los idiomas soportados en la información disponible, por lo que no se puede garantizar cobertura multilingüe concreta.
- La longitud de contexto no está documentada; el ejemplo usa `max_new_tokens=256`, lo que limita la duración de las transcripciones si no se ajusta.
- Requiere versiones específicas y recientes: OpenVINO 2026.5.0+, Optimum Intel 2.4.0+, `transformers==4.57.6` y `qwen-asr==0.0.6`; incompatibilidades de versión pueden impedir la carga.
- El modelo está orientado al ecosistema OpenVINO/Intel; no se documenta soporte para otros runtimes o aceleradores.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos completos y la model card del modelo base para obligaciones de atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/Qwen3-ASR-1.7B-int8-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Documentación del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guía de optimización de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-optimum-intel.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentación de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Ejemplos de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai?tab=readme-ov-file#openvino-genai-samples
- Notebook de transcripción con Qwen3-ASR: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/qwen3-asr
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Principios globales de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
