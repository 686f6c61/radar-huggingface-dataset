# Xylolabs/INTELLECT-4-NVFP4

## Resumen

INTELLECT-4-NVFP4 es una cuantización en formato NVFP4 (4 bits) del modelo INTELLECT-4 de Prime Intellect, publicada por Xylolabs. El modelo original es un Mixture-of-Experts de 284.000 millones de parámetros totales y 13.000 millones activos, entrenado a partir de DeepSeek-V4-Flash-Base para tareas agénticas de larga duración (long-horizon agentic work). La cuantización reduce el peso en disco de 296,30 GB (MXFP8) a 166,44 GB, distribuidos en 44 ficheros, cuantizando únicamente las 43 capas de expertos MoE enrutados (256 expertos por capa) con escalas compartidas para w1 y w3.

La relevancia de esta versión radica en que permite ejecutar un modelo de 284.000 millones de parámetros en dos GPUs de centro de datos con 141 GB de VRAM cada una (H200 o Blackwell), con una degradación medida pequeña frente al modelo de referencia: divergencia KL media de 0,031985 en modo W4A16 y 0,077247 en modo W4A4, con una concordancia Top-1 del 93,97% y del 90,86% respectivamente. Es la alternativa práctica al modelo en BF16 o MXFP8 cuando no hay presupuesto de memoria para ellos.

Está pensada para despliegue con vLLM y requiere una versión con soporte del modo `intellect4` para chat y tool calling, disponible en la rama principal de vLLM desde el 17 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (DeepSeek-V4-Flash), 43 capas de expertos enrutados con 256 expertos por capa |
| Parámetros totales | 284.000 millones (modelo base) |
| Parámetros activos | 13.000 millones (modelo base) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | NVFP4 (4 bits, bloque de 16) en expertos enrutados; atención, expertos compartidos, routers, embeddings y head sin cuantizar; modos W4A16 y W4A4; formato original del modelo base en MXFP8 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers), 44 shards, 166,44 GB |

## Arquitectura y entrenamiento

El modelo base INTELLECT-4 es un Mixture-of-Experts derivado de DeepSeek-V4-Flash-Base, con 284.000 millones de parámetros totales y 13.000 millones activos. Prime Intellect lo entrenó en post-entrenamiento para funcionar nativamente como recursive language model (RLM): el modelo actúa escribiendo Python en un kernel persistente, llama a herramientas desde el código, compacta su propio contexto para operar más allá de la ventana nominal y delega subtareas en subagentes. Esa capacidad se explota con el harness Prime Agent. El entrenamiento se realizó con prime-rl y verifiers, según los repositorios enlazados.

La versión de Xylolabs aplica cuantización NVFP4 con ModelOpt sobre el checkpoint `443d0b7be99c`. Solo se cuantizan las 43 capas de expertos MoE enrutados, con bloques de 16 y escalas unificadas para los tensores w1 y w3; el resto de componentes quedan intactos. Hay dos variantes de cómputo: W4A16 (pesos 4 bits, activaciones 16 bits) y W4A4 (pesos y activaciones 4 bits). La cuantización no reproduce el esquema de tokenizador/chat template del original: el modelo no incluye plantilla Jinja de chat y vLLM debe usar el modo `intellect4` con parser de razonamiento y de tool calling, o bien renderizar los prompts con Prime Intellect renderers y enviar IDs de token al endpoint de completions.

## Capacidades

