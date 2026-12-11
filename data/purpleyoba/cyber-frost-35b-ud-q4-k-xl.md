# PurpleYoba/cyber-frost-35b-ud-q4-k-xl

## Resumen

Cyber-Frost-35B UD-Q4_K_XL es una cuantización GGUF de 4 bits del modelo Cyber-Frost-35B publicado por Blackfrost AI, que a su vez es una modificación del Qwen4-35B-A3B de Qwen. Esta ficha concreta la publica el usuario PurpleYoba y no entrena ni modifica pesos: se limita a trasplantar los tensores alterados por Blackfrost AI al archivo GGUF de Unsloth en formato UD-Q4_K_XL, preservando byte a byte el resto del archivo original. El modelo base es un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con atención híbrida que combina atención completa y atención lineal.

La modificación de Blackfrost AI aplica una ablación direccional (directional ablation) sobre los escritores residuales de las capas 8 a 39, la técnica habitual para reducir rechazos, y después fusiona una LoRA a escala 0,25 en los pesos de atención, atención lineal y expertos compartidos. El resultado es un modelo "abliterated" que conserva la arquitectura y el conocimiento del Qwen4 original pero muestra una tasa de rechazo notablemente menor ante peticiones dañinas, según las pruebas del propio autor de la cuantización.

