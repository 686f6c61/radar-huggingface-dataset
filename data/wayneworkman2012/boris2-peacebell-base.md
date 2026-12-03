# wayneworkman2012/boris2-peacebell-base

## Resumen

boris2-peacebell-base es un modelo de lenguaje base de 153,13 M de parámetros entrenado desde cero por el desarrollador independiente wayneworkman2012. Se trata de un experimento de hibridación: toma la arquitectura y el proceso de entrenamiento de Peacebell (peacebell-v1-148M) y los aplica sobre la mezcla de datos y el tokenizador de Boris-2, el modelo de OpenCerebral. El objetivo declarado es observar cómo rinde esa arquitectura concreta con ese corpus y ese vocabulario.

El modelo es un transformer decoder-only de 11 capas, anchura 960, 15 cabezas de atención (head_dim 64) y embeddings atados, con RoPE de theta 1.000.000 y una longitud de contexto nativa de 32.768 tokens. El vocabulario es de 32.768 entradas mediante BPE a nivel de byte, heredado sin cambios de Boris-2. La diferencia de parámetros respecto a peacebell-v1-148M proviene únicamente del tamaño del vocabulario.

Es relevante como pieza de investigación reproducible en la categoría de modelos pequeños (sub-200M) entrenados desde cero con recetas abiertas, y porque publica resultados comparativos frente a Boris-2 en el mismo conjunto de benchmarks (HellaSwag, ARC, PIQA, ArithMark-3) y bajo la métrica Open SLM Index. No es un modelo instructivo: solo continúa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), pre-norm RMSNorm, ReZero, GELU MLP 4x, atención multi-cabeza completa, RoPE |
| Parametros totales | 153.130.582 (153,13 M; cabeza atada contada una vez) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (la model card solo menciona float32 y bfloat16; no publica pesos cuantizados) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; código de modelado en PyTorch plano (`configuration_gpt.py`, `modeling_gpt.py`) con `trust_remote_code` |
| Capas | 11 |
| Anchura | 960 |
| Cabezas | 15 (head_dim 64) |
| Vocabulario | 32.768 (BPE a nivel de byte, tokenizador de Boris-2) |
| Posiciones | RoPE, theta = 1.000.000 |
| Embeddings atados | Sí |
| Dropout | 0 |
| Token de fin de documento | `<|endoftext|>` (id 0); sin BOS ni plantilla de chat |

## Arquitectura y entrenamiento

La arquitectura es la de Peacebell, no la de Boris-2. Emplea bloques pre-norm con RMSNorm, puertas residuales ReZero (un escalar aprendido por subcapa), MLP GELU a 4x de anchura, atención multi-cabeza completa con RoPE (theta 1.000.000), proyecciones sin sesgo y embeddings de entrada y salida atados. El código incluido calcula la atención con PyTorch SDPA (sin flash-attn) y no implementa caché de clave/valor, por lo que la generación relee el texto en cada paso.

El entrenamiento sigue la receta de Boris-2 en cuanto a mezcla de datos: mismas fuentes públicas y mismas proporciones, organizadas como una secuencia de fases. Las fuentes declaradas incluyen karpathy/climbmix-400b-shuffle, nvidia/Nemotron-ClimbMix, HuggingFaceTB/finemath, openbmb/UltraData-Math, HuggingFaceTB/smollm-corpus, HuggingFaceTB/cosmopedia, mlfoundations/dclm-baseline-1.0, meta-math/MetaMathQA, MU-NLPC/Calc-ape210k, MU-NLPC/Calc-mawps, microsoft/orca-math-word-problems-200k y opencerebral/LibreMath-v1. El run principal abarca 200.000 M de tokens, seguido de dos etapas cortas finales de 40,0 M de tokens en total (30,0 M con sesgo hacia texto de tipo "how-to" y 10,0 M de problemas aritméticos de LibreMath), equivalentes a unas 56 pasos de optimizador con learning rate de 1e-5. No se menciona RLHF ni DPO: es un modelo base sin ajuste por preferencias ni instrucciones.

## Capacidades

- Continuación de texto en inglés: completa fragmentos coherentes con el estilo del corpus de entrenamiento.
- Razonamiento básico y conocimiento factual de nivel pequeño, medido en HellaSwag, ARC-Easy y ARC-Challenge.
- Aritmética elemental, evaluada con ArithMark-3 y reforzada en la etapa final con problemas de LibreMath.
- Comprensión de sentido común físico y cotidiano (PIQA).
- Manejo de contexto largo de hasta 32.768 tokens de forma nativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso guiado por instrucciones.
- No dispone de plantilla de chat ni de modo "thinking".
- Sin capacidades de visión ni audio.
- Multilingüismo limitado al inglés.

## Casos de uso

