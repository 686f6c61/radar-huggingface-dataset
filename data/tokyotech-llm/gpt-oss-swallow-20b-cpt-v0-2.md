# tokyotech-llm/GPT-OSS-Swallow-20B-CPT-v0.2

## Resumen
GPT-OSS-Swallow-20B-CPT-v0.2 es un modelo de 20.914.757.184 parametros desarrollado por el Tokyo Institute of Technology (tokyotech-llm), fruto de un entrenamiento continuo (continual pre-training, CPT) sobre openai/gpt-oss-20b. El objetivo es reforzar el dominio del japones y la traduccion japones-ingles manteniendo el rendimiento en ingles, y ampliar la ventana de contexto hasta 131.072 tokens, igualando la de GPT-OSS. Pertenece a una familia de tres checkpoints (CPT, SFT y RL) publicada el 24 de diciembre de 2026, que sustituye a la version v0.1 de febrero de 2026.

El checkpoint CPT es la base de la familia: incluye el entrenamiento continuo en japones e ingles y la extension de contexto, pero no ha recibido ajuste supervisado ni aprendizaje por refuerzo. Por eso no soporta tool calling; para esa capacidad el autor remite a los modelos SFT y RL de la misma familia. Esta ficha se centra en el checkpoint CPT, que es un modelo de generacion de texto conversacional con licencia Apache 2.0 y pesos en safetensors.

Su relevancia actual radica en que demuestra que un modelo abierto de 20B puede adaptarse a un idioma no ingles sin perder contexto ni licencia permisiva, y sirve como base para quien quiera hacer su propio SFT o RL en japones.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | GPT-OSS (transformer; el detalle remite a la model card de openai/gpt-oss-20b, arXiv:2508.10925) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128k) |
| Tipos de cuantizacion | no disponible (la release no incluye variantes cuantizadas) |
| Idiomas soportados | Ingles y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, pipeline text-generation) |

Otros datos: tamano del repositorio 41,9 GB; modelo base openai/gpt-oss-20b; creado el 22 de diciembre de 2026 y actualizado el 23 de diciembre de 2026; compatible con endpoints OpenAI.

## Arquitectura y entrenamiento
El modelo parte de la arquitectura de GPT-OSS-20B; la model card del autor remite explicitamente a la de openai/gpt-oss-20b para el detalle de arquitectura y tokenizador, por lo que en la informacion disponible no se desglosa si se trata de un transformer denso o de mezcla de expertos. Lo que si se documenta es que la familia se sometio a extension de contexto (context length extension, CLE) hasta 131.072 tokens, aplicada a los tres checkpoints.

El entrenamiento continuo (CPT) se realizo con NVIDIA Megatron-Bridge, con longitud de contexto de 32.768 y aproximadamente 335.500 millones de slots de tokens de entrada. El corpus combina japones y pares japones-ingles: Japanese Wikipedia 2503, Swallow Corpus Version 3.2 con QA sintetico en japones e ingles generado con Gemma 4, y Swallow Para Corpus v1; junto con un corpus en ingles que incluye English Wikipedia 2503, Cosmopedia y un subconjunto de alta calidad de Nemotron-CC. No se aplico RLHF ni DPO en este checkpoint: el ajuste supervisado y el aprendizaje por refuerzo corresponden a los modelos SFT y RL de la familia, y los datos de post-entrenamiento listados (swallow-code-v2, swallow-math-v2, lmsys-chat-1m-synth, Swallow-Nemotron-Post-Training-Dataset-v1) se destinan a esos checkpoints.

## Capacidades
- Generacion de texto conversacional en japones e ingles, con el chat template incluido en el repositorio.
- Comprension y generacion extensa en japones y traduccion japones-ingles, reforzadas respecto a v0.1.
- Ventana de contexto de 131.072 tokens para documentos largos y conversaciones multi-turno extensas.
- Pensamiento en cadena configurable mediante el parametro de esfuerzo de razonamiento (reasoning effort), con valor por defecto recomendado de `medium`.
- Tool calling / function calling: no soportado en este checkpoint CPT (el autor indica que se use SFT o RL).
- Agentes y razonamiento multi-paso: no soportado de forma practica en CPT (sin datos de entrenamiento agentico; el autor limita esa capacidad a SFT y RL, y alli la califica de practicamente limitada).
- Capacidades de software engineering y deep search: documentadas como destacadas en el modelo RL de la familia, no en CPT.
- Vision y audio: no disponibles.

