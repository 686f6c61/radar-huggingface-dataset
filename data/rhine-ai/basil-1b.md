# Rhine-AI/basil-1b

## Resumen

Basil-1B es un modelo de lenguaje de difusión de aproximadamente 1.000 millones de parámetros, desarrollado desde cero por Rhine AI Lab en la Universidad de Basilea. A diferencia de los transformers autorregresivos convencionales, genera texto mediante difusión por bloques con estado uniforme: cada bloque de 32 tokens se inicializa con tokens aleatorios y se refina en paralelo, manteniendo fijos y en caché los bloques anteriores. Está especializado en razonamiento, matemáticas y código, y se distribuye como checkpoint base post-entrenado bajo licencia Apache 2.0.

Su relevancia radica en la eficiencia: fue entrenado con unos 89.000 millones de tokens en aproximadamente 1.900 horas de GPU, sin pesos preentrenados en su linaje, y alcanza un promedio de 49,71 % en GSM8K, MATH-500, MBPP y HumanEval a 1.185 tokens por segundo en una sola H200 en FP8. Según el autor, iguala a Gemma-3-1B y LLaDA-8B en precisión con al menos 22 veces menos tokens de entrenamiento, y supera en velocidad a todos los modelos de difusión medidos.

La arquitectura emplea profundidad en bucle (looped transformer): un preludio de 2 bloques, un núcleo de 5 bloques reutilizado hasta 4 veces y una coda de 7 bloques, lo que supone 29 bloques por pasada hacia delante con 1.000 millones de parámetros. El post-entrenamiento se realizó con métodos propios: RL con GDSD y destilación temporal auto-supervisada (TSD) en el checkpoint hermano Basil-1B-TSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer) con difusión por bloques de estado uniforme (block-diffusion, block size 32) |
| Parametros totales | 1.000.251.680 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de inferencia usa `max_seq=4864` |
| Tipos de cuantizacion | BF16 y FP8 estático por tensor (`float8_e4m3fn`, con `lm_head` en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Basil-1B es un modelo de difusión de lenguaje, no un transformer autorregresivo. Su núcleo es un transformer en bucle con 29 bloques efectivos por pasada: 2 bloques de preludio, 5 bloques de núcleo reutilizados hasta 4 veces y 7 bloques de coda. La decodificación usa difusión por bloques de estado uniforme con tamaño de bloque 32: cada bloque parte de tokens aleatorios y se refina de forma paralela, mientras los bloques anteriores permanecen fijos y se almacenan en caché. Esto permite generar varios tokens por pasada y explica su velocidad de decodificación.

El entrenamiento se hizo desde cero con aproximadamente 89.000 millones de tokens en unas 1.900 horas de GPU, sin pesos preentrenados en ninguna parte de su linaje. El post-entrenamiento incluyó aprendizaje por refuerzo con GDSD (arXiv:2605.29398) y, en la variante Basil-1B-TSD, destilación temporal auto-supervisada (TSD, arXiv:2609.15177). La model card no detalla la composición del dataset ni si hubo fases de SFT o DPO convencionales.

## Capacidades

- Generación de texto en inglés con modo de razonamiento explícito: en modo *think* el modelo razona dentro de etiquetas think antes de responder; en modo *no-think* el turno del asistente se prellena con un bloque think vacío.
- Razonamiento matemático y resolución de problemas (evaluado en GSM8K y MATH-500).
- Generación de código (evaluado en MBPP y HumanEval).
- Decodificación especulativa sin pérdida (`lossless`) y modos acelerados (`gated_of`, `gated_of_nofree`).
- Procesamiento por lotes continuo (continuous batching), con hasta 13.460 tok/s en FP8 con tamaño de lote 64 en una H200 según el autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el modo *think* sugiere razonamiento interno, pero no se documentan capacidades de agente.
- Capacidades multilingües: solo inglés.
- Visión o audio: no disponible.

## Casos de uso

- Resolución de problemas matemáticos en producción educativa: el modelo está entrenado y evaluado específicamente en GSM8K y MATH-500, con modo *think* para mostrar el razonamiento paso a paso, lo que lo hace adecuado para tutores automáticos que necesitan justificar cada respuesta.
- Generación y autocompletado de código en pipelines de desarrollo: con resultados en MBPP (37,0 % en el punto recomendado) y HumanEval (42,7 %), puede usarse como asistente de código ligero en entornos con GPU única, donde su velocidad de 1.185 tok/s reduce la latencia percibida.
- Servicio de inferencia de alto rendimiento en una sola GPU: el modo `gated_of` en FP8 alcanza 1.185 tok/s en una H200 y el batching continuo llega a 13.460 tok/s con lote 64, lo que permite atender múltiples peticiones concurrentes con un solo acelerador.
- Despliegue en entornos con presupuesto de memoria reducido: al tener 1.000 millones de parámetros y soportar BF16 y FP8, cabe en GPUs de consumo modernas en BF16 y en GPUs Hopper o Blackwell en FP8, útil para prototipos y pruebas locales.
- Investigación en modelos de difusión de lenguaje: al ser un checkpoint entrenado desde cero con arquitectura de difusión por bloques y código de inferencia abierto en GitHub, sirve como base reproducible para estudiar decodificación no autorregresiva y comparar curvas de precisión frente a velocidad.
- Evaluación comparativa de modos de decodificación: los distintos modos (`stepwise`, `lossless`, `gated_of`, `gated_of_nofree`) permiten medir el compromiso entre precisión y rendimiento en un mismo modelo, útil para calibrar infraestructura de serving.
- Generación de texto en inglés con razonamiento interno para tareas de análisis: el modo *think* permite obtener cadenas de razonamiento antes de la respuesta final, aplicable a resolución de problemas estructurados.

## Benchmarks y rendimiento

Resultados del autor en splits de test completos (GSM8K 1.319, MATH-500 500, MBPP 500, HumanEval 164; 2.483 preguntas en total), zero-shot, 1× H200, lote 1. FP8 es `float8_e4m3fn` estático por tensor con `lm_head` en BF16.

| Punto de operación | Modo | Precisión | GSM8K | MATH-500 | MBPP | HumanEval | Media | tok/s |
|---|---|---|---|---|---|---|---|---|
| Un token por pasada (referencia) | `stepwise` | BF16 | ~73 % | ~46 % | ~35 % | ~45 % | ~50,00 % | ~330 |
| Especulativo (sin pérdida) | `lossless` | BF16 | 72,7 % | 44,2 % | 36,4 % | 46,3 % | 49,91 % | 651 |
| Especulativo (sin pérdida) | `lossless` | FP8 | 73,5 % | 46,0 % | 35,2 % | 45,1 % | 49,97 % | 749 |
| Gated-OF (0 free) | `gated_of_nofree` | FP8 | 72,0 % | 47,8 % | 34,2 % | 45,1 % | 49,78 % | 1.111 |
| Gated-OF + free (recomendado) | `gated_of` | FP8 | 71,6 % | 47,6 % | 37,0 % | 42,7 % | 49,71 % | 1.185 |

Comparación de precisión y velocidad declarada por el autor:

| Modelo | Precisión media | Velocidad (tok/s) |
|---|---|---|
| Basil-1B (recomendado, FP8) | 49,71 % | 1.185 |
| Gemma-3-1B | 48,2 % | no disponible |
| SmolLM2-1.7B | 36,1 % | no disponible |
| Llama-3.2-1B | 34,5 % | 888 |
| OLMo-2-1B | 32,5 % | no disponible |
| Llama-3.2-1B + EAGLE-3 | 36,5 % | 1.924 |
| DiffusionGemma-26B | no disponible | 1.171 |
| LLaDA-2.1-mini | no disponible | 840 |
| Uno-0.9B | no disponible | 519 |
| FLARE-4B | no disponible | 404–433 |
| Uno-7B | no disponible | 324 |
| LLaDA-8B / LLaDA-1.5-8B | no disponible | 148–164 |
| SDAR-1.7B | no disponible | 154 |
| Dream-7B | no disponible | 96 |
| Qwen3-1.7B | no disponible | 422–505 |

El checkpoint Basil-1B-TSD alcanza, según el autor, 50,93 % a 903 tok/s en BF16 (`prefix_eb`) y 48,68 % a 1.318 tok/s en FP8 (`gated_of`).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1.000 millones de parámetros, el peso en BF16 ocupa aproximadamente 2 GB y en FP8 aproximadamente 1 GB, más memoria de activaciones y caché de bloques.
- GPU recomendadas: H200 para los puntos de referencia publicados (1× H200, lote 1); FP8 requiere Hopper o Blackwell (SM90+).
- BF16 funciona en cualquier GPU CUDA moderna según la model card.
- Cabe en GPU de consumo en BF16 (no se especifican modelos concretos).
- Opciones de despliegue: motor propio `basil-infer` del repositorio Rhine-AI-Lab/basil, con soporte de batching continuo (`--batch-size`), modos de decodificación y precisión BF16/FP8. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.185 tok/s en FP8 `gated_of` con lote 1 en H200; 749 tok/s en FP8 `lossless`; 651 tok/s en BF16 `lossless`; hasta 13.460 tok/s en FP8 con lote 64 en H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basil-1B | 1,0 B | no disponible (ejemplo con `max_seq=4864`) | 49,71 % (FP8 recomendado) | Apache 2.0 | Hugging Face + GitHub |
| Gemma-3-1B | 1 B | no disponible | 48,2 % | no disponible en esta ficha | no disponible |
| LLaDA-8B | 8 B | no disponible | no disponible | no disponible | no disponible |
| Llama-3.2-1B | 1 B | no disponible | 34,5 % | no disponible | no disponible |
| SmolLM2-1.7B | 1,7 B | no disponible | 36,1 % | no disponible | no disponible |

La comparativa se basa en los datos declarados por el autor de Basil-1B; los datos de contexto y licencia de los modelos alternativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Es un modelo de 1.000 millones de parámetros, por lo que su precisión media (~50 %) implica errores frecuentes en matemáticas y código; no es adecuado para tareas que exijan alta fiabilidad sin verificación.
- Riesgo de alucinación inherente a modelos de este tamaño; no se documentan mecanismos de mitigación.
- El contexto máximo no está documentado de forma explícita; el ejemplo de código usa `max_seq=4864`, por lo que no debe asumirse una ventana mayor.
- La precisión FP8 requiere hardware Hopper o Blackwell (SM90+); en GPUs anteriores solo está disponible BF16.
- La decodificación por difusión y los modos acelerados (`gated_of`, `self_of`) introducen pequeñas pérdidas de precisión frente al modo sin pérdida (49,71 % frente a 49,97 %).
- No se documentan capacidades de tool calling, agentes ni visión.
- El código de inferencia es propio (`basil-infer`); no hay integración documentada con ecosistemas estándar como vLLM, llama.cpp u Ollama, lo que puede limitar su adopción en producción.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; no se indican restricciones adicionales en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Rhine-AI/basil-1b
- Checkpoint TSD: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Blog: https://basil.rhinelab.ai
- Código de inferencia en GitHub: https://github.com/Rhine-AI-Lab/basil
- Laboratorio: https://rhinelab.ai
- Paper GDSD: https://arxiv.org/abs/2605.29398
- Paper TSD: https://arxiv.org/abs/2609.15177
