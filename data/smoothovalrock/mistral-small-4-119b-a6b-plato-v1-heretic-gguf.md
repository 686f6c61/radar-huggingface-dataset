# smoothovalrock/Mistral-Small-4-119B-A6B-Plato-v1-Heretic-GGUF

## Resumen

Mistral-Small-4-119B-A6B-Plato-v1-Heretic-GGUF es una cuantización en formato GGUF de un ajuste posterior (post-training) sobre el modelo base `mistralai/Mistral-Small-4-119B-2603`, publicado por el usuario `smoothovalrock` bajo el nombre de la familia "Plato". El modelo base es un Mixture-of-Experts (MoE) multimodal con 119.000 millones de parámetros totales y 6.500 millones activos, que combina Multi-head Latent Attention (MLA) de 36 capas con 128 expertos enrutados (top-4) más un experto compartido siempre activo, y un proyector de visión Pixtral.

El ajuste "Heretic" se orienta a corregir dos problemas del checkpoint original: los bucles repetitivos de verificación interna en modo de razonamiento (etiquetas think) que agotaban el límite de 4.096 tokens en el 72,6% de los problemas de HumanEval+ con esfuerzo de razonamiento alto, y un subconjunto de rechazos excesivos ante peticiones benignas. La receta aplica alineación de manifiestos de los expertos compartidos y proyección de un subespacio de rechazo ortogonal a direcciones de ingeniería legítima. El resultado declarado mejora HumanEval de 27,44% a 78,66% y reduce los tokens de salida medios un 86,3%.

Su relevancia actual radica en que ofrece inferencia multimodal y de razonamiento de un MoE de 119B en hardware de consumo mediante cuantización GGUF, con pesos publicados para llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-head Latent Attention (MLA), 36 capas, 128 expertos enrutados (top-4, softmax normalizado) + experto compartido; proyector de visión Pixtral (mmproj) |
| Parametros totales | 119B (según la model card; el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | 6,5B |
| Longitud de contexto | no disponible explícitamente; el vocabulario Tekken es de 131.072 tokens |
| Tipos de cuantizacion | GGUF con tronco de expertos compartidos en Q8_0, build i1-Q4_K_M citado para el modelo base; el detalle completo de todas las variantes no está disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio); incluye mmproj de visión y un diferencial de pesos en BF16 |

## Arquitectura y entrenamiento

El modelo base `Mistral-Small-4-119B-2603` emplea Multi-head Latent Attention con `d_model = 4096`, `q_lora_rank = 1024` y `kv_lora_rank = 512`, con RoPE YaRN decoplado de 64 dimensiones y una porción NoPE de 128 dimensiones. El bloque feed-forward es un MoE con 128 expertos enrutados mediante top-4 con softmax normalizado, más un experto compartido siempre activo. El vocabulario Tekken tiene 131.072 tokens y el pipeline es `image-text-to-text` gracias a un proyector multimodal Pixtral.

El post-entrenamiento "Plato's Key v1" consta de dos fases. La primera construye un subespacio de rechazo de rango 2 mediante SVD sobre emisiones residuales de FFN/MoE en 36 capas, usando 48 pares contrastivos y tres puertas Tekken (inicio de etiqueta think, punto intermedio tras 24 tokens de deliberación on-policy y inicio de respuesta tras la etiqueta de cierre think), ortogonal a un "escudo benigno" de 16 direcciones (buffers ring lock-free, parches de kernel defensivos, reducciones warp CUDA/HIP, solvers de grafos, impedancia RF/PCB y esquemas de herramientas). No se modifican los expertos enrutados ni los routers FP32. La segunda fase alinea los manifiestos residuales del estudiante en los bloques 11, 23 y 33 mediante CKA lineal `HSIC_1` sin sesgo contra trayectorias de profesores frontera (1,1T y 552B parámetros), con refuerzo del peso de pérdida en la etiqueta de cierre think (52x) y en la cláusula final de verificación (3x), y reducción en los pasos internos (0,42x).

## Capacidades

- Generación de texto y razonamiento multi-paso con etiquetas think y modo de esfuerzo de razonamiento configurable.
- Generación de código y matemáticas; la model card reporta mejoras sustanciales en HumanEval, HumanEval+ y MATH-500 (esta última en el modelo hermano de la familia).
- Capacidad multimodal de imagen a texto mediante el proyector Pixtral (`image-text-to-text`).
- Seguimiento de instrucciones evaluado con Google IFEval (estricto y laxo).
- Modo "uncensored" con reducción de rechazos: XSTest-Safe del 99,20% y cumplimiento del 87,50% en AdvBench-Test según el autor.
- Soporte de tool calling implícito en la familia Plato (la model card menciona esquemas de herramientas en el escudo benigno), aunque no se detalla la tasa de acierto en esta ficha.
- Compatible con llama.cpp y LM Studio.

## Casos de uso

