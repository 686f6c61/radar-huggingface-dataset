# Xylolabs/INTELLECT-4-NVFP4

## Resumen

INTELLECT-4-NVFP4 es la versión cuantizada a NVFP4 de INTELLECT-4, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Prime Intellect. El modelo original parte de DeepSeek-V4-Flash-Base y se post-entrena para tareas agénticas de largo horizonte, con 284.000 millones de parámetros totales y 13.000 millones activos. La cuantización NVFP4 la firma Xylolabs mediante ModelOpt, reduciendo el repositorio de 296,30 GB (MXFP8) a 166,44 GB en 44 shards.

Su relevancia radica en dos frentes: por un lado, INTELLECT-4 se presenta como un modelo de lenguaje recursivo (RLM) nativo, capaz de escribir Python en un kernel persistente, compactar su propio contexto y delegar subtareas a sub-agentes; por otro, esta versión cuantizada hace viable el despliegue del modelo en un número reducido de GPU de centro de datos (dos H200 o Blackwell de 141 GB) manteniendo una fidelidad alta frente al modelo original (KL media de 0,032 en W4A16 y Top-1 del 93,97 %).

La ficha describe tanto la variante cuantizada como las características heredadas del modelo base, indicando explícitamente cuándo un dato no está disponible en la información consultada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (DeepSeek-V4-Flash), 43 capas de expertos enrutados con 256 expertos por capa |
| Parametros totales | 284B |
| Parametros activos | 13B |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | NVFP4 (bloque de 16, escalas unificadas `w1`/`w3` en expertos enrutados); atención, expertos compartidos, routers, embeddings y head permanecen en MXFP8 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (44 shards, 166,44 GB) |

## Arquitectura y entrenamiento

INTELLECT-4 es un transformer MoE derivado de DeepSeek-V4-Flash-Base. La cuantización de Xylolabs convierte únicamente las 43 capas de expertos enrutados (256 expertos por capa) a NVFP4 con bloques de 16 elementos y escalas unificadas para `w1` y `w3`; el resto de componentes (atención, expertos compartidos, routers, embeddings y cabeza de salida) se mantienen en MXFP8. El resultado son dos configuraciones evaluadas: W4A16 (pesos en 4 bits, activaciones en 16) y W4A4 (pesos y activaciones en 4 bits).

