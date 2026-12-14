# vasanth009/LFM2.5-8B-A1B-weight-surgery

## Resumen

LFM2.5-8B-A1B weight-surgery es un checkpoint derivado del modelo LiquidAI/LFM2.5-8B-A1B, publicado por el usuario independiente vasanth009. No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: es una edición quirúrgica del espacio de pesos (weight-space editing) realizada sin gradientes, sin RL y sin retropropagación. El autor localiza un circuito interno asociado a "sobrepensamiento" (overthinking) y hedging, y modifica únicamente 389.924 pesos en BF16 (el 0,004605% de los 8,47B totales) repartidos en tres matrices `ShortConv.out_proj` de las capas 20, 22 y 23.

El modelo base es un transformer híbrido con arquitectura MoE: 8,47B de parámetros totales, 1,5B activos, convoluciones ShortConv combinadas con atención GQA y 32 expertos por capa MoE. La edición deja intactos los 6 bloques de atención GQA, los 22 routers MoE, los 704 expertos, los embeddings y las normas. El objetivo declarado es reducir la verbosidad del razonamiento y mejorar la tasa de cierre de la etiqueta think sin degradar el resto de capacidades.

La relevancia de esta ficha es doble: por un lado, documenta una técnica emergente (weight-space programming) aplicada a un modelo MoE híbrido; por otro, sirve como caso de estudio de un artefacto de investigación con licencia restrictiva y validación limitada a un conjunto de test de 120 ejemplos, lo que exige cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (ShortConv + GQA + 32 expertos por capa MoE) |
| Parametros totales | 8,47B |
| Parametros activos | 1,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | safetensors (transformers); parches safetensors de 24 MB y 32 MB incluidos |
| Modelo base | LiquidAI/LFM2.5-8B-A1B |
| Tamano del repo | 0,1 GB |
| Pesos modificados | 389.924 BF16 (0,004605% del total) |
| Tensores editados | `layers.20/22/23.conv.out_proj.weight` (64 columnas de 2048 en cada uno) |

## Arquitectura y entrenamiento

