# Xylolabs/d1-3B-GGUF

## Resumen

d1-3B-GGUF es la versión cuantizada en formato GGUF del modelo LiquidAI/d1-3B, un modelo de decisión multimodal de 3,1B parámetros desarrollado por Xylolabs a partir de los pesos del modelo base de Liquid AI. No es un modelo conversacional generativo: recibe un estado (texto, JSON, imágenes o una combinación) junto con un conjunto de preguntas y devuelve respuestas tipadas y calibradas en un único pase hacia delante, sin generar tokens de salida.

El modelo base está construido sobre LFM2.5-VL-3B e incorpora un codificador visual SigLIP2 NaFlex de 400M parámetros, con una longitud de contexto de 32.768 tokens y un vocabulario de 128.000 entradas. La cuantización con imatrix de Xylolabs permite ejecutar el modelo en GPUs de consumo con pérdidas de calidad medidas frente a BF16, lo que resulta relevante para pipelines de decisión de baja latencia en producción.

Su relevancia radica en que cubre una categoría distinta a la de los LLM de chat: tareas de enrutamiento, moderación, clasificación, reranking y guardrails de agentes, donde el coste de generar texto es innecesario. Según la model card, obtiene 48,57 en el Decision Index 0.2.1, la mejor puntuación por debajo de 10B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base LFM2.5-VL-3B) con codificador visual SigLIP2 NaFlex 400M |
| Parametros totales | 3,12B (metadatos del Hub: 2.697.198.592) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M; proyector visual mmproj Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | GGUF (safetensors en el modelo base LiquidAI/d1-3B) |

## Arquitectura y entrenamiento

El modelo se construye sobre LFM2.5-VL-3B, un modelo visión-lenguaje de propósito general de 3,1B parámetros, y se post-entrena específicamente para emitir decisiones calibradas en un único pase con cero tokens de salida. El componente visual es un SigLIP2 NaFlex shape-optimized de 400M parámetros, lo que permite procesar imágenes y texto dentro del mismo estado de entrada. El vocabulario es de 128.000 tokens y la ventana de contexto alcanza los 32.768 tokens.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el post-entrenamiento. La innovación destacable es el paradigma de decisión en un solo pase: en lugar de generar texto, el modelo produce respuestas tipadas (sí/no, selección entre opciones nombradas, puntuaciones) directamente, lo que reduce la latencia a milisegundos. La cuantización de Xylolabs emplea imatrix y publica métricas de divergencia KL frente a BF16 en WikiText-2, chat y texto held-out.

## Capacidades

- Decisión multimodal: acepta texto, JSON, imágenes o mezclas en un mismo estado y devuelve respuestas tipadas calibradas.
- Respuestas sí/no, selección entre opciones nombradas y puntuaciones numéricas.
- Procesamiento de imágenes mediante el codificador SigLIP2 NaFlex (puntuación de 74,1 en 11 benchmarks públicos de imagen).
- Clasificación de intención y tema, enrutamiento y triaje.
- Reranking y puntuación tipo LLM-as-a-judge.
- Guardrails y comprobaciones de extracción en pipelines de agentes.
- No es un modelo de chat y no genera texto libre.
- Soporte de tool calling y agentes multi-paso: no disponible como capacidades nativas; el modelo está pensado para integrarse como componente de decisión dentro de pipelines de agentes.
- Capacidades multilingües: no disponible.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo recibe el mensaje del usuario y una lista de departamentos nombrados y devuelve la opción seleccionada en un solo pase, con latencia de milisegundos, integrándose en un pipeline que después deriva al agente o modelo generativo correspondiente.
- Moderación de contenido: clasifica texto e imágenes como aptos o no aptos mediante respuestas sí/no calibradas, útil como filtro previo antes de un LLM generativo.
- Triaje de tickets con contexto largo: gracias a los 32.768 tokens de contexto puede procesar historiales extensos y decidir prioridad o categoría sin generar texto.
- Reranking en sistemas de recuperación: puntúa pares consulta-documento para reordenar resultados de búsqueda, aprovechando la salida de puntuación calibrada.
- Inspección visual automatizada: con el codificador SigLIP2 evalúa imágenes junto a preguntas concretas (por ejemplo, verificar si una foto cumple un criterio), sin necesidad de un VLM generativo.
- Guardrails de agentes: comprueba si una acción propuesta por un agente cumple una política antes de ejecutarla, devolviendo una decisión binaria o una opción de una lista.
- LLM-as-a-judge en evaluación de pipelines: puntúa respuestas de otros modelos frente a criterios definidos, con coste y latencia muy inferiores a los de un modelo generador.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a BF16 (divergencia KL y acuerdo Top-1), no benchmarks de tareas estándar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 2,87 GB | 0,00159 | 0,00054 | 0,00140 | 0,00118 | 98,31% |
| Q6_K | 2,22 GB | 0,00565 | 0,00218 | 0,00636 | 0,00473 | 96,52% |
| Q5_K_M | 1,94 GB | 0,01561 | 0,00537 | 0,01271 | 0,01123 | 94,74% |
| Q5_K_S | 1,90 GB | 0,01729 | 0,00584 | 0,01324 | 0,01212 | 94,44% |
| Q4_K_M | 1,67 GB | 0,05071 | 0,01779 | 0,04180 | 0,03676 | 90,38% |
| Q4_K_S | 1,60 GB | 0,05154 | 0,01921 | 0,04227 | 0,03767 | 90,17% |
| IQ4_NL | 1,59 GB | 0,06502 | 0,02402 | 0,05290 | 0,04731 | 89,26% |
| IQ4_XS | 1,52 GB | 0,06747 | 0,02492 | 0,05421 | 0,04887 | 89,25% |
| Q3_K_M | 1,37 GB | 0,14985 | 0,05906 | 0,12217 | 0,11036 | 83,75% |

