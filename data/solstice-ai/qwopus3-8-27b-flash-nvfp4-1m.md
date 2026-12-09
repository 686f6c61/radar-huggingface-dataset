# Solstice-AI/Qwopus3.8-27B-Flash-NVFP4-1M

## Resumen

Qwopus3.8-27B-Flash-NVFP4-1M es una cuantizacion oficial en formato NVIDIA NVFP4 del modelo multimodal Qwopus3.8-27B-Flash, publicada por Solstice-AI sobre el modelo base de Jackrong. Se trata de un transformer denso de 27.781 millones de parametros con capacidad de vision (pipeline image-text-to-text) y una ventana de contexto extendida a 1.048.576 tokens mediante escalado YaRN con factor 4.0, horneado en los pesos para evitar la necesidad de flags en tiempo de ejecucion.

El modelo resuelve el problema de desplegar un modelo de 27B con contexto de un millon de tokens en hardware NVIDIA Blackwell, aprovechando los Tensor Cores NVFP4 (formato W4A4 con escalado de grano fino) para reducir el peso del repositorio a 23,8 GB. Esta pensado para cargas de trabajo de ingenieria de software agentica, automatizacion de escritorio y recuperacion de informacion en contextos muy largos, ambitos en los que la model card declara resultados competitivos frente a modelos propietarios de referencia.

La relevancia actual radica en la combinacion de tres factores poco frecuentes en modelos abiertos: contexto nativo de 1M tokens, vision integrada y una licencia Apache 2.0 permisiva, todo ello en un unico checkpoint cuantizado listo para TensorRT-LLM y vLLM. El modelo solo declara soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 / Qwopus conditional generation con vision multimodal (transformer denso) |
| Parametros totales | 27.781.427.952 (27B denso) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M, YaRN factor 4.0 horneado) |
| Tipos de cuantizacion | NVFP4 (W4A4 con escalado de grano fino); el autor menciona variante de 8 bits en benchmarks |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4, modelopt) |
| Tamano del repositorio | 23,8 GB |
| Hardware objetivo | NVIDIA Blackwell (B200, GB200, DGX Spark); compatible con Ada/Hopper |
| Motores de inferencia | TensorRT-LLM, vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parametros basado en la familia Qwen3.5, con cabezal de generacion condicional y torre de vision para entrada image-text-to-text. La extension de contexto a 1M tokens se implementa mediante escalado YaRN con factor 4.0 aplicado directamente en los pesos, de modo que el modelo opera con la ventana completa sin necesidad de configurar parametros adicionales en el runtime. La cuantizacion NVFP4 emplea el formato de Tensor Cores de NVIDIA con escalado de grano fino, lo que permite precision de 4 bits en pesos y activaciones manteniendo, segun el autor, recuperacion bit-exacta en pruebas needle de 256K a 1M tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card tampoco detalla innovaciones adicionales como decodificacion especulativa o atencion lineal; la innovacion principal declarada es la combinacion de cuantizacion NVFP4 con contexto YaRN horneado.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1M tokens.
- Capacidades de vision: procesamiento de imagenes en pipeline image-text-to-text.
- Ingenieria de software agentica: resolucion de issues y refactorizacion de arquitecturas complejas.
- Razonamiento algoritmico y resolucion de problemas de codigo.
- Automatizacion de escritorio y control de sistemas operativos (segun benchmarks OSWorld).
- Recuperacion de informacion en contextos largos con precision declarada bit-exacta.
- Razonamiento cientifico de nivel avanzado (ARC-C).
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta modo thinking ni etiquetas think en la informacion disponible.

## Casos de uso

- Ingenieria de software agentica: el modelo puede integrarse en pipelines que reciben un issue de GitHub, exploran el repositorio completo y proponen un parche; la ventana de 1M tokens permite cargar arboles de codigo extensos sin trocear, y el benchmark SWE-bench Pro declarado (61,7%) respalda este escenario.
- Refactorizacion de arquitecturas complejas: con QwenSWEBench declarado en 79,0%, es adecuado para tareas que requieren comprender dependencias entre multiples modulos y aplicar cambios coherentes en un unico paso.
- Automatizacion de escritorio y RPA: el modelo puede interpretar capturas de pantalla y decidir acciones sobre interfaces, segun el resultado declarado en OSWorld-Verified (84,3%); requiere un bucle de agente externo que ejecute las acciones.
- Analisis de documentacion tecnica extensa: libros, normativas o manuales de cientos de miles de tokens pueden cargarse completos para extraccion de clausulas, resumenes o preguntas y respuestas sobre el corpus.
- Procesamiento de imagenes con contexto textual largo: al combinar vision y 1M de contexto, permite analizar un informe con figuras, tablas e imagenes junto con el texto completo en una sola pasada.
- Revision de codigo en CI/CD: el modelo puede recibir un diff junto con el contexto del repositorio y generar comentarios de revision; su formato NVFP4 reduce el coste por inferencia en GPUs Blackwell.
- Asistencia en investigacion cientifica: con ARC-C declarado en 735 (8 bits) y 719 (4 bits), es utilizable para razonamiento sobre problemas cientificos que requieren cadenas de deduccion largas.
- Analisis de logs y trazas de sistemas distribuidos: la ventana de 1M tokens permite ingerir trazas completas de una incidencia y correlacionar eventos distantes en el tiempo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card. No se especifica la metodologia exacta de evaluacion ni la version del harness.