## Casos de uso
- Punto de partida para ajuste supervisado propio: el modelo aporta ya la base de japones, ingles y contexto de 128k, de modo que un equipo puede aplicar SFT con datos privados sin repetir el CPT de 335.500 millones de tokens.
- Generacion de texto en japones para medios y editoriales: redaccion de articulos y resumenes con estilo controlado mediante el chat template y esfuerzo `medium`.
- Traduccion japones-ingles de documentos extensos: la ventana de 131.072 tokens permite traducir o resumir informes completos sin trocear el texto.
- Analisis de documentos largos en japones: extraccion de datos y preguntas y respuestas sobre contratos, manuales o papers de decenas de miles de tokens.
- Sugerencia de texto en aplicaciones para el mercado japones: integracion via API compatible con OpenAI en vLLM, con los parametros de decodificacion por defecto del repositorio.
- Investigacion academica sobre adaptacion linguistica: punto de comparacion reproducible para medir el efecto del CPT en benchmarks japoneses frente a GPT-OSS-20B.
- Base para RL/RLVR: quienes quieran entrenar agentes sobre japones pueden partir de CPT y saltarse la fase de pre-entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible en formato numerico. La model card remite a las figuras de rendimiento en las tareas japonesas e inglesas (medidas con esfuerzo de razonamiento `medium`) y al Swallow LLM Leaderboard; el texto solo indica que el modelo RL de la familia supera ligeramente a GPT-OSS-20B en tareas de software engineering y deep search y es comparable a Nemotron 3.5 Lightning. No se dispone de cifras de MMLU, HumanEval, GSM8K ni otras en esta ficha.

## Requisitos de hardware
- VRAM para inferencia: con 20.914.757.184 parametros en float16/BF16 se necesitan aproximadamente 42 GB solo para pesos, mas la cache KV de una ventana de 131.072 tokens; no hay variantes cuantizadas publicadas en esta release.
- GPU recomendadas: el autor propone vLLM como motor de inferencia. Para servir el modelo a 128k de contexto se requiere al menos un nodo con GPUs de gama alta (H100/A100 80 GB) o tensor parallelism entre varias; el detalle exacto de memoria no esta disponible en la informacion suministrada.
- GPU de consumo: no se puede confirmar; con 41,9 GB de repositorio y sin pesos cuantizados en la release, no es desplegable en una RTX 4090 sin cuantizacion propia.
- Opciones de despliegue: vLLM con `--max-model-len 131072` (recomendado, con servidor OpenAI-compatible) y transformers; la model card no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-Swallow-20B-CPT-v0.2 | 20,9B | 131.072 | No | Apache 2.0 | Hugging Face (tokyotech-llm) |
| GPT-OSS-Swallow-20B-SFT-v0.2.1 | 20B | 131.072 | Si | Apache 2.0 | Hugging Face (tokyotech-llm) |
| GPT-OSS-Swallow-20B-RL-v0.2 | 20B | 131.072 | Si (uso limitado) | Apache 2.0 | Hugging Face (tokyotech-llm) |
| openai/gpt-oss-20b | 20B | 131.072 | no disponible | no disponible en esta informacion | Hugging Face (openai) |

Frente a los checkpoints SFT y RL de la misma familia, CPT solo se diferencia en que no tiene post-entrenamiento: es la base para quien quiera añadir su propio SFT. Frente a openai/gpt-oss-20b, la diferencia declarada es el dominio del japones y la traduccion, con rendimiento comparable como base.

## Limitaciones y advertencias
- No soporta tool calling ni tareas agenticas: el autor indica que para eso se usen SFT o RL.
- No se entreno con variaciones del parametro de esfuerzo de razonamiento; el autor recomienda encarecidamente mantenerlo en `medium` para resultados estables.
- Sesgos conocidos: no disponibles en la informacion suministrada; un modelo entrenado sobre Wikipedia y corpus web hereda sesgos de esas fuentes.
- Riesgo de alucinacion: no se documenta; el CPT sin ajuste conversacional puede producir respuestas menos alineadas que los modelos SFT/RL.
- Idiomas: solo ingles y japones; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia Apache 2.0 permite uso comercial con atribucion; no se indican restricciones adicionales.
- Para produccion: el peso del repositorio (41,9 GB) y la ventana de 131.072 tokens implican un coste de memoria KV considerable; conviene reducir `max-model-len` si no se necesita el maximo.
- La documentacion de arquitectura y tokenizer depende de la model card de openai/gpt-oss-20b, no de esta ficha.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tokyotech-llm/GPT-OSS-Swallow-20B-CPT-v0.2
- Proyecto GPT-OSS-Swallow: https://swallow-llm.github.io/gptoss-swallow.en.html
- Leaderboard Swallow LLM: https://swallow-llm.github.io/leaderboard/
- Coleccion v0.1: https://huggingface.co/collections/tokyotech-llm/gpt-oss-swallow-v01
- Coleccion v0.2: https://huggingface.co/collections/tokyotech-llm/gpt-oss-swallow-v02
- Checkpoint SFT: https://huggingface.co/tokyotech-llm/GPT-OSS-Swallow-20B-SFT-v0.2.1
- Checkpoint RL: https://huggingface.co/tokyotech-llm/GPT-OSS-Swallow-20B-RL-v0.2
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Paper GPT-OSS: https://arxiv.org/abs/2508.10925
- Paper Swallow Corpus: https://arxiv.org/abs/2404.17733
- Megatron-Bridge: https://github.com/NVIDIA-NeMo/Megatron-Bridge
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