Resultados del modelo base reportados en la model card: 48,57 en Decision Index 0.2.1 (mejor modelo de decisión por debajo de 10B, por delante de Decider 35B-A3B con 47,11) y 74,1 en 11 benchmarks públicos de imagen (LFM2.5-VL-3B: 73,9). Latencia: 8 ms por decisión en NVIDIA RTX 4090, 9 ms en AMD MI325X y 30 ms en Apple M5 Pro.

## Requisitos de hardware

- VRAM estimada: entre 1,4 GB (Q3_K_M) y 2,9 GB (Q8_0) para los pesos; añadir aproximadamente 0,58 GB del proyector visual mmproj Q8_0 en tareas con imagen.
- GPU recomendadas: NVIDIA RTX 4090 (8 ms por decisión reportados), AMD MI325X (9 ms) y Apple M5 Pro (30 ms).
- Cabe en GPUs de consumo: sí, cualquier GPU con 4 GB o más de VRAM puede ejecutar las cuantizaciones Q4_K_M o superiores; las cuantizaciones IQ4_XS y Q3_K_M están orientadas a entornos con memoria limitada.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli con `-ngl 99`), y cualquier runtime compatible con GGUF; el modelo base puede cargarse con transformers >= 5.14 usando `trust_remote_code=True`.
- Latencia y throughput: 8 ms por decisión en RTX 4090, 9 ms en MI325X, 30 ms en Apple M5 Pro; el throughput no está reportado de forma explícita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-3B (LiquidAI) | 3,12B | 32.768 | Decision Index 0.2.1: 48,57; imagen: 74,1 | LFM Open License v1.0 | Hugging Face (base y GGUF) |
| Decider 35B-A3B | 35B (MoE) | no disponible | Decision Index 0.2.1: 47,11 | no disponible | no disponible |
| LFM2.5-VL-3B | 3,1B | no disponible | Imagen: 73,9 | LFM Open License v1.0 | Hugging Face |

El modelo comparable más directo es Decider 35B-A3B, que queda por detrás en el Decision Index pese a ser mucho mayor. Frente a su base LFM2.5-VL-3B, d1-3B mejora ligeramente en tareas de imagen y añade el paradigma de decisión en un solo pase.

## Limitaciones y advertencias

- No es un modelo de chat: no genera texto libre, por lo que no debe usarse para conversación ni redacción.
- La model card no documenta sesgos conocidos ni tasas de alucinación; al tratarse de un modelo de decisión, el riesgo se traslada a decisiones incorrectas calibradas, no a texto inventado.
- Idiomas soportados no disponibles: no hay garantía documentada de cobertura multilingüe.
- Licencia LFM Open License v1.0: es una licencia "other" con términos propios; conviene revisar el archivo LICENSE antes de uso comercial.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M) muestran degradación notable (Top-1 del 83,75% en Q3_K_M); para producción se recomienda Q5_K_M o superior.
- Requiere llama.cpp con soporte multimodal (llama-mtmd-cli) y el archivo mmproj para tareas con imagen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: la cuantización es reciente y no cuenta aún con validación comunitaria amplia.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/Xylolabs/d1-3B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- LFM2.5-VL-3B: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Blog de Liquid AI sobre d1: https://www.liquid.ai/blog/open-d1
- Demos (Open d1 Arcade): https://huggingface.co/spaces/LiquidAI/system-one-arcade
- Playground LFM: https://playground.liquid.ai/
- Documentación LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Paper referenciado (arXiv:2511.23404): https://arxiv.org/abs/2511.23404
