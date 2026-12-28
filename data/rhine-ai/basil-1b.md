# Rhine-AI/basil-1b

## Resumen

Basil-1B es un modelo de lenguaje de difusión de 1.000 millones de parámetros (1.000.251.680 según los metadatos del Hub), desarrollado desde cero por Rhine AI Lab, laboratorio asociado a la Universidad de Basilea. No parte de ningún peso preentrenado: se entrenó sobre aproximadamente 89.000 millones de tokens en unas 1.900 horas de GPU, con el objetivo de ofrecer razonamiento matemático y generación de código con la precisión de modelos autorregresivos de tamaño similar pero con una latencia mucho menor gracias a la decodificación en paralelo por bloques.

La arquitectura es un transformer con profundidad repetida (*looped transformer*): un preludio de 2 bloques, un núcleo de 5 bloques reutilizado hasta 4 veces y una coda de 7 bloques, de modo que cada pasada hacia delante ejecuta 29 bloques con solo 1B de parámetros. La decodificación emplea difusión de bloques con estado uniforme y tamaño de bloque 32: cada bloque arranca con tokens aleatorios y se refina en paralelo mientras los bloques anteriores permanecen fijos y en caché.

El punto que lo hace relevante ahora es su eficiencia: en una sola H200 alcanza 49,71 % de media entre GSM8K, MATH-500, MBPP y HumanEval a 1.185 tok/s en FP8, cifras que el autor sitúa al nivel de Gemma-3-1B y LLaDA-8B, y por encima de todos los modelos de difusión medidos en velocidad. Se publica con licencia Apache 2.0 y un checkpoint alternativo con destilación temporal (Basil-1B-TSD).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión por bloques con profundidad repetida (preludio de 2 bloques + núcleo de 5 bloques reutilizado hasta 4 veces + coda de 7 bloques; 29 bloques por pasada) |
| Parámetros totales | 1.000.251.680 (≈1B) según metadatos del Hub |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como cifra oficial; los ejemplos de inferencia usan `max_seq=4864` y MATH-500 se evalúa con 4k |
| Tipos de cuantización | BF16 y FP8 (float8_e4m3fn estático por tensor, con `lm_head` en BF16). FP8 requiere SM90+ (Hopper o Blackwell) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Basil-1B es un modelo de lenguaje de difusión, no autorregresivo. Concretamente emplea *uniform-state block diffusion* con tamaño de bloque 32: cada bloque se inicializa con tokens aleatorios y se refina de forma iterativa y paralela, mientras los bloques ya resueltos quedan fijos y cacheados. La profundidad se consigue reciclando bloques: el núcleo de 5 bloques se aplica hasta 4 veces, lo que permite ejecutar el equivalente a 29 bloques con una huella de parámetros de 1B. El pipeline de inferencia incluido (`basil_infer`) expone un motor de bloques (`SigmaFastBlockEngine`) con modos de decodificación especulativa y batching continuo.

El entrenamiento se realizó íntegramente desde cero sobre unos 89.000 millones de tokens en aproximadamente 1.900 horas de GPU, sin pesos preentrenados en su linaje. Tras el preentrenamiento hubo un post-entrenamiento propio con dos técnicas: RL mediante GDSD (arXiv:2605.29398) y destilación temporal (Temporal Self-Distillation, TSD, arXiv:2609.15177), esta última aplicada al checkpoint Basil-1B-TSD. El paper principal de la arquitectura y los resultados es arXiv:2612.37545. La composición detallada del dataset y si se empleó DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés con modo *think* (razonamiento dentro de etiquetas think antes de responder) y modo *no-think* (turno del asistente pre-rellenado con un bloque think vacío).
- Razonamiento matemático: resolución de problemas de competición tipo GSM8K y MATH-500.
- Generación y resolución de código en Python: evaluado en HumanEval y MBPP.
- Decodificación en paralelo por bloques con especulación sin pérdida (`lossless`) y modos acelerados `gated_of`, `gated_of_nofree` y `self_of`.
- Batching continuo con buckets configurables (por ejemplo `(1, 4, 8, 12)`), pensado para servir cargas concurrentes.
- Conversación multi-turno (pipeline `text-generation` y tag `conversational`).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo *think* ofrece razonamiento interno de una sola consulta.
- Capacidades multilingües: limitadas al inglés.
- Capacidades de visión, audio o multimodalidad: no disponibles.

## Casos de uso

