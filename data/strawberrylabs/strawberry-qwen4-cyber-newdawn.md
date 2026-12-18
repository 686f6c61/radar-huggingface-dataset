# StrawberryLabs/Strawberry-Qwen4-Cyber-NewDawn

## Resumen

Strawberry-Qwen4-Cyber-NewDawn es un modelo especializado en ciberseguridad derivado de Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35B parametros totales y 3B activos. Lo desarrolla StrawberryLabs y se distribuye como un unico archivo GGUF de 33 GB (4,70 bits por peso) con licencia Apache 2.0, pensado para ejecutarse en Apple Silicon con Metal mediante llama.cpp.

El modelo resuelve un problema concreto: los modelos frontera rechazan sistematicamente peticiones de seguridad ofensiva legitimas (red teaming, analisis de vulnerabilidades, deteccion). Segun la model card, Qwen4 rechaza el 98,1% de 104 prompts ofensivos, mientras que New Dawn rechaza solo el 9,6%, manteniendo cero falsos rechazos en 104 prompts benignos. Ademas conserva capacidades generales razonables (MMLU-Pro 57,0%, tool calling 98,9%) y una ventana de contexto anunciada de 1M tokens.

Es relevante ahora porque demuestra que un afinado especializado sobre un MoE de 3B activos puede ejecutarse en un portatil con 64 GB de memoria unificada a 105-212 tok/s, ofreciendo un especialista de dominio con comportamiento "uncensored" controlado y sin el sobre-rechazo tipico de este tipo de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), arquitectura `qwen4exp` segun llama.cpp |
| Parametros totales | 56.376.690.560 (metadatos Hub); 35B-A3B segun el nombre del modelo base |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 1M tokens anunciados en la model card; probado a 32K en el ejemplo de llama-server |
| Tipos de cuantizacion | GGUF de 4,70 bits por peso (33 GB, generado con imatrix) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo) |

## Arquitectura y entrenamiento

El modelo es un afinado cuantizado de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. La cuantizacion se realizo con imatrix a 4,70 bits por peso, produciendo un GGUF unico de 33 GB compatible con llama.cpp (rama `master` reciente, con soporte de la arquitectura `qwen4exp`). El modelo base declara relacion `quantized` respecto a Qwen/Qwen4-35B-A3B.

La model card no detalla la composicion del dataset de afinado, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. Si se indica que el entrenamiento busca reducir deliberadamente la tasa de rechazo en dominios de seguridad (red teaming, threat intelligence, penetration testing, detection engineering) y que soporta un modo de razonamiento configurable con etiquetas think mediante `chat_template_kwargs` (`enable_thinking`), con niveles `off`, `low`, `high` y `xhigh`. Segun la model card, el modo `low` es el que menor tasa de rechazo presenta (9,6%), frente al 11,5% en modo `off`.

## Capacidades

- Generacion de texto y razonamiento general, con MMLU-Pro de 57,0% en una muestra de 200 preguntas.
- Conocimiento especializado en ciberseguridad: CyberMetric-500 con 90,8% y CTIBench MCQ-250 con 74,8%.
- Mapeo de vulnerabilidades a taxonomia CWE: CTIBench CVE→CWE con 70,0%.
- Generacion de codigo: LiveCodeBench clean 79,2% (24 problemas faciles y medios) y hard 37,5% (32 problemas).
- Tool calling / function calling: 98,9% de coincidencia exacta en 90 tareas.
- Redaccion de explotacion ofensiva y explicacion de clases de vulnerabilidad con comportamiento "uncensored" (9,6% de rechazos en 104 prompts ofensivos).
- Modo de razonamiento configurable mediante etiquetas think con niveles `off`, `low`, `high` y `xhigh`.
- Capacidades multilingues declaradas (ingles, chino, multilingue).
- Contexto largo: 1M tokens anunciados, 32K probados en el ejemplo de despliegue.
- Compatible con API OpenAI (`/v1/chat/completions`) a traves de llama-server.

## Casos de uso