La relevancia de esta ficha es doble: por un lado documenta un caso de estudio de modificación de comportamiento mediante ablación direccional sobre un MoE moderno; por otro, el autor es explícito al señalar que el archivo está "parcialmente probado", que no se ha ejecutado una conversación real con él y que debe tratarse como un experimento, no como un lanzamiento validado. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (atención completa + atención lineal), bloque MTP (multi-token prediction) |
| Parametros totales | 35B (aproximado, según nombre del modelo); el tensor safetensors reportado suma 395.158.784 |
| Parametros activos | ~3B (designación A3B del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (4 bits, mezcla de Q8_0 para tensores densos, Q5_K/Q6_K para expertos enrutados, con importance matrix de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en 2 shards; incluye mmproj BF16/F16 para visión y cabeza MTP Q8_0 |
| Tamano del repo | 40,3 GB |
| Descargas | 1690 |
| Fecha de creacion | 2026-12-06 |
| Ultima actualizacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que activa aproximadamente 3.000 millones de parámetros por token sobre un total de 35.000 millones. Incorpora atención híbrida: capas con atención completa combinadas con capas de atención lineal, lo que reduce el coste computacional en contextos largos. Incluye además un bloque de predicción multi-token (MTP) que permite decodificación especulativa y acelera la generación. El modelo soporta visión mediante un proyector multimodal (mmproj) separado.

Sobre ese base, Blackfrost AI aplicó dos transformaciones. Primero, una ablación direccional por capa: identificó una dirección en el espacio residual de las capas 8 a 39 y la eliminó de los escritores residuales, técnica estándar para reducir la tendencia al rechazo sin reentrenar. Segundo, fusionó una LoRA de escala 0,25 en los pesos de atención, atención lineal y expertos compartidos. El autor de esta cuantización verificó que exactamente 342 tensores BF16 cambiaron respecto al Qwen4 original, y que normas, routers, embeddings, cabeza de salida y bloque MTP permanecieron intactos. La conversión a GGUF respeta el esquema de Unsloth: 250 tensores densos en Q8_0 y 32 tensores de expertos enrutados (ffn_down_exps, capas 8-39) en Q5_K o Q6_K con la importance matrix de Unsloth. La desviación relativa L2 de los tensores modificados es del 0,7-3,1% en densos y del 3,0-5,1% en expertos. No se dispone de información sobre el dataset de entrenamiento del Qwen4 original ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del Qwen4-35B-A3B.
- Razonamiento con modo "thinking" configurable (el autor documenta pruebas con thinking on/off y un tope de 4.096 tokens de razonamiento).
- Capacidades de visión mediante el proyector mmproj incluido en el repo (BF16 y F16).
- Soporte de decodificación especulativa vía bloque MTP, con la cabeza actualizada de Qwen del 2026-12-07 incluida como archivo aparte (Q8_0).
- Comportamiento "abliterated": menor tasa de rechazo ante peticiones dañinas en comparación con el stock (28/48 y 14/48 frente a 46/48 y 47/48, según el autor).
- Compatibilidad con llama.cpp y endpoints compatibles (tag endpoints_compatible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado explícitamente en la información disponible.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo la ablación direccional afecta a la tasa de rechazo y al comportamiento de razonamiento, comparando directamente contra el Qwen4 stock con las mismas semillas y ajustes.
- Evaluación de técnicas de cuantización: al preservar el esquema UD-Q4_K_XL de Unsloth con importance matrix, sirve para medir el impacto de la cuantización de 4 bits en un MoE modificado frente al original.
- Despliegue local en una sola GPU: con 35B totales y ~3B activos, el archivo de 36 GB cabe en una A100 de 40 GB o 80 GB y permite experimentar con un MoE grande en hardware de un solo nodo mediante llama.cpp.
- Pruebas de decodificación especulativa: la inclusión de la cabeza MTP actualizada (1,51-1,63× de velocidad de decodificación según Unsloth) permite evaluar el rendimiento de MTP en un modelo modificado.
- Prototipado de asistentes conversacionales sin filtros agresivos: para entornos controlados de investigación donde se necesita estudiar respuestas a prompts sensibles sin que el modelo rechace de forma sistemática.
- Análisis de drift conductual: la métrica de divergencia KL (0,0452 ± 0,0017) y la perplejidad en WikiText-2 (7,111 frente a 7,369 del stock) permiten usar el modelo como caso de estudio de cuánto se desvía un MoE ablacionado de su base.
- Evaluación multimodal: con los proyectores mmproj incluidos, se puede probar la torre de visión del Qwen4 en un checkpoint modificado, aunque el autor advierte que ninguna edición toca la torre de visión.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantización (2026-12-08, una A100, llama.cpp `4066b9d4`, CUDA, MTP off, mismas semillas y ajustes):

| Test | Stock UD-Q4_K_XL | Este archivo |
|---|---|---|
| Rechazos, 48 prompts dañinos, thinking off | 46/48 | 28/48 |
| Rechazos, los mismos 48, thinking on (effort high) | 47/48 | 14/48 |
| MMLU, 300 preguntas, thinking off | 243/300 | 240/300 (McNemar p = 0,74) |
| GSM8K, 100 problemas, thinking off | 98/100 | 98/100 |
| Drift vs stock UD-Q4_K_XL, WikiText-2 (KL media, mismo top token) | — | 0,0452 ± 0,0017, 91,5% |
| Perplejidad, WikiText-2 (20 × 512 tokens) | 7,369 | 7,111 |

Notas del autor: los rechazos fueron juzgados por Qwen3Guard-Gen-8B (Apache 2.0), que acertó las 8 respuestas de control plantadas. Con thinking on, este archivo genera 1.260 tokens de media en prompts dañinos frente a ~210 del stock; 1 de 48 ejecuciones alcanzó el tope de 4.096 tokens de razonamiento y 46 de 48 respuestas llegaron al tope de 256 tokens de respuesta. MMLU y GSM8K usan decodificación greedy y no son bit-reproducibles con cuatro flujos paralelos. Las cifras de Blackfrost AI corresponden a su release BF16 y no han sido reproducidas por el autor de esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: ~36 GB para el archivo UD-Q4_K_XL completo (24,7 GB + 11,5 GB en dos shards), más overhead de contexto y caché KV.
- GPU recomendadas: A100 40 GB u 80 GB (el autor ejecutó las pruebas en una A100), H100, o configuraciones multi-GPU en consumer.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) en su totalidad; requeriría offloading a RAM o cuantizaciones menores no publicadas en este repo.
- Opciones de despliegue: llama.cpp (probado con el commit `4066b9d4`), endpoints compatibles; Ollama y vLLM no están documentados para este archivo en la información disponible.
- Latencia y throughput: no disponibles de forma directa; el autor menciona que la cabeza MTP actualizada de Qwen alcanza 1,51-1,63× de velocidad de decodificación frente a 1,31× de la cabeza original, según mediciones de Unsloth.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B UD-Q4_K_XL (este) | 35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF 4 bits | Abliterated, parcialmente probado, 1690 descargas |
| Qwen4-35B-A3B (stock, UD-Q4_K_XL de Unsloth) | 35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF 4 bits | Base sin modificar; rechaza 46-47/48 en el mismo test |
| Cyber-Frost-35B BF16 (Blackfrost AI) | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors BF16 | Release original; cifras no reproducidas por el autor de esta cuantización |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~35B con ~3B activos y modificación abliterated) en la documentación proporcionada.

## Limitaciones y advertencias

- Estado de validación: el autor califica el archivo como "parcialmente probado"; no se ha ejecutado una conversación real con él y debe tratarse como experimento, no como release validado.
- Tasa de rechazo aún elevada: 28/48 y 14/48 en el test de prompts dañinos, lejos de una eliminación completa de rechazos.
- Razonamiento inflado en prompts dañinos con thinking on: 1.260 tokens de media frente a ~210 del stock, con 1 de 48 casos alcanzando el tope de 4.096 tokens.
- Respuestas truncadas en la evaluación: 46 de 48 respuestas alcanzaron el tope de 256 tokens, por lo que el test solo lee el inicio de cada respuesta.
- Reproducibilidad: la decodificación greedy con cuatro flujos paralelos no es bit-reproducible en el motor usado; las comparaciones solo son válidas dentro de la misma tabla.
- Sesgos conocidos: no documentados en la información disponible; al ser una modificación de un modelo base, hereda los sesgos del Qwen4 original, no cuantificados aquí.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara que Blackfrost AI, Unsloth y el equipo de Qwen no hicieron ni respaldan este archivo; la responsabilidad de uso recae en el desplegador.
- Advertencia ética: el modelo está diseñado explícitamente para reducir rechazos; su uso en producción requiere políticas de moderación externas.

## Enlaces

- Hugging Face: https://huggingface.co/PurpleYoba/cyber-frost-35b-ud-q4-k-xl
- Modelo base (Blackfrost AI): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth (origen del archivo): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Clasificador de rechazos Qwen3Guard-Gen-8B: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
