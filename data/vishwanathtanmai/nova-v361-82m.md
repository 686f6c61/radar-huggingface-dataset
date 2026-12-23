# vishwanathtanmai/nova-v361-82m

## Resumen

`nova-v361-82m` es un modelo de lenguaje causal de 361,82 millones de parámetros publicado por Malladi Vishwanath Tanmai bajo el paraguas de NOVA AI y entrenado con su propio SDK, `nova-llm`. Está orientado a la generación de código en 15 lenguajes de programación y descripción de hardware (Python, JavaScript, TypeScript, C, C++, Java, Go, Rust, Kotlin, PHP, Ruby, Swift, SQL, Bash y Verilog), además de conocimiento general de ciencia e inteligencia artificial.

El modelo se distribuye como un checkpoint estándar de `transformers` (safetensors en `float32`) sin dependencias de adaptadores externos, con una longitud de contexto de 8192 tokens y un vocabulario de 49 152 entradas con embeddings atados. Su relevancia radica en que ofrece una alternativa compacta y de licencia Apache 2.0 para tareas de generación de código en entornos con recursos limitados, con un formato de prompt muy definido y métricas de evaluación publicadas por el propio autor.

La ficha se basa únicamente en la información publicada en el Hub y en la model card; no se han encontrado resultados de benchmarks estándar independientes (MMLU, HumanEval, GSM8K) en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal compatible con `transformers` (denominada `nova-llm architecture` por el autor) |
| Parametros totales | 361 821 120 (~361,82 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (`rope_theta = 100000`) |
| Tipos de cuantizacion | No disponible (el checkpoint publicado está en `float32`; el repo incluye también ONNX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (~1,45 GB en float32) y `onnx` |

Otras especificaciones de arquitectura publicadas en la model card:

| Parametro | Valor |
|---|---|
| Hidden size | 960 |
| Intermediate (FFN) size | 2560, activación `silu` |
| Capas transformer | 32 |
| Cabezas de atención | 15 query / 5 key-value (GQA, `head_dim = 64`) |
| Tamaño de vocabulario | 49 152 (embeddings atados) |
| Precisión del checkpoint | `float32` |
| Tamaño del repositorio | 1,9 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal con 32 capas, dimensión oculta de 960, FFN de 2560 con activación SiLU y atención con grouped-query attention (15 cabezas de query y 5 de key-value, `head_dim` de 64). Usa RoPE con `rope_theta = 100000` para extender el contexto hasta 8192 tokens y embeddings de entrada/salida atados con un vocabulario de 49 152 tokens. El checkpoint se publica en `float32` y también en formato ONNX.

El autor indica que el entrenamiento se realizó con el SDK `nova-llm` y una "adaptation gating" denominada `ECALController(b0=1.2)`, con evaluación balanceada por clases en los 15 lenguajes. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o instrucción supervisada. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y respuesta a preguntas de tipo código y conocimiento científico.
- Generación de código en 15 lenguajes: Python, JavaScript, TypeScript, C, C++, Java, Go, Rust, Kotlin, PHP, Ruby, Swift, SQL, Bash y Verilog.
- Conocimiento declarado en IA, machine learning, deep learning, matemáticas, física, química, biología y conceptos de la arquitectura/SDK NOVA.
- Formato de prompt específico: `### Question:\n<prompt>\n\n### Answer:\n`.
- Decodificación determinista recomendada (greedy o temperatura 0,1–0,3 con `repetition_penalty=1.08`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés como idioma de instrucciones y respuestas.

## Casos de uso

- Asistente de código en el editor para fragmentos cortos: el modelo está optimizado para respuestas concisas de hasta ~144 tokens, por lo que encaja en autocompletado de funciones, algoritmos clásicos y snippets en los 15 lenguajes soportados.
- Generación de consultas SQL: la evaluación publicada incluye tareas como `DENSE_RANK` para obtener los tres salarios más altos, un caso típico de generación de SQL analítico a partir de lenguaje natural.
- Soporte a pipelines de CI para revisión de fragmentos: puede generar o completar funciones pequeñas (por ejemplo, comprobación de palíndromos, búsqueda binaria, GCD) que luego se validan con tests automáticos.
- Generación de descripciones Verilog: el modelo cubre HDL y puede producir bloques sencillos como un flip-flop D síncrono, útil en prototipado docente o generación de esqueletos de módulos.
- Scripts de automatización en Bash: la evaluación incluye la generación de cabeceras seguras con `set -euo pipefail`, aplicable a la creación de plantillas de scripts de despliegue.
- Tutoría técnica de nivel introductorio: al cubrir matemáticas, física, química, biología y conceptos de deep learning, puede usarse en entornos educativos para responder preguntas cortas y generar ejemplos de código explicativos.
- Despliegue en entornos con CPU: el autor reporta una latencia media de 15,21 s en CPU (14 hilos, `max_new_tokens=96`), lo que permite servir el modelo en máquinas sin GPU para tareas de baja concurrencia.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor en la model card, obtenidos sobre el checkpoint recargado (`artifacts/nova_v360_standalone`). No son benchmarks estándar de la comunidad y no se han contrastado de forma independiente.

Métricas globales:

| Metrica | Valor |
|---|---|
| Coding probe token accuracy (58 filas, 15 lenguajes, 2073 tokens) | 97,83 % |
| Coding probe loss | 0,0969 |
| Coding probe perplexity (PPL) | 1,10 |
| Real-time live generation & retention probes | 12/13 (92,31 %) |
| Latencia media de generación en CPU (14 hilos, `max_new_tokens=96`) | 15,21 s |

Precisión por lenguaje en el coding probe:

| Lenguaje | Tokens evaluados | Precisión (%) | Loss |
|---|---:|---:|---:|
| Swift | 144 | 99,31 | 0,0479 |
| Python | 132 | 99,24 | 0,0255 |
| Go | 147 | 98,64 | 0,0473 |
| Ruby | 121 | 98,35 | 0,0692 |
| Java | 174 | 98,28 | 0,0524 |
| C++ | 162 | 98,15 | 0,0557 |
| TypeScript | 156 | 98,08 | 0,0711 |
| PHP | 155 | 98,06 | 0,1026 |
| JavaScript | 137 | 97,81 | 0,0482 |
| Rust | 166 | 97,59 | 0,0832 |
| Bash | 81 | 97,53 | 0,2231 |
| Verilog | 62 | 96,77 | 0,1670 |
| SQL | 118 | 96,61 | 0,2188 |
| C | 175 | 96,57 | 0,1348 |
| Kotlin | 143 | 95,80 | 0,2233 |

Probes en vivo (12/13 correctos): Python (palíndromo), JavaScript (Two Sum O(n)), TypeScript (búsqueda binaria), C++ (Dijkstra con `priority_queue`), Java (paréntesis balanceados con `ArrayDeque`), Go (Kadane), Rust (mochila 0/1), SQL (`DENSE_RANK`), Bash (`set -euo pipefail`), Verilog (flip-flop D síncrono), y dos probes de retención de conocimiento (identidad del creador y definición de deep learning). El único fallo fue en C (GCD euclídeo), donde el modelo generó una versión recursiva válida pero sin la palabra clave `while` esperada por el evaluador.

## Requisitos de hardware

- VRAM estimada: en `float32` (checkpoint publicado) el modelo ocupa aproximadamente 1,45 GB de pesos, más overhead de activaciones y contexto; en la práctica cabe en cualquier GPU con 4 GB o más. En `fp16`/`bf16` (si se convierte) rondaría 0,75 GB y en cuantizaciones de 8 o 4 bits por debajo de 0,5 GB.
- GPU recomendadas: el modelo es lo bastante pequeño para ejecutarse en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con suficiente memoria; también es viable en CPU (latencia reportada de 15,21 s para 96 tokens nuevos con 14 hilos).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: `transformers` (vía Python), ONNX Runtime (el repo incluye pesos ONNX), servidor web propio del autor (`serve_nova_v360_web.py` con endpoint `POST /v1/generate` y playground en `http://localhost:8080/`), y `text-generation-inference` (el Hub lo etiqueta como `endpoints_compatible`). No se documenta soporte nativo de llama.cpp, Ollama ni vLLM, aunque al ser un checkpoint de `transformers` compatible con arquitectura llama podría convertirse.
- Latencia y throughput: 15,21 s de media en CPU con 14 hilos y 96 tokens nuevos; en los probes en vivo las latencias oscilan entre 2,05 s (Bash) y 35,16 s (Java). No se publican datos de throughput en GPU.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la información disponible. Como referencia estructural, se puede situar frente a otros modelos pequeños de generación de código de tamaño similar, aunque los datos de rendimiento de esos modelos no forman parte de la información proporcionada y no deben asumirse comparables:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `nova-v361-82m` | 361,82 M | 8192 | Apache 2.0 | Hugging Face (safetensors + ONNX) |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible |

No disponible comparativa con benchmarks estándar (HumanEval, MMLU, GSM8K) frente a otros modelos.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Las métricas publicadas (97,83 % de token accuracy, PPL 1,10) proceden de probes internos del autor sobre un conjunto muy reducido (2073 tokens, 58 filas) y no equivalen a benchmarks estándar; deben interpretarse con cautela.
- El alcance declarado es de respuestas concisas de hasta ~144 tokens; no está pensado para generación de código multiarchivo ni para razonamiento largo.
- No se documenta entrenamiento con RLHF/DPO ni datos de instrucción a gran escala, por lo que el riesgo de alucinación en preguntas abiertas de ciencia o conocimiento NOVA es relevante y no está cuantificado.
- El prompt debe seguir el formato `### Question:\n...\n\n### Answer:\n`; fuera de ese formato el comportamiento puede degradarse.
- El fallo documentado en C (GCD) muestra que el modelo puede producir soluciones válidas pero no ajustadas a la convención esperada por el evaluador, lo que implica que la salida debe validarse siempre con tests.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no publica información sobre sesgos ni sobre la composición del dataset de entrenamiento.
- El checkpoint está en `float32`, lo que incrementa el tamaño en disco y memoria frente a versiones en `fp16`/`bf16`; no se ofrecen cuantizaciones GGUF oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/vishwanathtanmai/nova-v361-82m
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos adicionales.