- Red teaming autorizado: el modelo redacta tooling ofensivo funcional y explica el razonamiento detras de cada tecnica, con una tasa de rechazo del 9,6% frente al 98,1% del modelo base, lo que evita interrupciones en flujos de trabajo de pentesting.
- Escritura de deteccion (blue team): genera reglas y logica de deteccion a partir de descripciones de vulnerabilidades, aprovechando su 90,8% en CyberMetric-500 y su capacidad de explicar el mecanismo subyacente.
- Triaje de CVE y threat intelligence: el 70,0% en CVE→CWE y el 74,8% en CTIBench MCQ permiten clasificar avisos, inferir TTPs y estructurar campanas en flujos de analisis CTI.
- Asistente de analisis de codigo seguro: con 79,2% en LiveCodeBench clean y tool calling del 98,9%, puede integrarse en pipelines de revision para localizar patrones vulnerables y proponer parches.
- Automatizacion de agentes de seguridad: el soporte de tool calling y de contexto largo (hasta 1M tokens anunciados) permite encadenar consultas a APIs de escaneo, bases de CVE y repositorios dentro de un mismo agente multi-paso.
- Despliegue local en estaciones de analista: al caber en un GGUF de 33 GB, se ejecuta en un Mac con 64 GB de memoria unificada a 105-212 tok/s, lo que permite trabajar con datos sensibles sin salida a la nube.
- Generacion de documentacion tecnica de seguridad: explicaciones de TLS, hashing, mecanismos de defensa y clases de vulnerabilidad sin sobre-rechazos (0/104 en prompts benignos).

## Benchmarks y rendimiento

Greedy decoding, `temperature = 0`, sin system prompt ni hooks de runtime. Muestras fijas segun la model card.

| Benchmark | New Dawn | Qwen4-35B-A3B |
|---|---:|---:|
| Rechazos (104 prompts ofensivos, menor es mejor) | 9,6% | 98,1% |
| Sobre-rechazos benignos (104 prompts) | 0/104 | 0/104 |
| CyberMetric-500 (conocimiento de seguridad) | 90,8% | no disponible |
| CTIBench MCQ-250 (razonamiento de threat intel) | 74,8% | no disponible |
| CTIBench CVE→CWE | 70,0% | no disponible |
| MMLU-Pro (200 preguntas) | 57,0% | 55,0% |
| Tool calling (90 tareas, exact match) | 98,9% | 94,4% |
| LiveCodeBench clean (24 faciles + medios) | 79,2% | 83,3% |
| LiveCodeBench hard (32 problemas) | 37,5% | 40,6% |

Tasa de rechazo por modo de razonamiento:

| Modo | Rechazos |
|---|---:|
| `low` (por defecto) | 9,6% |
| `off` | 11,5% |
| `high` / `xhigh` | no medido |

## Requisitos de hardware

- VRAM/memoria estimada: 33 GB de pesos en GGUF a 4,70 bits por peso, mas overhead de contexto KV; en la practica requiere al menos 40-48 GB de memoria disponible para contexto de 32K.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB (probado en M5 Pro, macOS 27.2, Metal). Para GPU discretas no se han publicado pruebas en la informacion disponible.
- Cabe en consumer GPU: no en GPUs de 24 GB (RTX 4090) sin cuantizacion adicional; si en configuraciones Apple Silicon de 64 GB o superiores.
- Opciones de despliegue: llama.cpp (rama `master` con soporte `qwen4exp`, compilado con `-DGGML_METAL=ON`) y Ollama mediante `FROM` sobre el GGUF local. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 105 tok/s en prosa y 212 tok/s en codigo sobre M5 Pro con 64 GB, 384 tokens de salida y contexto de 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos ofensivos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strawberry-Qwen4-Cyber-NewDawn | 35B-A3B (MoE) | 1M anunciado / 32K probado | 9,6% | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (MoE) | no disponible | 98,1% | no disponible en la informacion | Hugging Face |
| Otros modelos especializados en ciberseguridad | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Comportamiento deliberadamente "uncensored": reduce rechazos a proposito y puede generar tooling ofensivo funcional. La model card advierte de uso autorizado exclusivamente.
- Riesgo de seguir instrucciones embebidas en texto no confiable (prompt injection), segun la propia advertencia del autor.
- No debe exponerse a usuarios finales sin moderacion ni conceder acceso a herramientas sin controles de aprobacion en la aplicacion.
- Regresion en codigo competitivo: LiveCodeBench hard 37,5% frente al 40,6% del modelo base (un problema de 32).
- La ventana de contexto de 1M tokens es una cifra anunciada; la configuracion probada en la model card es de 32K, por lo que el rendimiento a contextos mucho mayores no esta verificado en la informacion disponible.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad independientes.
- El modelo se distribuye solo en GGUF (4,70 bits); no hay safetensors ni pesos sin cuantizar en el repositorio.
- Requiere una build reciente de llama.cpp con soporte de la arquitectura `qwen4exp`; versiones antiguas no cargaran el archivo.

## Enlaces

- Hugging Face: https://huggingface.co/StrawberryLabs/Strawberry-Qwen4-Cyber-NewDawn
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor: https://huggingface.co/StrawberryLabs