El post-entrenamiento del modelo base lo orienta a trabajo agéntico de largo horizonte bajo el paradigma de lenguaje recursivo (RLM): el modelo actúa escribiendo Python en un kernel persistente, invoca herramientas desde código, compacta su propio contexto para superar la ventana y delega subtareas a sub-agentes. Prime Intellect indica que el entrenamiento se realizó con sus herramientas `prime-rl` y `verifiers`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en tareas de conocimiento y trabajo agéntico.
- Escritura y ejecución de código Python dentro de un kernel persistente, con invocación de herramientas desde el propio código.
- Compactación autónoma de contexto para operar más allá de la ventana nominal.
- Delegación de subtareas a sub-agentes (orquestación multi-agente).
- Soporte de tool calling y function calling mediante los parsers `intellect4` de vLLM (`--tool-call-parser intellect4`, `--enable-auto-tool-choice`).
- Modo de razonamiento con parser dedicado (`--reasoning-parser intellect4`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas de ingeniería de software de largo horizonte: el modelo puede mantener un kernel Python persistente, escribir y ejecutar código, y compactar su contexto para resolver tareas que exceden una ventana de conversación convencional.
- Orquestación de agentes multi-paso: con delegación a sub-agentes y tool calling nativo, encaja en pipelines donde un agente coordinador reparte subtareas entre agentes especializados.
- Asistentes de análisis de datos reproducibles: al ejecutar código Python en un kernel persistente, puede cargar datasets, transformarlos y generar informes sin perder el estado entre pasos.
- Integración en harness agénticos como Prime Agent: el modelo está entrenado específicamente para el bucle de acción de un RLM, por lo que su uso en ese harness aprovecha al máximo sus capacidades.
- Despliegue en clústeres con VRAM limitada: la versión NVFP4 reduce el peso de 296,30 GB a 166,44 GB, permitiendo servir el modelo en dos GPU de 141 GB (H200 o Blackwell) con vLLM y `--tensor-parallel-size 2`.
- Evaluación de fidelidad de cuantización: los datos de KL y Top-1 publicados permiten comparar el comportamiento de W4A16 y W4A4 frente al modelo original antes de comprometerse con un despliegue productivo.
- Investigación sobre modelos de lenguaje recursivos: sirve como referencia práctica para estudiar compactación de contexto y delegación a sub-agentes en un modelo de 284B parámetros.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al modelo original `PrimeIntellect/INTELLECT-4` (commit `443d0b7be99c`), medidas sobre WikiText-2, chat y texto reservado (8.176 tokens predichos por split):

| Cuantización | Tamaño | Wiki KL | Chat KL | Held-out KL | KL media | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 166,44 GB | 0,060188 | 0,014937 | 0,020830 | 0,031985 | 93,97 % |
| Xylolabs NVFP4 (W4A4) | 166,44 GB | 0,165349 | 0,028501 | 0,037891 | 0,077247 | 90,86 % |

El modelo base INTELLECT-4 reporta una puntuación global media del 54,3 %, con 43,2 % en coding y 62,0 % en knowledge work, según la figura de frontera de Pareto incluida en su model card. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Requisitos de hardware

- VRAM estimada: el autor indica un mínimo de 176 GB totales de VRAM repartidos en dos GPU de 141 GB (Hopper o Blackwell).
- GPU recomendadas: NVIDIA H200 (141 GB) o Blackwell de 141 GB; el ejemplo de despliegue se validó con dos H200 y `--tensor-parallel-size 2`.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090, 5090, etc.) por el tamaño del repositorio (166,44 GB) y la necesidad de paralelismo tensorial.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4 --trust-remote-code` y `--kernel-config '{"enable_jit_warmup": false}'`. El modo chat requiere `--tokenizer-mode intellect4 --reasoning-parser intellect4 --tool-call-parser intellect4 --enable-auto-tool-choice`, disponible en la rama principal de vLLM desde 2026-12-17 pero no en releases hasta 0.35.0. Alternativamente, renderizar prompts con los renderers de Prime Intellect y enviar token IDs al endpoint de completions.
- Latencia y throughput: no disponibles en la información proporcionada. El ejemplo de despliegue usa `--max-model-len 4096`, `--max-num-seqs 8` y una caché KV de 4 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/INTELLECT-4-NVFP4 | 284B totales / 13B activos | No disponible | MIT | Hugging Face (166,44 GB) | Cuantización NVFP4 de INTELLECT-4; requiere 2 GPU de 141 GB |
| PrimeIntellect/INTELLECT-4 (MXFP8) | 284B totales / 13B activos | No disponible | MIT | Hugging Face (296,30 GB) | Modelo base cuantizado en MXFP8; mayor tamaño |
| PrimeIntellect/INTELLECT-4-BF16 | 284B totales / 13B activos | No disponible | MIT | Hugging Face | Versión sin cuantizar; mayor huella de memoria |
| DeepSeek-V4-Flash-Base | No disponible | No disponible | No disponible | Hugging Face | Modelo base sobre el que se post-entrena INTELLECT-4 |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas de KL y Top-1 publicadas para la cuantización.

## Limitaciones y advertencias

- La cuantización introduce divergencia respecto al modelo original: KL media de 0,032 en W4A16 y 0,077 en W4A4, con Top-1 del 93,97 % y 90,86 % respectivamente. En tareas sensibles a la precisión numérica conviene validar el impacto.
- INTELLECT-4 no incluye plantilla de chat Jinja; el uso conversacional depende del modo `intellect4` de vLLM, disponible solo en la rama principal desde 2026-12-17 y no en releases hasta 0.35.0. Sin él, hay que renderizar prompts con los renderers de Prime Intellect y usar el endpoint de completions.
- El despliegue exige al menos 176 GB de VRAM en dos GPU de 141 GB; no es viable en hardware de consumo.
- La opción `--kernel-config '{"enable_jit_warmup": false}'` es necesaria porque el warm-up JIT de vLLM se colgó al cargar el modelo en las pruebas del autor.
- El 2026-12-23 se corrigió la configuración de cuantización para listar las capas de atención y expertos compartidos que permanecen en MXFP8; sin esa corrección el repositorio no arrancaba en vLLM. Los pesos no cambiaron.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos de esta variante.
- La licencia MIT permite uso comercial, pero el modelo base tiene su propia licencia (MIT según la model card); conviene revisar `LICENSE` y `NOTICE` del repositorio.
- El recuento de parámetros de la tarjeta de Hugging Face está marcado como no verificado; no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Versión BF16: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- Modelo base de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Variante Strata de Xylolabs: https://huggingface.co/Xylolabs/INTELLECT-4-Strata-tt-model
- Informe técnico de INTELLECT-4: https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog de INTELLECT-4: https://www.primeintellect.ai/blog/intellect-4
- Repositorio prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- Repositorio verifiers: https://github.com/PrimeIntellect-ai/verifiers
- Harness Prime Agent: https://github.com/PrimeIntellect-ai/prime-agent
- Renderers de Prime Intellect: https://github.com/PrimeIntellect-ai/renderers
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4/blob/main/accuracy-by-size.csv
