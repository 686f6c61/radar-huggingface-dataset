# simonko912/smolqwen-alpha-20m

## Resumen

SmolQwen-20M (alpha) es un modelo de lenguaje conversacional de 20,48 millones de parámetros entrenado desde cero por el usuario simonko912. Se trata de la evolución directa de SmolQwen-8M: multiplica por 2,5 el número de parámetros y por 2,3 los tokens únicos del corpus, y reconstruye la mezcla de datos de chat, razonamiento y llamadas a herramientas para corregir los fallos detectados en la versión de 8M. El objetivo declarado es ofrecer un chatbot general con soporte de tool calling y trazas de razonamiento ejecutable en CPU y dispositivos de muy bajos recursos.

La arquitectura es un híbrido de bloques lineales con compuerta (GDN-lite) y bloques softmax con GQA, con enmascarado causal consciente de documento, RoPE parcial, RMSNorm, SwiGLU y embeddings atados con sesgo de logits aprendido. El entrenamiento se realizó sobre un corpus de aproximadamente 4,33 mil millones de tokens únicos durante 2 épocas (8,67 mil millones de tokens vistos, equivalente a 21,16x el óptimo de Chinchilla sobre los parámetros no-embedding), todo ello en una única RTX 4090 compartida en unas 20 horas y 46 minutos, según la model card.