El modelo base combina capas de convolución ShortConv (fase local) con atención GQA agrupada y capas MoE de 32 expertos, con 8,47B de parámetros totales y 1,5B activos por token. Esta edición no modifica esa arquitectura: los tres tensores intervenidos son matrices `out_proj` de convolución de 2048×2048 en las capas 20, 22 y 23. La fórmula aplicada es `W' = W - 4.0 * outer(u_clean[l], mask_top64 * (u_clean[l] @ W))`, donde `u_clean[l]` es una dirección residual de "overthinking vs cierre" ortogonalizada por QR contra tokens de sintaxis LaTeX (`\boxed`, `\`).

No hubo entrenamiento: cero pasos de gradiente, cero datos de entrenamiento adicionales y cero coste de cloud (todo el cómputo se realizó en un Apple M3 Ultra con 96 GB de memoria unificada). El autor documenta 14 rondas de ablación con más de 35 ediciones alternativas (escalado escalar de routers, ExPO, WiSE-FT, duplicación de bloques RYS, denoising espectral LASER con SVD), y concluye que la edición quirúrgica del 0,0046% supera a todas las técnicas globales probadas en su benchmark de desarrollo congelado (n=84). Los deltas relativos de Frobenius por tensor son 0,073, 0,046 y 0,109, con máximos absolutos de 0,23, 0,07 y 0,57 respectivamente.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking (etiquetas think) heredado del modelo base.
- Razonamiento matemático: resolución de problemas GSM8K y MATH-500 (46,67% en MATH-500 en el test held-out).
- Seguimiento de instrucciones verificable (IFEval: 70,00% en held-out).
- Tool calling / function calling en formato JSON multi-paso (60,00% en held-out).
- Reducción de verbosidad: 554,8 tokens medios frente a 595,7 del base, con tasa de cierre de etiqueta think del 82,50% (frente al 78,33% del base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles; el modelo base es text-only según los tags.

## Casos de uso

- Razonamiento matemático con presupuesto de tokens ajustado: el checkpoint reduce la longitud media de generación en unos 41 tokens respecto al base manteniendo GSM8K en 93,33%, lo que abarata el coste por consulta en pipelines de resolución de problemas.
- Agentes con tool calling en JSON: el 60% de éxito en tool-use multi-paso held-out permite integrarlo en orquestadores que encadenan llamadas a APIs, aunque conviene validar el formato en el dominio propio.
- Evaluación de técnicas de edición de pesos: sirve como referencia reproducible (parches de 24 MB y 32 MB con manifiestos SHA-256 y script `apply_hf_patch.py`) para investigadores que quieran replicar weight-space programming sobre MoE híbridos.
- Generación de respuestas con formato estricto: la tasa de cierre de etiqueta think del 82,5% y la mejora en IFEval (70%) lo hacen adecuado para tareas donde el output debe terminar limpiamente sin truncamientos.
- Investigación sobre "overthinking": permite comparar el comportamiento del base frente al editado en la misma máquina y con el mismo tokenizador para estudiar circuitos de hedging y verbosidad.
- Prototipado local en hardware Apple Silicon: al caber en 96 GB de memoria unificada en BF16 y existir parches ligeros, es viable experimentar en un M3 Ultra sin GPU dedicada.
- Destilación de razonamiento: las trazas más cortas y cerradas pueden usarse como datos de entrenamiento para modelos menores, aunque requiere filtrado de calidad.

## Benchmarks y rendimiento

Resultados held-out del autor (n=120: 30 GSM8K, 30 MATH-500, 30 IFEval, 30 tool-use JSON; greedy, max_new_tokens=1024):

| Modelo / edicion | Pesos modificados | GSM8K | MATH-500 | IFEval | Tool-Use | Overall | Cierre think | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LFM3-1.7B (think ON) | baseline | 26,67% | 6,67% | 13,33% | 0,00% | 11,67% | 19,17% | 968,4 |
| LFM3-1.7B (no-think) | baseline | 33,33% | 10,00% | 40,00% | 0,00% | 20,83% | 98,33% | 801,7 |
| LFM2.5-8B-A1B BASE | 0% | 86,67% | 46,67% | 56,67% | 56,67% | 61,67% | 78,33% | 595,7 |
| Control aleatorio (r6_ctrl) | 0,0092% | 90,00% | 50,00% | 46,67% | 56,67% | 60,83% | 78,33% | 616,9 |
| WiSE-FT 95/5 | 96,9% | 90,00% | 43,33% | 50,00% | 66,67% | 62,50% | 79,17% | 587,7 |
| r6b (parche IFEval) | 0,0085% | 90,00% | 46,67% | 76,67% | 46,67% | 65,00% | 97,50% | 444,0 |
| combo WiSE-FT + r6b | 96,9% | 90,00% | 50,00% | 76,67% | 53,33% | 67,50% | 85,00% | 524,7 |
| r2a_conv_clean (este) | 0,004605% | 93,33% | 46,67% | 70,00% | 60,00% | 67,50% | 82,50% | 554,8 |

El autor reporta +5,83 pp sobre el base en el overall held-out. No hay benchmarks independientes ni evaluación por terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: unos 17 GB para los 8,47B parámetros, más overhead de activaciones y KV cache (no cuantificado en la información disponible).
- Cabe en GPUs consumer de gama alta con 24 GB (RTX 3090/4090) en BF16; en cuantizaciones de 8 o 4 bits cabría en GPUs de 12-16 GB, aunque no se publican pesos GGUF oficiales.
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S; para prototipado, RTX 4090 o Apple M3 Ultra (96 GB unificados, entorno usado por el autor).
- Despliegue: transformers con `device_map="auto"` y `dtype="bfloat16"`; compatible con vLLM y TGI al ser un checkpoint estándar de transformers, aunque no se documenta soporte verificado.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens/s.
- Los parches ligeros (24 MB y 32 MB) permiten aplicar la edición sobre el base sin duplicar el checkpoint completo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Overall held-out | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| LFM2.5-8B-A1B weight-surgery (este) | 8,47B | 1,5B | no disponible | 67,50% | lfm1.0 | HF, 0 descargas |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,47B | 1,5B | no disponible | 61,67% | lfm1.0 | HF oficial |
| LiquidAI/LFM3-1.7B | 1,7B | 1,7B | no disponible | 11,67-20,83% | lfm1.0 | HF oficial |

La comparativa se limita a los modelos evaluados por el autor en el mismo benchmark; no hay datos de terceros ni comparación con otros MoE de tamaño similar (por ejemplo, Qwen o Mixtral) en la información proporcionada.

## Limitaciones y advertencias

- Validación muy limitada: el benchmark held-out tiene solo 120 ejemplos y fue diseñado por el propio autor; no hay evaluación independiente.
- El control aleatorio con magnitud de norma similar obtiene 60,83% frente al 61,67% del base, lo que sugiere que parte de la mejora podría estar dentro del ruido estadístico del conjunto (diferencias de 1-2 ejemplos).
- Licencia lfm1.0 (etiquetada como "other"): restricciones para uso comercial no detalladas en la información disponible; es imprescindible revisar el archivo LICENSE antes de cualquier despliegue productivo.
- Modelo de investigación con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de estabilidad a largo plazo.
- El proceso de edición es sensible a la dirección `u_clean` calculada por el autor; los resultados podrían no transferirse a otros checkpoints o dominios.
- Riesgo de alucinación y sesgos: no evaluado en la información proporcionada; se heredan los del modelo base.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equivalente al del base.
- Longitud de contexto no disponible; no se puede asumir la del modelo base sin verificarla en su model card.
- La model card incluye una imagen (`brain_surgery_hero.jpg`) y enlaces a un blog personal y a un repositorio de GitHub; la reproducibilidad depende de que esos recursos sigan disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/vasanth009/LFM2.5-8B-A1B-weight-surgery
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Write-up de investigación: https://vas.sh/research/weight-space-surgery
- Código y log de ablaciones: https://github.com/vasanthsreeram/weight-space-lfm
- Paper inspirador (Weight-Space Programming, MIT CSAIL): https://rikiyat.github.io/blog/weight-space-programming/
