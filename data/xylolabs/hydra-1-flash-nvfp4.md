# Xylolabs/hydra-1-flash-NVFP4

## Resumen

hydra-1-flash-NVFP4 es una cuantización NVFP4 (formato de 4 bits de NVIDIA) del modelo Perplexity Hydra 1 Flash, publicada por Xylolabs. El modelo original es un MoE de 321.000 millones de parámetros con 288 expertos por capa y 8 activos por token, desarrollado por Perplexity AI a partir de GLM-5.3-Flash mediante RL asíncrono a gran escala para investigación web en modo agente único y multiagente. Esta versión cuantizada reduce el checkpoint FP8 original de 328,37 GB a 204,43 GB repartidos en 48 shards de safetensors.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento agéntico de escala frontera en hardware Blackwell (DGX Spark, H200, B200) con una pérdida de fidelidad medida y documentada. Xylolabs publica métricas de divergencia KL frente al checkpoint FP8 de referencia, lo que facilita evaluar el compromiso entre tamaño y precisión antes de desplegar. El modelo base está orientado a tareas de búsqueda, coordinación multiagente y ejecución de código en sandbox, no a generación de texto genérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (288 expertos por capa, 8 activos por token) con torre de visión y MTP en capa 45 |
| Parametros totales | 321.000 millones (modelo base) |
| Parametros activos | 8 de 288 expertos por token (número absoluto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt, group_size=16), W4A16_NVFP4 y W4A4_NVFP4; también GGUF, MLX 8/6/4/3 bits en repos separados |
| Idiomas soportados | no disponible en la model card (evaluación con texto en inglés y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 204,43 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE derivado de zai-org/GLM-5.3-Flash con 321.000 millones de parámetros totales y 288 expertos por capa, de los cuales 8 se activan por token. El post-entrenamiento consistió en RL puro (LoRA de rango 32, CISPO con centrado top-k de scores, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica más coste de herramientas), sin supervisión sobre los mensajes entre agentes. Se entrenaron aproximadamente 212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 días.

En esta versión cuantizada, los bloques MLP densos (capas 0 a 2) y todos los expertos MoE enrutados de las capas 3 a 44 usan pesos de 4 bits E2M1 con escalas de bloque FP8 E4M3 y escalas de entrada calibradas. Permanecen en BF16 del upstream la torre de visión, los embeddings de tokens, `lm_head`, los bloques de atención, los expertos compartidos, los routers, las layer norms y los pesos MTP de la capa 45. El pipeline declarado es image-text-to-text, lo que confirma soporte multimodal de entrada.

## Capacidades

- Razonamiento agéntico de un solo paso y multiagente con coordinación asíncrona sobre un tablero de mensajes compartido.
- Búsqueda web y ejecución de código en sandbox JavaScript como herramientas nativas del entrenamiento.
- Investigación web multi-paso con esfuerzo de razonamiento configurable (niveles low, high y max).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling y function calling implícito en el entrenamiento por RL con herramientas.
- Capacidad de escalar el número de pares (K) en un equipo de agentes, con generalización zero-shot a K=8 y K=16.
- Multilingüe no documentado explícitamente; la evaluación incluye texto en inglés y coreano.
- Modo de pensamiento con etiquetas think según el entrenamiento de esfuerzo mixto (no confirmado en la model card de esta cuantización).

## Casos de uso

- Investigación web automatizada: el modelo está entrenado específicamente para lanzar búsquedas, leer resultados y sintetizar respuestas con citas. Su entrenamiento por RL sobre WANDR lo hace adecuado para tareas de research profundo donde la latencia y el coste de herramientas importan.
- Agentes multiagente para tareas de análisis: con K=4 pares el modelo coordina subtareas sobre un tablero compartido y reduce la latencia modelada de 97 a 69,3 minutos frente a K=1, según los datos del informe técnico. Es aplicable a pipelines de análisis financiero o legal.
- Investigación legal asistida: en Legal Research Bench v2 de Vals AI alcanza 55,77% a 0,09 USD por tarea, el mejor modelo de pesos abiertos en la fecha de publicación. Uso realista: recuperación y redacción de memorandos con verificación de fuentes.
- Agentes financieros: en Finance Agent v2.1 obtiene 63,52% a 0,06 USD por tarea frente a 60,59% del base. Aplicable a extracción y conciliación de datos financieros con herramientas de retrieval.
- Ejecución de código en sandbox para tareas de data analysis: el modelo puede escribir y ejecutar JavaScript en el sandbox del harness de Perplexity para validar hipótesis sobre datos recuperados.
- Despliegue en infraestructura Blackwell de alta densidad: al ocupar 204,43 GB en NVFP4, es viable en 2x DGX Spark (256 GB) o 2x H200/B200, lo que permite servir un modelo de 321B en un nodo de dos GPU con vLLM, TensorRT-LLM o SGLang.
- Evaluación de cuantización en producción: las métricas KL publicadas permiten usar esta versión como referencia para comparar otras cuantizaciones del mismo base antes de elegir el checkpoint final.

## Benchmarks y rendimiento

Evaluación de la cuantización frente al checkpoint FP8 upstream dequantizado a BF16, en NVIDIA DGX Spark, ventanas de 512 tokens sobre WikiText-2, transcripciones de chat formateadas y texto held-out en inglés y coreano:

| Cuantización | Tamaño | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 204,43 GB | 0,071948 | 0,270599 | 0,055372 | 0,132640 | 91,39% | 91,50% | 6/7 |
| Xylolabs W4A4_NVFP4 | 204,43 GB | 0,123862 | 0,376254 | 0,087802 | 0,195973 | 88,47% | 89,27% | 7/7 |

Resultados del modelo base (Hydra 1 Flash) en evaluaciones externas:

| Benchmark | Resultado | Referencia |
|---|---|---|
| WANDR, K=1, esfuerzo alto | Mejora >35 puntos porcentuales sobre GLM-5.3-Flash a esfuerzo equivalente | Informe técnico Perplexity |
| WANDR, K=4, esfuerzo alto | 80,6% de recompensa media (frente a 65,5% en K=1) | Informe técnico Perplexity |
| Legal Research Bench v2 (Vals AI) | 55,77% a 0,09 USD/tarea | Mejor modelo open-weight a 16/12/2026 |
| Finance Agent v2.1 (Vals AI) | 63,52% a 0,06 USD/tarea | Frente a 60,59% de GLM-5.3-Flash |

## Requisitos de hardware

- VRAM estimada: 204,43 GB de pesos en NVFP4; el espacio total en GPU debe superar esa cifra para incluir KV cache y activaciones. No hay cifra oficial de VRAM total de inferencia.
- GPU recomendadas: NVIDIA Blackwell. La model card cita explícitamente 2x DGX Spark (256 GB) o 2x NVIDIA H200/B200.
- Consumer GPU: no cabe en GPU de consumo (RTX 4090 tiene 24 GB). No es viable en hardware no Blackwell para NVFP4 nativo.
- Opciones de despliegue: vLLM, TensorRT-LLM y SGLang mediante runtimes NVIDIA ModelOpt NVFP4. Existen versiones GGUF (para llama.cpp) y MLX 8/6/4/3 bits en repositorios separados de Xylolabs.
- Latencia y throughput: no disponibles para esta cuantización. El informe técnico del base menciona latencia modelada de 97 minutos (K=1) y 69,3 minutos (K=4) en tareas WANDR de esfuerzo alto, pero no son cifras de throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hydra-1-flash-NVFP4 (esta ficha) | 321B MoE, 8/288 activos | no disponible | MIT | Hugging Face, vLLM/TensorRT-LLM/SGLang | Cuantización NVFP4 de Hydra 1 Flash; 204,43 GB |
| perplexity-ai/hydra-1-flash | 321B MoE, 8/288 activos | no disponible | MIT | Hugging Face | Base FP8-GPTQ de 328,37 GB; referencia de calidad |
| zai-org/GLM-5.3-Flash | 321B MoE, 8/288 activos | no disponible | no disponible | Hugging Face | Modelo base del que deriva Hydra; sin RL agéntico |
| Claude Opus 5.5 / Sonnet 5.5 | no disponible | no disponible | propietaria | API | Referencia de comparación en WANDR; Hydra iguala a Opus a menor coste por tarea según el informe |

## Limitaciones y advertencias

- La cuantización introduce divergencia respecto al FP8: el Mean KL de W4A4_NVFP4 (0,196) es casi un 50% superior al de W4A16_NVFP4 (0,133), y la coincidencia Top-1 baja de 91,39% a 88,47% en WikiText-2. Para tareas sensibles a precisión, preferir W4A16.
- El Question Check pasa de 6/7 en W4A16 a 7/7 en W4A4, lo que sugiere que las métricas de KL no capturan por completo el comportamiento en tareas de razonamiento; conviene evaluar ambos checkpoints en el caso de uso concreto.
- Riesgo de alucinación no cuantificado en la model card; el modelo está entrenado para investigación con herramientas, por lo que el uso sin retrieval puede degradar la fiabilidad.
- Idiomas soportados no documentados; la evaluación se limita a inglés y coreano. El rendimiento en castellano no está verificado.
- Longitud de contexto no disponible en la información proporcionada; no asumir ventanas largas sin verificar en el repositorio del base.
- Requiere hardware Blackwell para NVFP4 nativo; no es desplegable en GPU Ampere o Ada sin recurrir a las versiones GGUF o MLX.
- La licencia MIT se hereda del base con atribución en NOTICE; revisar el NOTICE antes de redistribuir en productos comerciales.
- El repositorio tiene 97 descargas y 0 likes en el momento de la consulta; es una cuantización reciente (creada el 17/12/2026) sin validación comunitaria extensa.
- El tamaño del repo (204,5 GB) implica costes de almacenamiento y transferencia considerables; planificar la descarga en infraestructura con espacio suficiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Versión GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Versión MLX 8 bits: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Versión MLX 6 bits: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Versión MLX 4 bits: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Versión MLX 3 bits: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/hydra-1-flash-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Harness y CLI de Hydra: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Vals AI Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Vals AI Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
- BENCHMARKS.md: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4/blob/main/accuracy-by-size.csv