Su relevancia radica en que demuestra que un modelo de menos de 25M de parámetros puede adquirir capacidades de formato ChatML, trazas de razonamiento y llamadas a funciones con un presupuesto de entrenamiento muy reducido, lo que lo convierte en una referencia útil para investigación en modelos pequeños y despliegue en el borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 6 bloques lineales con compuerta (GDN-lite) + 2 bloques softmax con GQA; RMSNorm, SwiGLU, RoPE parcial, embeddings atados con sesgo de logits, cabeza MTP de unembedding compartida |
| Parámetros totales | 20,48M núcleo (24,15M incluyendo tabla de embeddings atada y tablas RoPE; 24.410.480 según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (seq_len de entrenamiento) |
| Tipos de cuantización | No disponible (pesos en safetensors; el autor no documenta cuantizaciones GGUF publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch safetensors (librería: pytorch) |

## Arquitectura y entrenamiento

El modelo usa una pila de 8 bloques con patrón `("lin","lin","lin","sm") x 2`, es decir, seis bloques lineales con compuerta al estilo Gated DeltaNet simplificado y dos bloques de atención softmax con GQA. La configuración interna es `d=448, nh=7, hd=64, kv=7, rot=16, mlp=1280`, con tokenizador SentencePiece BPE de vocabulario 8.192. El optimizador combina Muon (Newton-Schulz Polar-Express con weight decay cauteloso) y AdamW (betas 0.9/0.98), con EMA, autocast en bf16 y checkpointing de activaciones; el pico de memoria reportado es de 1,0 GiB durante el preentrenamiento.

El entrenamiento consta de tres fases. Primero, preentrenamiento (`mid20`) sobre `corpus_v5` con 4,33B de tokens únicos en 2 épocas, con carriles dedicados de chat, tool-call, razonamiento, QA, matemáticas, educación, código y referencia en ChatML canónico. Después, un annealing factual (`mid20fact`) sobre `anneal_v5` (1,16B de tokens, 1 época, LR bajo), que alcanza una pérdida de validación de 1,552 (perplejidad 4,72). Finalmente, SFT en ChatML con un pool de 160.325 bloques (chat 30.415, tool 63.727, reasoning 31.936, QA 48.004, math 32.004, sci 8.000, write 1.800), pérdida solo en el lado de la respuesta, vistas de razonamiento con etiquetas think y formato canónico de tool-call, durante 6 épocas con mejor sft-val de 1,297.

Entre las fuentes de datos destacan `zhangdw/to-tool-call-datasets`, `Nanbeige/ToolMind`, `agentforge`, `open-thoughts/OpenThoughts3-1.2M`, `bespokelabs/Bespoke-Stratos`, `HuggingFaceTB/smoltalk2`, `NousResearch/Hermes-3`, `hui-numba/Magpie-Qwen2.5-Pro-250k`, `ultrachat_200k`, `OpenHermes-2.5`, `squad_v2`, `coqa`, `drop`, `sciq`, `orca-math`, `OpenMathInstruct-2`, `finemath-4+`, `FineWeb-Edu`, `Cosmopedia-v2`, `Magicoder`, `CodeFeedback` y `LibreTexts`, además de datos sintéticos de corrección de fallos (fidelidad de argumentos, grounding de resultados de herramienta, guardas anti-sobrellamada, trazas think+tool, hedging de incertidumbre). Se aplicó purga de stems de benchmark y deduplicación cercana global en la construcción del corpus.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML.
- Razonamiento con trazas explícitas mediante etiquetas think (modo thinking).
- Llamadas a herramientas y funciones (tool calling / function calling) en formato canónico.
- Razonamiento multi-paso y encadenamiento de llamadas a herramientas con grounding de resultados.
- Respuestas a preguntas de conocimiento general, ciencias y matemáticas básicas.
- Generación de código y respuesta sobre código en nivel principiante.
- Control de incertidumbre y hedging en respuestas ambiguas.
- Seguimiento de instrucciones breves y conversaciones multi-turno.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente conversacional en el borde: el modelo cabe en CPU y en dispositivos con menos de 100 MB de pesos en fp32, lo que permite integrarlo en aplicaciones de escritorio o móviles para chat offline sin conexión.
- Enrutador de llamadas a herramientas en agentes pequeños: su soporte nativo de tool calling y su formato ChatML canónico permiten usarlo como planificador ligero que decide qué función invocar antes de delegar en un modelo mayor.
- Clasificación y extracción de información estructurada: con prompts ChatML y salida en JSON mediante tool calling, puede extraer campos de texto en pipelines de bajo coste.
- Filtrado previo en sistemas RAG: al tener 8.192 tokens de contexto, puede resumir o puntuar fragmentos recuperados antes de pasarlos a un modelo grande, reduciendo el coste total.
- Educación y tutores locales: sus trazas de razonamiento con etiquetas think permiten mostrar el paso a paso en ejercicios de matemáticas y ciencias básicas, aunque con precisión limitada por el tamaño.
- Prototipado de investigación en modelos pequeños: sirve como línea base reproducible para estudiar escalado, mezclas de datos y técnicas de SFT en presupuestos de una sola GPU consumer.
- Generación de código asistida en entornos sin GPU: para autocompletado o explicación de fragmentos sencillos en editores ligeros.
- Evaluación de técnicas de cuantización y despliegue: al ser un modelo de 20M, permite experimentar con llama.cpp, Ollama o motores propios en hardware muy restringido.

## Benchmarks y rendimiento

Resultados propios del autor en su banco offline de 291 ítems (`bench.py`, decodificación greedy y puntuación por reglas):

| Fase | Prompts sin formato | Prompts ChatML |
|---|---|---|
| Preentrenamiento (`mid20`) | 40,9% | - |
| + annealing factual (`mid20fact`) | 60,1% | - |
| + SFT ChatML (`ckpt_mid20fact_sft.pt`) | 37,1% | 48,5% |

Resultados con `lm-evaluation-harness` (configuraciones oficiales, splits completos, `ckpt_mid20fact_sft.pt`, batch_size 4), comparados con SmolQwen-8M:

| Tarea | n | 8M acc / acc_norm | 20M acc / acc_norm | Notas |
|---|---|---|---|---|
| sciq | 1000 | 73,9 ±1,4 / 70,8 ±1,4 | 79,0 ±1,3 / 76,4 ±1,3 | +5,1 acc |
| piqa | 1838 | 56,0 ±1,2 / 57,2 ±1,2 | 58,8 ±1,1 / 58,5 ±1,1 | +2,8 acc |
| boolq | 3270 | 48,4 ±0,9 / - | 55,8 ±0,9 / - | +7,4 acc |
| winogrande | 1267 | 49,8 ±1,4 / - | 51,0 ±1,4 / - | +1,2 |
| hellaswag | 10042 | 27,2 ±0,4 / 27,8 ±0,5 | 27,3 ±0,4 / 28,4 ±0,4 | - |
| arc_easy | 2376 | 34,6 ±1,0 / 35,6 ±1,0 | 38,6 ±1,0 / 38,5 ±1,0 | +4,0 acc |
| arc_challenge | 1172 | 17,8 ±1,1 / 22,0 ±1,2 | 17,6 ±1,1 / 22,6 ±1,2 | -0,2 acc |
| openbookqa | 500 | 13,8 ±1,5 / 25,8 ±2,0 | 14,8 ±1,6 / 24,4 ±1,9 | +1,0 acc |
| mmlu | 14042 | 24,3 ±0,4 / - | 23,0 ±0,4 / - | -1,3 acc |
| lambada_openai | 5153 | acc 19,9 ±0,6, ppl 611,3 | acc 20,6 ±0,6, ppl 381,0 | ppl -38% |
| wikitext | 62 | word-PPL 14,47, byte-PPL 1,65, bits/byte 0,72 | word-PPL 12,65, byte-PPL 1,61, bits/byte 0,68 | - |

El autor indica que la mayoría de tareas mejoran respecto a 8M (boolq +7,4, sciq +5,1, arc_easy +4,0, lambada ppl -38%), siendo mmlu la única regresión. También menciona una sonda de tool-call, parada limpia y razonamiento (`probe_tools.py`, greedy, 7 ítems fijos), pero el texto disponible se corta antes de mostrar los resultados. No se han publicado resultados de benchmarks estándar frente a modelos externos de tamaño similar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 100 MB para los pesos núcleo (24,15M parámetros totales según metadatos equivalen a unos 96 MB en fp32).
- VRAM estimada en bf16/fp16: unos 50 MB de pesos, más overhead de activaciones y caché KV para 8.192 tokens.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM; el autor entrenó el modelo en una RTX 4090 con pico de 1,0 GiB, por lo que una RTX 3060, RTX 4060 o incluso una GTX 1650 son suficientes para inferencia.
- Cabe en CPU: sí, con margen amplio; el etiquetado `cpu-friendly` y el tamaño de 0,4 GB del repositorio lo confirman.
- Opciones de despliegue: PyTorch nativo (librería declarada), y en principio cualquier motor que cargue safetensors; no se documentan recetas publicadas para vLLM, llama.cpp, Ollama o TGI, ni conversiones GGUF.
- Latencia y throughput: no disponibles para inferencia; el autor reporta aproximadamente 115.000 tokens/s durante el entrenamiento en una RTX 4090, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SmolQwen-20M (este) | 20,48M núcleo / 24,15M total | 8.192 | Apache 2.0 | Hugging Face | Tool calling, trazas think, SFT ChatML |
| SmolQwen-8M | 8M núcleo | 8.192 (según card del 8M) | Apache 2.0 | Hugging Face | Versión anterior; 20M mejora en boolq, sciq, arc_easy y lambada |
| Modelos similares de <50M | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de comparación externa en la información proporcionada |

No se han identificado en la información disponible otros modelos de menos de 50M con soporte documentado de tool calling y trazas de razonamiento para comparar de forma rigurosa.

## Limitaciones y advertencias

- Tamaño muy reducido: con 20,48M de parámetros, la precisión en conocimiento factual y razonamiento complejo es baja (mmlu 23,0%, arc_challenge 17,6%, hellaswag 27,3%).
- Riesgo alto de alucinación: el autor documenta explícitamente datos sintéticos para corregir la alucinación de resultados de herramientas, lo que indica que el fallo existe y no está eliminado.
- Solo inglés: no hay soporte multilingüe documentado; el uso en castellano no está garantizado.
- Contexto de 8.192 tokens, pero la calidad de recuperación en ventanas largas no está evaluada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es una versión alpha y no se ofrecen garantías de robustez en producción.
- El modelo es una versión alpha con 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay comunidad ni soporte documentado.
- La sonda de tool-call y razonamiento (`probe_tools.py`) aparece mencionada pero sus resultados no están completos en la información disponible, por lo que la fiabilidad real del tool calling no está cuantificada.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, etc.) ni recetas de despliegue en motores de inferencia estándar.
- El repositorio ocupa 0,4 GB frente a los ~100 MB esperables de los pesos, probablemente por checkpoints o artefactos adicionales; conviene revisar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/simonko912/smolqwen-alpha-20m
- Modelo anterior (SmolQwen-8M): https://huggingface.co/simonko912/smolqwen-alpha-8m
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.