- Investigación sobre recetas de entrenamiento: permite aislar el efecto de la arquitectura de Peacebell frente a la de Boris-2 sobre el mismo corpus, sirviendo como punto de control reproducible en estudios de ablación.
- Generación de texto asistida en local: al caber en CPU y en GPUs de consumo, se puede usar para completar borradores, descripciones o documentación técnica en inglés sin dependencia de la nube.
- Prototipado de pipelines de NLP: útil como baseline ligero en tareas de continuación y perplejidad antes de escalar a modelos mayores.
- Docencia y divulgación: su código PyTorch plano y su tamaño (1,2 GB de repo) lo hacen adecuado para explicar el funcionamiento interno de un transformer decoder-only.
- Experimentos de cuantización y eficiencia: sirve como banco de pruebas para medir el impacto de cuantizaciones en un modelo de 153 M con contexto de 32 K.
- Generación de datos sintéticos de bajo coste: puede producir texto de dominio general en inglés para preentrenamiento o aumento de datasets, siempre con revisión posterior.
- Evaluación de infraestructura de inferencia: su falta de caché KV en el código publicado lo convierte en un caso de prueba para medir penalizaciones de latencia y optimizar implementaciones.

## Benchmarks y rendimiento

| Benchmark | Métrica | Boris-2 @200B | Boris-2 | boris2-peacebell-base @200B | boris2-peacebell-base |
|---|---|---:|---:|---:|---:|
| HellaSwag | acc_norm | 50,36 | 50,26 | 48,09 | 48,07 |
| ARC-Easy | acc_norm | 60,10 | 59,81 | 56,57 | 57,41 |
| ARC-Challenge | acc_norm | 32,25 | 32,00 | 31,23 | 32,17 |
| PIQA | acc_norm | 72,91 | 72,91 | 71,27 | 71,76 |
| ArithMark-3 | acc_norm | 42,00 | 45,10 | 39,60 | 42,70 |
| Open SLM Index | — | 33,59 | 34,19 | 30,46 | 31,78 |

Metodología declarada: HellaSwag, ARC y PIQA con lm-evaluation-harness 0,4,13, backend `hf` estándar, zero-shot, pesos en float32 y accuracy normalizada por longitud. ArithMark-3 con el script `bencharithmark-3.py` del leaderboard sin modificar, en bfloat16. El Open SLM Index usa la fórmula del Open SLM Leaderboard. Las columnas de Boris-2 son los números publicados en su model card. La variación entre ejecuciones individuales es de aproximadamente un punto.

## Requisitos de hardware

- VRAM estimada: unos 0,6 GB en float32 (153 M × 4 bytes) y unos 0,3 GB en bfloat16, más el overhead de activaciones y del contexto, que crece con la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100 y H100 son innecesarias pero funcionan. Una RTX 4090 o RTX 3060 es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo e incluso en iGPU con memoria compartida.
- CPU: funciona en float32 en CPU, según la model card.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía soportada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el código publicado no incluye caché KV, lo que limita el throughput en generación larga.
- Latencia y throughput: no disponibles. La ausencia de caché KV implica que la generación relee el contexto completo en cada token, con coste creciente respecto a la longitud de la secuencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Open SLM Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| boris2-peacebell-base | 153,13 M | 32.768 | 31,78 | Apache 2.0 | Hugging Face |
| Boris-2 (OpenCerebral) | No disponible en la información | No disponible en la información | 34,19 | No disponible en la información | Hugging Face |
| peacebell-v1-148M | ~148 M | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face |

Boris-2 obtiene mejores resultados en todos los benchmarks publicados salvo en ARC-Challenge, donde boris2-peacebell-base lo iguala (32,17 frente a 32,00), y en ArithMark-3, donde queda por debajo (42,70 frente a 45,10). La comparación con peacebell-v1-148M no puede completarse porque su model card no incluye resultados en estos benchmarks.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no mantiene conversaciones y no responde a preguntas directas; solo continúa texto.
- Riesgo alto de alucinación en hechos, cifras y referencias, propio de un modelo de 153 M sin ajuste.
- Sesgos heredados del corpus de preentrenamiento (ClimbMix, DCLM, cosmopedia, entre otros), no evaluados ni mitigados en la model card.
- Idiomas: solo inglés; no hay evidencia de competencia en castellano ni en otras lenguas.
- Contexto nativo de 32.768 tokens, pero sin caché KV en el código publicado, lo que penaliza la generación con contextos largos.
- Solapamiento conocido con benchmarks: 5.582 de los 60.000 problemas de LibreMath contienen los mismos números y respuesta que ítems de ArithMark-3 con otras palabras, por lo que la mejora de +3,10 en ArithMark-3 en la etapa final puede estar inflada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está pensado para producción sin ajuste previo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar `modeling_gpt.py` y `configuration_gpt.py` antes de desplegarlo.
- No se han publicado pesos cuantizados ni integraciones con runtimes de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wayneworkman2012/boris2-peacebell-base
- Peacebell v1 148M: https://huggingface.co/wayneworkman2012/peacebell-v1-148M
- Boris-2 (OpenCerebral): https://huggingface.co/opencerebral/Boris-2
- Dataset karpathy/climbmix-400b-shuffle: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset nvidia/Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset openbmb/UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset HuggingFaceTB/cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset mlfoundations/dclm-baseline-1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset meta-math/MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset MU-NLPC/Calc-ape210k: https://huggingface.co/datasets/MU-NLPC/Calc-ape210k
- Dataset MU-NLPC/Calc-mawps: https://huggingface.co/datasets/MU-NLPC/Calc-mawps
- Dataset microsoft/orca-math-word-problems-200k: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset opencerebral/LibreMath-v1: https://huggingface.co/datasets/opencerebral/LibreMath-v1
