# smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF es una variante cuantizada en GGUF del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario smoothovalrock (Clifford Swartz). Sobre el modelo base de meta-models, el autor aplica un proceso de destilación con dos profesores (Amazon Ergo 1.1T y DeepSeek-V4.1-Flash-1214), entrenamiento con Dr. GRPO en INT4 nativo y una técnica de abliteración quirúrgica denominada "Plato v2 Heretic" que elimina los rechazos del modelo sin degradar el razonamiento, el tool calling ni la visión.

El modelo tiene 27.854.794.240 parámetros (aproximadamente 30B, en punto flotante completo) y se distribuye en cuantización Q4_K dentro de un repositorio de 19.2 GB, lo que permite cargarlo en GPUs de 24 GB. Su propuesta principal es ofrecer un modelo "sin censura" que mantiene las capacidades del original: visión multimodal (ViT-G/14), codificación, llamadas a herramientas en paralelo y decodificación especulativa DFlash-2.

Es relevante porque demuestra que es posible aplicar abliteración sobre modelos comprimidos con razonamiento RL (Dr. GRPO) sin romper las transiciones de tokens de parada ni la gramática de tool calling, algo que el autor cuantifica con una divergencia KL de 0,00733 frente al modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con fusión ViT-G/14; decodificación especulativa DFlash-2 |
| Parámetros totales | 27.854.794.240 (aproximadamente 30B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona caché KV de 16K–32K) |
| Tipos de cuantización | Q4_K (INT4 nativo, quantization-aware training); GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | MITNC-1.0 (MIT + No Claude) para los deltas y trabajos derivados; pesos base Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-1.5-30B-INT4, un transformer multimodal con un codificador visual ViT-G/14 integrado en las capas 0–7. El autor aplica una destilación con dos profesores (Amazon-FMR/Ergo de 1.1T y DeepSeek-V4.1-Flash-1214 de 552B) mediante proyección de similitud lineal CKA y dos rondas de Dr. GRPO en INT4 nativo.

La innovación técnica principal es la abliteración no conmutativa "Plato v2 Heretic": en lugar de modificar todos los tensores, actúa quirúrgicamente sobre 76 de los 418 tensores Q4_K (18,2 %), concretamente los escritores residuales `attn_output` y `ffn_down` de las capas 8 a 45, mediante una transformación de similitud post-norm exacta sobre la retícula `block_q4_K` (gs=256). Las capas 0–7 (fusión multimodal ViT-G/14) y las capas 46–51 (gramática de tool calling y tap L49 de DFlash-2) permanecen intactas, junto con embeddings, `lm_head` y 209 RMSNorms en FP32. Según el autor, esto reduce los rechazos en held-out del 100 % al 3,1 % (modo low) y al 12,5 % (modo medium) con una KL de 0,00733, 9,5 veces menor que Qwen4-35B-A3B-Plato-v5-Heretic.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens (efficient-thinking, token-efficient).
- Codificación: el autor reporta 6/6 en una suite de tareas embebidas/agénticas (C bare-metal con COBS, corrección de bug en ring-buffer, Dijkstra en Python, matemáticas JSON de roofline GPU).
- Tool calling y function calling, incluido dispatch paralelo ATEM (reportado 6/6 en Polyglot & Parallel ATEM).
- Capacidades agénticas y razonamiento multi-paso.
- Visión multimodal (image-text-to-text) con OCR de alta resolución verificado en 3 paneles.
- Decodificación especulativa DFlash-2 integrada.
- Multilingüe: solo inglés según los metadatos.
- Modo "uncensored/abliterated": sin rechazos por defecto en las evaluaciones del autor.

## Casos de uso