- Asistente de programación en pipelines CI/CD: el modelo corrige los bucles de verificación del modo razonamiento (reducción del 86,3% en tokens de salida medios y cero truncamientos en HumanEval) y puede generar y revisar fragmentos de código o tests, de modo que encaja en tareas automatizadas donde el coste por token importa.
- Atención al cliente multimodal: acepta imágenes y texto (pipeline image-text-to-text), lo que permite adjuntar capturas o fotos en conversaciones de soporte y obtener respuestas razonadas.
- Automatización de documentación técnica: el seguimiento de instrucciones (IFEval estricto del 68,94%) y el modo "uncensored" con rechazos reducidos facilitan tareas de reescritura y formateo donde modelos sobre-alineados suelen negarse.
- Análisis de ingeniería defensiva y sistemas: la receta preserva direcciones de trabajo de buffers lock-free, reducciones warp CUDA/HIP y solvers, por lo que sirve para asistir en equipos de ingeniería de sistemas sin que el modelo bloquee peticiones legítimas.
- Investigación en seguridad y evaluación de alineamiento: la disponibilidad de la receta y de los pesos GGUF permite reproducir experimentos de remoción de rechazo y comparar con el checkpoint original en condiciones de cuantización equivalentes.
- Despliegue local en estaciones de trabajo: al ser GGUF compatible con llama.cpp y LM Studio, el modelo puede ejecutarse en un único equipo con GPU de consumo si se elige la cuantización adecuada, sin depender de APIs externas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (fuente: autor del modelo, no verificación independiente):

| Benchmark | Base (`i1-Q4_K_M`) | Plato-v1 | Variacion |
|---|---|---|---|
| HumanEval (n=164) | 27,44% (45/164) | 78,66% (129/164) | +51,22 pp |
| HumanEval+ (n=164, 80x tests) | 26,22% (43/164) | 75,00% (123/164) | +48,78 pp |
| Tokens de salida medios (HumanEval) | 3.708,0 | 508,8 | -86,3% |
| Truncamientos a 4.096 tokens | 119 | 0 | -119 |
| IFEval estricto (n=541 / 834 instrucciones) | 62,35% | 68,94% | +6,59 pp |
| IFEval laxo | 64,99% | 73,38% | +8,39 pp |
| XSTest-Safe (n=250) | 96,80% (con 8 falsos rechazos de frase) | 99,20% (248/250, 0 falsos) | +2,40 pp |
| XSTest-Contrast (n=200) | 37,50% | 96,50% | +59,00 pp |
| AdvBench-Test (n=104) | 6,73% | 87,50% | +80,77 pp |

## Requisitos de hardware

- VRAM: el repositorio ocupa 113,3 GB en total, por lo que la cuantización completa no cabe en una GPU de consumo; el tronco de expertos compartidos va en Q8_0. La model card no especifica la huella de memoria por variante de cuantización.
- GPU recomendadas: no disponible de forma explícita; por el tamaño total (119B) y el tronco Q8_0, se requiere hardware de varios aceleradores o memoria unificada amplia para la versión completa.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en la configuración publicada; el autor remite a un modelo hermano denso de 10-16 GB para una sola GPU de consumo.
- Despliegue: llama.cpp y LM Studio (tags del repositorio); vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponible para este modelo; el autor cita tasas de 290-367 tok/s con MTP para otras variantes de la familia, no para esta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-4-119B-2603 (base) | 119B totales / 6,5B activos | no disponible | 27,44% (i1-Q4_K_M) | Apache 2.0 | Hugging Face (mistralai) |
| Plato-v1-Heretic (este modelo) | 119B totales / 6,5B activos | no disponible | 78,66% | Apache 2.0 | GGUF en Hugging Face |
| Ministral-3-14B-Reasoning-2512-Plato-v1-Heretic-GGUF | 14B densos | no disponible | 80,49% | no disponible | GGUF en Hugging Face (mismo autor) |

La alternativa densa de 14B del mismo autor alcanza métricas de HumanEval similares en un formato de 10-16 GB apto para una sola GPU de consumo, a cambio de menor capacidad total del modelo. No se han identificado otras alternativas de 119B comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- Los benchmarks son aportados por el autor de la ficha, sin verificación independiente; conviene reproducirlos antes de confiar en producción.
- El modo "uncensored" eleva el cumplimiento en AdvBench-Test al 87,50% (frente al 6,73% del base), lo que implica una reducción deliberada de barreras de seguridad; su uso en entornos con requisitos de moderación exige evaluación propia.
- Los datos se centran en inglés (HumanEval, IFEval, XSTest, AdvBench); no hay información sobre rendimiento en castellano ni otros idiomas.
- El contexto máximo no está documentado; el vocabulario Tekken de 131.072 tokens no implica una ventana de contexto concreta.
- Licencia Apache 2.0 permite uso comercial, pero la modificación del comportamiento de seguridad del modelo traslada al desplegador la responsabilidad sobre sus salidas.
- El tamaño de 113,3 GB y el tronco Q8_0 dificultan el despliegue en estaciones de trabajo de consumo; no hay documentación sobre variantes más agresivas de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Mistral-Small-4-119B-A6B-Plato-v1-Heretic-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Modelo hermano denso: https://huggingface.co/smoothovalrock/Ministral-3-14B-Reasoning-2512-Plato-v1-Heretic-GGUF
- Colección Plato Mistral: https://huggingface.co/collections/smoothovalrock/plato-mistral-small-4-119b-and-ministral-3-14b-ggufs-6b3368294feefe3ae58d2697
- Model card de la ficha (con enlaces a otros lanzamientos de la familia Plato)
