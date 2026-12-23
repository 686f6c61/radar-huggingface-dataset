# spacetime9/QUARTZ-2B

## Resumen

QUARTZ-2B es un modelo de lenguaje multimodal (image-text-to-text) de aproximadamente 2.000 millones de parámetros desarrollado por Shubham Barmase (usuario de Hugging Face `spacetime9`). Su particularidad es que elimina por completo la atención cuadrática: 0 de sus 24 capas usan self-attention cuadrática, sustituyéndola por una arquitectura post-transformer denominada QUARTZ que combina capas DeltaNet lineales y capas con un mezclador de memoria global, con estado recurrente de tamaño constante (`O(1)`) independiente de la longitud de contexto.

El modelo parte del backbone Qwen3.5-2B y conserva sus capacidades nativas de visión-lenguaje y su plantilla conversacional. En una evaluación zero-shot de 7 benchmarks (ARC-Easy, ARC-Challenge, WinoGrande-XL, HellaSwag, TruthfulQA-MC1, GSM8K y MMLU-Pro), QUARTZ-2B obtiene una media del 43,3 %, frente al 42,3 % del Qwen3.5-2B completo con atención cuadrática, es decir, +1,0 puntos porcentuales mientras elimina el 100 % de las capas cuadráticas.

Es relevante ahora porque demuestra, a escala de 2B, que es posible procesar secuencias en tiempo lineal `O(T)` con memoria fija (`O(1)`) sin una caída significativa en la media de benchmarks, lo que abre la puerta a despliegues con contextos muy largos (`64K`, `1M+` tokens) en hardware con memoria limitada. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | QUARTZ post-transformer sobre backbone Qwen3.5-2B: 24 capas totales, 0 capas de atención cuadrática, 18 capas `Qwen3_5GatedDeltaNet` lineales y 6 capas QUARTZ (L3, L7, L11, L15, L19, L23) con `ChunkParallelPaletteV3` |
| Parámetros totales | 2.721.840.004 (~2,7B según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | El autor declara "infinite-context" con estado recurrente `O(1)`; la ventana local de precisión es `W_LOC = 128` más un token sink inicial |
| Tipos de cuantización | No disponible en la información proporcionada (los pesos se publican en `float16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`, ~4,0 GB); tamaño del repo 5,5 GB |

## Arquitectura y entrenamiento

QUARTZ-2B elimina las capas de self-attention cuadrática del Qwen3.5-2B y las sustituye por un diseño de estado recurrente constante. De las 24 capas, 18 son capas `Qwen3_5GatedDeltaNet` (procesamiento lineal `O(T)` en tiempo y `O(1)` en estado) y 6 son capas QUARTZ (`L3, L7, L11, L15, L19, L23`) con un mezclador de memoria global denominado `ChunkParallelPaletteV3`, que emplea `K = 8` "memory jars" con signo, normalización de masa de escritura, decaimiento por contenido y lectura con `tanh` con signo, a coste `O(T·K)`. La precisión local se mantiene mediante una ventana causal deslizante fija (`W_LOC = 128`) con un attention sink en el token 0.

Dos innovaciones adicionales destacadas por el autor: el "Hamilton Quaternion Pixel Pooling", que agrupa `g = 4` tokens en un cuaternión `(r, i, j, k)` mediante rotores unitarios que preservan la norma (`||q_m|| = 1`), reduciendo el escaneo global a la cuarta parte, y los "Folded ZigZag Braids", que enrutan información entre capas no adyacentes (`L3→L11`, `L7→L15`, `L11→L19`, `L15→L23`) mediante carreteras residuales con puerta ReZero a coste `O(1)`.

No se proporcionan en la información disponible datos sobre la composición del dataset de entrenamiento, el número de tokens, ni si se empleó RLHF o DPO. El modelo deriva de un backbone existente (Qwen3.5-2B) y el autor no detalla el procedimiento de adaptación, solo los resultados de evaluación comparativa frente al backbone completo.

## Capacidades

- Generación de texto en inglés y diálogo conversacional con plantilla de chat.
- Modelado de lenguaje con perplejidad medida (4,91 en prosa retenida; 21,42 en WikiText-2 a 4.096 tokens).
- Razonamiento zero-shot en tareas de conocimiento y sentido común (ARC-Easy 72 %, ARC-Challenge 45 %, WinoGrande-XL 61 %, HellaSwag 54 %).
- Veracidad evaluada con TruthfulQA-MC1 (22 %).
- Aritmética generativa con GSM8K (36 % exact match).
- Capacidad multimodal image-text-to-text heredada del backbone Qwen3.5-2B (el pipeline declarado es `image-text-to-text`).
- Procesamiento de secuencias en tiempo lineal con memoria constante `O(1)`, sin KV-cache creciente.
- No se menciona soporte de tool calling ni de function calling en la información proporcionada.
- No se menciona modo de razonamiento ("thinking") ni capacidades de audio.

## Casos de uso

- Análisis de documentos y transcripciones muy largas: el estado recurrente `O(1)` permite procesar secuencias de `64K` o `1M+` tokens sin que la memoria crezca con la longitud, algo inviable en un transformer denso con KV-cache lineal.
- Asistentes conversacionales multi-turno en inglés: conserva la plantilla de chat del backbone Qwen3.5-2B y la ventana local de 128 tokens con attention sink mantiene coherencia inmediata en el diálogo.
- Descripción y razonamiento sobre imágenes (VQA, captioning, extracción de información de capturas): el pipeline declarado es `image-text-to-text` con capacidades de visión heredadas del backbone.
- Despliegue en entornos con memoria limitada: ~4 GB en `float16`, lo que permite inferencia en GPU de consumo o incluso CPU con cuantización adicional.
- Investigación en arquitecturas alternativas a la atención cuadrática: punto de referencia reproducible para comparar DeltaNet, mezcladores de memoria global y esquemas de compresión de tokens.
- Streaming de contexto largo con latencia de decodificación constante: la latencia de atención en decodificación es `O(1)` frente a `O(T)` del transformer denso, adecuada para contextos que crecen indefinidamente.
- Evaluación de ablaciones de ventana local: el autor demuestra que subir `W_LOC` de 32 a 128 recupera la precisión de GSM8K del baseline (de 8 % a 36 %), lo que lo hace útil como banco de pruebas para estudiar el compromiso entre ventana local y memoria global.

## Benchmarks y rendimiento

Evaluación zero-shot head-to-head frente al Qwen3.5-2B completo, con scoring de log-verosimilitud normalizado por bytes en opción múltiple y generación greedy con extracción exacta del número final en GSM8K:

| Benchmark | Split / Métrica | Qwen3.5-2B (cuadrático) | QUARTZ-2B (0/24 cuadrático) | Delta |
|---|---|---|---|---|
| ARC-Easy | `test[:200]`, byte-norm | 69,0 % (138/200) | 72,0 % (144/200) | +3,0 % |
| ARC-Challenge | `test[:200]`, byte-norm | 40,0 % (80/200) | 45,0 % (90/200) | +5,0 % |
| WinoGrande-XL | `val[:100]`, byte-norm | 60,0 % (60/100) | 61,0 % (61/100) | +1,0 % |
| HellaSwag | `val[:200]`, byte-norm | 54,0 % (108/200) | 54,0 % (108/200) | 0,0 % |
| TruthfulQA-MC1 | `val[:100]`, byte-norm | 22,0 % (22/100) | 22,0 % (22/100) | 0,0 % |
| GSM8K (generativo) | `test[:25]`, exact match | 36,0 % (9/25) | 36,0 % (9/25) | 0,0 % |
| MMLU-Pro (10 opciones) | `test[:100]`, byte-norm | 15,0 % (15/100) | 13,0 % (13/100) | -2,0 % |
| Media macro 7 benchmarks | — | 42,3 % | 43,3 % | +1,0 % |

Perplejidad de modelado de lenguaje:

| Métrica | Qwen3.5-2B | QUARTZ-2B | Delta |
|---|---|---|---|
| Perplejidad en prosa retenida | 4,71 | 4,91 | +0,20 |
| WikiText-2 test PPL (4.096 tokens) | 19,43 | 21,42 | +1,99 |

Ablación de ventana local en GSM8K (`n = 25`):

| Configuración | Complejidad de atención | Precisión GSM8K |
|---|---|---|
| QUARTZ-2B con `W_LOC = 32` | `O(T)`, 0/24 cuadráticas | 8,0 % (2/25) |
| QUARTZ-2B con `W_LOC = 128` | `O(T)`, 0/24 cuadráticas | 36,0 % (9/25) |
| Qwen3.5-2B completo (baseline) | `O(T²)` en 6 capas | 36,0 % (9/25) |

Nota: los splits de evaluación son pequeños (100 a 200 ejemplos por benchmark, 25 en GSM8K generativo), por lo que las diferencias de ±1 a ±5 puntos tienen intervalos de confianza amplios y no permiten conclusiones firmes de superioridad.

## Requisitos de hardware

- VRAM estimada en inferencia: ~4,0 GB con pesos en `float16` (tamaño declarado de `model.safetensors`), más overhead de activaciones. El estado recurrente es `O(1)`, por lo que no crece con la longitud de contexto, al contrario que en un transformer con KV-cache `O(T)`.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; modelos como RTX 3090, RTX 4090, A10, L4 (24 GB), A100 (40/80 GB) y H100 son sobradamente suficientes para texto y visión.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (RTX 3060 Ti/3070/4060 Ti, RTX 4090) con pesos `float16`. Con cuantización adicional (no publicada por el autor, pero factible con herramientas estándar) podría reducirse a ~2-3 GB.
- Opciones de despliegue: la model card no indica frameworks compatibles. Al ser una arquitectura personalizada sobre Qwen3.5-2B, el despliegue estándar con vLLM, TGI o llama.cpp requiere kernel de atención custom; el formato `safetensors` y la plantilla `qwen3_5` apuntan a inferencia mediante la librería `transformers` con código remoto. Ollama/llama.cpp requerirían conversión a GGUF y soporte explícito de las capas QUARTZ.
- Latencia y throughput: no disponibles como cifras publicadas. La model card afirma latencia de atención `O(1)` constante en decodificación frente a `O(T)` del transformer denso, con procesamiento lineal `O(T)` del prefijo, pero sin mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QUARTZ-2B | ~2,7B (2.721.840.004) | Estado `O(1)`, ventana local 128, "infinite-context" | Media 43,3 % en 7 benchmarks; GSM8K 36 % | Apache 2.0 | Hugging Face `spacetime9/QUARTZ-2B` |
| Qwen3.5-2B (baseline) | ~2B (backbone) | No detallado en la información | Media 42,3 % en los mismos 7 benchmarks | No detallado en la información | Backbone de origen del modelo |
| Transformers densos de 2-3B | ~2-3B | Típicamente 4K-32K con KV-cache `O(T)` | No disponible para comparación directa | Variables | Amplia disponibilidad |

La comparativa con modelos de terceros de la misma categoría (transformers lineales, SSM híbridos o MoE pequeños) no está disponible en la información proporcionada; la única referencia directa documentada es el Qwen3.5-2B completo, con las cifras de la tabla de benchmarks anterior.

## Limitaciones y advertencias

- **Idioma**: solo inglés (`en`). Sin soporte multilingüe declarado.
- **Sesgos**: no hay información sobre sesgos del modelo en la model card; al derivar de un backbone existente, hereda sus sesgos sin evidencia de mitigación.
- **Alucinación**: TruthfulQA-MC1 en el 22 % y MMLU-Pro en el 13 % indican un rendimiento bajo en veracidad y conocimiento, con riesgo alto de respuestas plausibles pero incorrectas.
- **Evaluación con muestras muy pequeñas**: los splits usados son de 100, 200 y 25 ejemplos. Los deltas de +1 a +5 puntos no tienen significancia estadística robusta.
- **Perplejidad peor que el baseline**: WikiText-2 empeora 1,99 puntos (de 19,43 a 21,42) y la prosa retenida 0,20, lo que sugiere una fidelidad de modelado inferior pese a la media de benchmarks ligeramente superior.
- **Dependencia crítica de la ventana local**: con `W_LOC = 32` la precisión en GSM8K cae de 36 % a 8 %, es decir, 28 puntos porcentuales, por lo que el rendimiento real puede degradarse si se reduce la ventana o si la tarea exige precisión local fina.
- **Soporte de ecosistema limitado**: la arquitectura QUARTZ no es estándar; no hay confirmación de kernels optimizados para vLLM, TGI o llama.cpp, lo que puede impedir despliegues de producción con throughput alto.
- **Metadatos del repositorio**: 0 descargas y 0 "likes" en el momento de la consulta, creado y actualizado el mismo día (23 de diciembre de 2026), sin historial de validación independiente.
- **Licencia**: Apache 2.0 permite uso comercial y modificación, siempre que se cumplan las condiciones de atribución y aviso de la licencia.
- **Ausencia de datos de entrenamiento**: no se especifican tokens, datasets, ni métodos de alineación (RLHF/DPO), lo que dificulta evaluar cumplimiento normativo y trazabilidad de datos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/spacetime9/QUARTZ-2B
- Perfil del autor en Hugging Face: https://huggingface.co/spacetime9
- ORCID del autor: https://orcid.org/0009-0006-3806-0932
- GitHub del autor: https://github.com/shu195
- Cuenta de X del autor: https://x.com/ShubhamBarmase2
- Referencia BibTeX de citación (barmase2026quartz2b) incluida en la model card.