- Tutoría de matemáticas paso a paso: el modo *think* permite que el modelo razone antes de dar la solución, y el formato bloque a bloque hace que la respuesta final llegue de forma más rápida que un modelo autorregresivo equivalente, reduciendo la espera percibida por el estudiante.
- Asistencia a la resolución de ecuaciones y problemas de competición: con alrededor del 47 % en MATH-500 (4k) y más del 71 % en GSM8K, es adecuado como sistema de primera pasada en un cuaderno interactivo o herramienta de apoyo al estudio, con revisión humana.
- Generación de código Python en herramientas de desarrollo: los modos `lossless` y `gated_of` mantienen precisión en HumanEval (42,7 %–46,3 %) mientras generan a 651–1.185 tok/s en una sola H200, lo que permite completar funciones o esqueletos de tests con baja latencia interactiva.
- Autocompletado en editor y generación de tests unitarios: el batching continuo (`--batch-size 8`, hasta 13.460 tok/s en FP8 con bs=64 en una H200) permite atender a muchos usuarios simultáneamente desde un único acelerador, útil para despliegues pequeños y medianos con presupuesto de hardware limitado.
- Investigación en modelos de difusión: al ser código de inferencia abierto (`Rhine-AI-Lab/basil`) y pesos Apache 2.0, sirve como base reproducible para estudiar decodificación por bloques, destilación temporal y técnicas de especulación en modelos de difusión de lenguaje.
- Sustituto económico de modelos autorregresivos en entornos de producción con presupuesto: al necesitar una sola H200 (o incluso BF16 en cualquier GPU moderna para el modo `lossless`), permite servir cargas de razonamiento y código con menor coste de latencia que modelos de tamaño similar sin modelo borrador.
- Evaluación comparativa de técnicas de decodificación: los modos `stepwise`, `lossless`, `gated_of_nofree` y `gated_of` ofrecen puntos de operación con paridad de precisión y distinta velocidad, útiles como banco de pruebas de sistemas de servicio.

## Benchmarks y rendimiento

Evaluación zero-shot, una H200, batch size 1, sobre los conjuntos de test completos: GSM8K (1.319), MATH-500 (500, 4k), MBPP (500) y HumanEval (164); 2.483 preguntas en total. FP8 es float8_e4m3fn estático por tensor con `lm_head` en BF16.

| Punto de operación | `--mode` | `--precision` | GSM8K | MATH-500 | MBPP | HumanEval | Media | tok/s |
|---|---|---|---|---|---|---|---|---|
| Un token por pasada (referencia) | `stepwise` | `bf16` | ~73 % | ~46 % | ~35 % | ~45 % | ~50,00 % | ~330 |
| Especulativo (sin pérdida) | `lossless` | `bf16` | 72,7 % | 44,2 % | 36,4 % | 46,3 % | 49,91 % | 651 |
| Especulativo (sin pérdida) | `lossless` | `fp8` | 73,5 % | 46,0 % | 35,2 % | 45,1 % | 49,97 % | 749 |
| Gated-OF (0 free) | `gated_of_nofree` | `fp8` | 72,0 % | 47,8 % | 34,2 % | 45,1 % | 49,78 % | 1.111 |
| Gated-OF + free (recomendado) | `gated_of` | `fp8` | 71,6 % | 47,6 % | 37,0 % | 42,7 % | 49,71 % | 1.185 |

Del checkpoint Basil-1B-TSD (destilación temporal) el autor reporta `prefix_eb` en BF16 (50,93 % a 903 tok/s) y los puntos máximos de velocidad en FP8: `gated_of` (48,68 % a 1.318 tok/s) y `self_of` (47,10 % a 1.459 tok/s).

Comparativas de velocidad citadas por el autor (misma categoría, una H200 cuando aplica):