| Benchmark | Disciplina | Qwopus3.8-27B-Flash (1M) | Claude Opus 4.6 Max | GPT-4o |
|---|---|---|---|---|
| SWE-bench Pro | Ingenieria de software agentica | 61,7% | 53,4% | 48,9% |
| LiveCodeBench v6 | Resolucion algoritmica | 90,3% | 88,8% | 72,8% |
| QwenSWEBench | Refactorizacion de arquitecturas | 79,0% | 63,8% | 61,2% |
| OSWorld-Verified | Automatizacion de escritorio | 84,3% | 72,7% | 58,7% |
| ARC-C (Challenge) | Razonamiento cientifico | 735 (8 bits) / 719 (4 bits) | ~710-720 | 63,8% |
| Long-Context Needle | Recuperacion 256K a 1M tokens | 100% (bit-exact) | Pass | Pass |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible. Las cifras de ARC-C se presentan en escala absoluta, no porcentual, lo que impide una comparacion directa con el valor de GPT-4o expresado en porcentaje.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 23,8 GB en NVFP4; se recomienda al menos 24 GB de VRAM para los pesos, mas memoria adicional para cache KV, que crece de forma proporcional al contexto y puede ser muy elevada con 1M tokens.
- GPU recomendadas: NVIDIA B200, GB200 y DGX Spark (Blackwell nativo); compatible tambien con arquitecturas Ada y Hopper.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (por ejemplo RTX 4090) para contextos moderados; el contexto completo de 1M tokens exige hardware de datacenter por el coste de la cache KV.
- Opciones de despliegue: TensorRT-LLM y vLLM son los motores objetivo declarados. No se documenta soporte de llama.cpp, Ollama ni TGI para este formato NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwopus3.8-27B-Flash-NVFP4-1M | 27B denso | 1M | Apache 2.0 | Hugging Face | Cuantizacion NVFP4, vision, solo en/zh |
| Qwopus3.8-27B-Flash (base) | 27B denso | no disponible | no disponible | Hugging Face | Modelo original sin cuantizar de Jackrong |
| Claude Opus 4.6 Max | no disponible | no disponible | propietaria | API | Referencia de la model card en SWE-bench y OSWorld |
| GPT-4o | no disponible | no disponible | propietaria | API | Referencia de la model card en LiveCodeBench y ARC-C |

No se dispone de informacion sobre otros modelos abiertos de 27B con contexto de 1M tokens para establecer una comparacion directa de parametros y contexto.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de veracidad ni de tasa de alucinacion.
- Los benchmarks son declarados por el autor sin metodologia detallada; las comparaciones con modelos propietarios deben tomarse con cautela, especialmente la de ARC-C por la diferencia de escala.
- La cuantizacion NVFP4 puede degradar ligeramente la calidad frente al modelo base; el autor reporta una caida de 735 a 719 en ARC-C entre 8 y 4 bits.
- El contexto de 1M tokens implica un coste de cache KV muy alto; en la practica limita el despliegue a hardware de datacenter con memoria suficiente.
- Dependencia de hardware NVIDIA: el formato NVFP4 requiere TensorRT-LLM o vLLM y no es compatible con runtimes de CPU ni con llama.cpp.
- No se documenta soporte de tool calling, lo que limita su uso directo en pipelines de agentes que dependan de function calling nativo.
- El modelo tiene 127 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- Licencia Apache 2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base de Jackrong, cuya licencia no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Solstice-AI/Qwopus3.8-27B-Flash-NVFP4-1M
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash
- Organizacion Qwen: https://huggingface.co/Qwen
- Organizacion Solstice-AI: https://huggingface.co/Solstice-AI