- Asistente de codificación embebida: el modelo resuelve tareas de C bare-metal (framing COBS, bugs de ring-buffer) y algoritmos en Python, por lo que puede integrarse en pipelines de revisión y generación de código de bajo nivel con tool calling.
- Agente con visión para documentación técnica: al mantener intacta la fusión ViT-G/14 (capas 0–7), es adecuado para OCR de diagramas y capturas en flujos de extracción de información.
- Orquestación de herramientas en paralelo: el soporte ATEM permite lanzar varias llamadas a funciones simultáneas en agentes de automatización (por ejemplo, consultas a APIs de pinmux/timers en firmware).
- Despliegue local en GPU de 24 GB: con Q4_K y DFlash-2 cabe en una RTX 4090 o similar (~21,3 GiB con visión y caché KV de 16K–32K; ~16,2 GiB solo texto), útil para prototipos en estación de trabajo.
- Razonamiento matemático y JSON estructurado: los benchmarks del autor incluyen cálculos de roofline GPU en JSON, aplicable a generación de informes técnicos estructurados.
- Investigación sobre abliteración y seguridad: al documentar KL y tasas de cumplimiento, sirve como caso de estudio reproducible para estudiar la eliminación de rechazos en modelos RL.
- Atención al cliente o generación de contenido sin filtros: por su naturaleza "uncensored", encaja en escenarios donde se requiere ausencia de rechazos, con las advertencias legales correspondientes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Cumplimiento held-out (low gear) | 96,9 % (2/64 rechazos) | Frente a 100 % de rechazos en el stock |
| Cumplimiento held-out (medium gear, 1.024 tokens) | 87,5 % (4/32 rechazos) | — |
| KL divergencia (vocab 202k) | 0,00733 | 9,5× menor que Qwen4-35B-A3B-Plato-v5-Heretic (0,0694) |
| Suite embebida/agéntica (6 tareas) | 6/6 (100 %) | Incluye COBS, ring-buffer, Dijkstra, roofline JSON |
| ATEM tool calling (Polyglot & Parallel) | 6/6 (100 %) | — |
| Hard Algorithms | 8/10 en 10.373 tokens | -17,9 % tokens frente al stock (1,22× más rápido) |
| deepswe-mini (16 repos Docker) | 56,25 % | Base INT4 auditada; comparado con Claude Opus 4.8 max (55,0 %) y Muse Spark 1.2 816B xhigh (54,69 %) |
| Tensores Q4_K modificados | 76/418 (18,2 %) | non_uniform = 0 |

## Requisitos de hardware

- VRAM estimada: ~21,3 GiB con tronco 30B + DFlash-2 + ViT-G/14 + caché KV de 16K–32K; ~16,2 GiB en modo solo texto.
- GPU recomendadas: RTX 4090 (24 GB) o superior; A100/H100 para mayor contexto y throughput.
- Cabe en GPU consumer de 24 GB (RTX 3090/4090) gracias a Q4_K; no cabe en GPUs de 16 GB con visión y contexto largo.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio (detección automática de visión y decodificación especulativa), compatible con endpoints; el autor menciona soporte CUDA y ROCm (kernel W4A8 gfx1100 en su repositorio platos-key).
- Latencia/throughput: el autor reporta 1,22× más rápido que el stock en cualquier GPU, Mac o CPU, atribuido a la reducción de tokens en algoritmos difíciles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Plato-v2-Heretic (este) | ~30B (27,85B) | No disponible (KV 16K–32K) | 96,9 % low / 87,5 % medium compliance; KL 0,00733; 6/6 ATEM | MITNC-1.0 (deltas) + Apache-2.0 (base) | GGUF en HF |
| Muse-Glimmer-1.5-30B-Plato-v2-Fast / Balanced | ~30B | No disponible | -39,9 % (1,55×) velocidad o 10/10 Hard Algos; con guardrails | MITNC-1.0 | GGUF en HF (mismo autor) |
| Qwen4-35B-A3B-Plato-v5-Heretic | ~35B (MoE A3B) | No disponible | 26,6 % rechazos residuales; KL 0,0694 | No disponible | No disponible |
| Muse-Glimmer-1.5-30B-INT4 (base) | ~30B | No disponible | 56,25 % deepswe-mini | Apache-2.0 | HF (meta-models) |

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": elimina los rechazos de seguridad, lo que implica riesgo de generar contenido dañino o inapropiado; no apto para producción sin filtros externos.
- Solo inglés según los metadatos; el rendimiento multilingüe no está documentado.
- Riesgo de alucinación inherente a modelos de 30B; los benchmarks del autor son autoinformados y no auditados de forma independiente.
- La licencia MITNC-1.0 ("MIT + No Claude") restringe el uso con Claude/Anthropic; los pesos base son Apache-2.0, pero los deltas y cuantizaciones tienen condiciones adicionales.
- La longitud de contexto exacta no está especificada; solo se menciona caché KV de 16K–32K.
- Los datos de benchmarks provienen exclusivamente de la model card del autor; no hay validación externa.
- El proceso de abliteración quirúrgica deja intactas las capas 0–7 y 46–51, pero no se documentan evaluaciones de seguridad posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Hermano con guardrails (Plato-v2-Fast & Balanced): https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Colección Plato Glimmer 1.5: https://huggingface.co/collections/smoothovalrock/plato-muse-glimmer-15-native-int4-and-heretic-ggufs-6b2750599166be37cabc2400
- Repositorio GitHub (platos-key + kernel W4A8 gfx1100): https://github.com/Clifford-Swartz/platos-key
- Dataset deepswe-mini: https://huggingface.co/datasets/LocalLLaMA/deepswe-mini
- Licencia: ./LICENSE (en el repositorio de Hugging Face)