| Modelo | tok/s |
|---|---|
| Basil-1B (modo `gated_of`, FP8) | 1.185 |
| Llama-3.2-1B (autorregresivo, sin borrador) | 888 |
| DiffusionGemma-26B | 1.171 |
| LLaDA-2.1-mini | 840 |
| Qwen3-1.7B (sin borrador) | 422–505 |
| Uno-0.9B | 519 |
| FLARE-4B | 404–433 |
| Uno-7B | 324 |
| LLaDA-8B / LLaDA-1.5-8B | 148–164 |
| SDAR-1.7B | 154 |
| Dream-7B | 96 |
| Llama-3.2-1B con borrador EAGLE-3 | 1.924 (a menor precisión, 36,5 %) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 1B de parámetros, el checkpoint pesa unos 4,0 GB en el repositorio del Hub; en BF16 ocupa aproximadamente 2 GB y en FP8 alrededor de 1 GB, más cachés de KV y buffers de bloque cuya huella exacta no figura en la información.
- GPU recomendadas: H200 para los puntos de rendimiento publicados (una sola GPU). El modo FP8 exige Hopper o Blackwell (SM90+); el modo BF16 funciona en cualquier GPU CUDA moderna.
- Cabida en GPU de consumo: el modo `lossless` en BF16 está declarado como compatible con cualquier GPU CUDA moderna, lo que incluye GPU de consumo; no se especifican modelos concretos.
- Opciones de despliegue: repositorio oficial `Rhine-AI-Lab/basil` con `basil-infer` y la librería `basil_infer` (`SigmaFastBlockEngine`, `load_basil_checkpoint`, `generate`); descarga automática desde el Hub. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: 651 tok/s (BF16, `lossless`), 749 tok/s (FP8, `lossless`), 1.111 tok/s (FP8, `gated_of_nofree`), 1.185 tok/s (FP8, `gated_of`) con bs=1 en una H200; batching continuo con hasta 13.460 tok/s en FP8 con bs=64 en una H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Tokens de entrenamiento | Media en GSM8K/MATH-500/MBPP/HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Basil-1B (`gated_of`, FP8) | ~1B | Difusión por bloques con profundidad repetida | ~89B | 49,71 % a 1.185 tok/s | Apache 2.0 | Hugging Face (Rhine-AI/basil-1b) |
| Gemma-3-1B | ~1B | Autorregresivo | No disponible | El autor lo sitúa al nivel de Basil-1B (sin cifras propias en la información) | No disponible | No disponible en esta información |
| LLaDA-8B | 8B | Difusión de lenguaje | No disponible | El autor lo sitúa al nivel de Basil-1B en precisión, a 148 tok/s | No disponible | No disponible en esta información |
| LLaDA-2.1-mini | No disponible | Difusión de lenguaje | No disponible | No disponible; 840 tok/s | No disponible | No disponible en esta información |
| Dream-7B | 7B | Difusión de lenguaje | No disponible | No disponible; 96 tok/s | No disponible | No disponible en esta información |
| Llama-3.2-1B | ~1B | Autorregresivo | No disponible | No disponible; 888 tok/s sin borrador | No disponible | No disponible en esta información |

## Limitaciones y advertencias

- Solo inglés: el modelo está etiquetado con `en` y no se declara soporte multilingüe; cualquier uso en español, catalán o gallego no está respaldado por evaluaciones.
- Riesgo de alucinación: es un modelo de 1B con razonamiento interno en modo *think*; los porcentajes de HumanEval (42,7 % en el punto recomendado) y MBPP (37,0 %) indican que una fracción mayoritaria de las soluciones de código necesita verificación.
- La comparación con Gemma-3-1B y LLaDA-8B es una afirmación del autor sobre la media agregada; no se detallan los resultados por benchmark de los modelos comparados.
- Los resultados de velocidad están medidos en una única H200 con bs=1; no hay datos publicados de latencia en GPU de consumo ni con cuantizaciones por debajo de FP8 (GPTQ, AWQ, Q4, etc. no disponibles).
- FP8 requiere Hopper o Blackwell; en gran parte del parque de GPU instalado solo está disponible BF16, con menor rendimiento (651 tok/s en `lossless`).
- La longitud máxima de secuencia no está documentada como especificación oficial; los ejemplos usan `max_seq=4864` y la evaluación de MATH-500 se hace a 4k, por lo que no debe asumirse una ventana mayor sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye tal cual, sin garantías; el desarrollador es un laboratorio académico (Universidad de Basilea) y no hay información sobre soporte a largo plazo, actualizaciones de seguridad ni política de moderación de contenido.
- La técnica de difusión por bloques cambia el comportamiento respecto a modelos autorregresivos: la salida puede corregirse dentro del bloque, lo que dificulta razonar sobre el streaming token a token en aplicaciones que asumen autocompletado incremental clásico.
- Existen dos checkpoints con características distintas (`basil-1b` y `basil-1b-tsd`); elegir el inadecuado para el punto de operación deseado altera precisión y velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rhine-AI/basil-1b
- Checkpoint alternativo (TSD): https://huggingface.co/Rhine-AI/basil-1b-tsd
- Código de inferencia en GitHub: https://github.com/Rhine-AI-Lab/basil
- Blog del modelo: https://basil.rhinelab.ai
- Paper principal: https://arxiv.org/abs/2612.37545
- Paper de GDSD (RL): https://arxiv.org/abs/2605.29398
- Paper de Temporal Self-Distillation (TSD): https://arxiv.org/abs/2609.15177