- Generación de texto y razonamiento de larga duración para tareas agénticas.
- Ejecución de código Python en un kernel persistente como mecanismo de acción (recursive language model).
- Llamada a herramientas desde el código generado (tool calling / function calling) mediante el parser `intellect4` de vLLM.
- Delegación de subtareas a subagentes y razonamiento multi-paso.
- Compactación autónoma del contexto para trabajar más allá de la ventana de contexto nominal.
- Razonamiento con modo de pensamiento (reasoning parser `intellect4`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se menciona soporte de visión ni de audio.

## Casos de uso

- Agentes de programación de largo horizonte: el modelo puede mantener tareas de varias horas escribiendo Python en un kernel persistente, llamando a herramientas y compactando su propio contexto cuando se acerca al límite de la ventana. Es el escenario para el que fue diseñado.
- Orquestación de subagentes: un pipeline puede usar INTELLECT-4 como planificador que delega subtareas a modelos menores o a procesos hijos mediante subagentes, reduciendo el coste total de la tarea.
- Automatización de tareas de conocimiento (knowledge work): el informe del autor reporta una puntuación del 62,0% en esta categoría; es adecuado para flujos que mezclan consulta de documentos y ejecución de código.
- Generación de código asistida con ejecución verificada: al llamar a herramientas desde código, el modelo puede ejecutar tests y validar sus propias salidas dentro del mismo bucle agéntico antes de responder.
- Investigación en modelos recursivos (RLM): el checkpoint permite reproducir experimentos sobre compactación de contexto y delegación a subagentes con un modelo abierto y licencia MIT.
- Despliegue en clústeres de dos GPUs H200 o Blackwell: las organizaciones con dos nodos GPU de 141 GB pueden ejecutar el modelo completo sin recurrir a BF16 ni MXFP8, gracias a los 166,44 GB de pesos.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantización frente a `PrimeIntellect/INTELLECT-4` (`443d0b7be99c`), medidos en GPU NVIDIA CUDA sobre WikiText-2, chat y texto reservado, con 8.176 tokens predichos por partición:

| Cuantización | Tamaño | Wiki KL | Chat KL | Texto reservado KL | KL media | Top-1 media |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 166,44 GB | 0,060188 | 0,014937 | 0,020830 | 0,031985 | 93,97% |
| Xylolabs NVFP4 (W4A4) | 166,44 GB | 0,165349 | 0,028501 | 0,037891 | 0,077247 | 90,86% |

Puntuaciones del modelo base INTELLECT-4 según el autor: 54,3% global, 43,2% en programación y 62,0% en trabajo de conocimiento. No se detallan en la información disponible los benchmarks individuales (MMLU, HumanEval, GSM8K) ni su comparación numérica con otros modelos.

## Requisitos de hardware

- VRAM: al menos 176 GB totales repartidos entre 2 GPUs de 141 GB (Hopper o Blackwell); los pesos ocupan 166,44 GB.
- GPUs recomendadas: 2x NVIDIA H200 con tensor paralelismo 2. Comando validado por el autor: `vllm serve Xylolabs/INTELLECT-4-NVFP4 --tensor-parallel-size 2 --quantization modelopt_fp4 --trust-remote-code --kernel-config '{"enable_jit_warmup": false}'`.
- Ajustes de la configuración validada: `--max-model-len 4096`, `--max-num-seqs 8` y 4 GiB de KV cache. La opción de desactivar el JIT warm-up se incluye porque el warm-up colgaba la carga.
- No cabe en GPUs de consumo: 166,44 GB de pesos no caben en RTX 4090 ni RTX 5090.
- Despliegue: vLLM 0.35.0 para inferencia; para chat y tool calling es necesario el modo `intellect4`, presente en la rama principal de vLLM desde el 17 de diciembre de 2026 y ausente en las releases hasta 0.35.0. Alternativa sin release: renderizar con Prime Intellect renderers y enviar IDs de token al endpoint de completions.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Licencia | Notas |
|---|---|---|---|---|
| INTELLECT-4-NVFP4 (este) | NVFP4, 4 bits en expertos | 166,44 GB | MIT | Requiere 176 GB de VRAM en 2 GPUs |
| INTELLECT-4 MXFP8 | MXFP8 | 296,30 GB | MIT | Checkpoint de referencia usado para medir la KL |
| INTELLECT-4 BF16 | BF16 | No disponible | MIT | Publicado en PrimeIntellect/INTELLECT-4-BF16 |
| INTELLECT-4-Strata-tt-model (Xylolabs) | Strata | No disponible | No disponible | Otra cuantización de Xylolabs del mismo modelo |

No hay datos comparativos de benchmarks frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo no incluye plantilla Jinja de chat; usarlo en modo chat exige el modo `intellect4` de vLLM, que no está en ninguna release hasta la 0.35.0, o el renderizado externo de prompts con Prime Intellect renderers.
- La variante W4A4 presenta una degradación notablemente mayor que W4A16: KL media de 0,077247 frente a 0,031985, y Top-1 del 90,86% frente al 93,97%. Para tareas sensibles a la fidelidad, W4A16 es la opción recomendada.
- Solo los expertos enrutados están cuantizados; el resto mantiene precisión original, lo que limita el ahorro adicional de memoria.
- El arranque con el JIT warm-up por defecto de vLLM colgaba al cargar el modelo según el autor; es necesario desactivarlo.
- Con `--max-model-len 4096` y `--max-num-seqs 8` como configuración validada, el contexto útil en despliegue es muy inferior al nominal; el caso de uso de compactación de contexto mitiga el problema pero no lo elimina.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- El recuento de descargas (272) y likes (5) indica un modelo reciente y con poca validación de la comunidad.
- Licencia MIT para el empaquetado de la cuantización (Copyright 2026 Jiyong Youn y Xylolabs Inc.), con ficheros LICENSE y NOTICE que conviene revisar antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Variante BF16: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- Modelo preentrenado de referencia: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Otra cuantización de Xylolabs: https://huggingface.co/Xylolabs/INTELLECT-4-Strata-tt-model
- Informe técnico: https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog de INTELLECT-4: https://www.primeintellect.ai/blog/intellect-4
- prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- verifiers: https://github.com/PrimeIntellect-ai/verifiers
- Prime Agent: https://github.com/PrimeIntellect-ai/prime-agent
- renderers: https://github.com/PrimeIntellect-ai/renderers
- Desglose de benchmarks: BENCHMARKS.md en el repositorio del modelo
- Concordancia por tamaño: accuracy-by-size.csv en el repositorio del modelo
- Gráfico de KL: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de Top-1: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4/resolve/main/accuracy-top1-dark.png
- Frontera de Pareto: https://huggingface.co/PrimeIntellect/INTELLECT-4/resolve/main/pareto-frontier.png
