# Rhine-AI/basil-1b

## Resumen

Basil-1B es un modelo de lenguaje de difusión de 1.000.251.680 parámetros, entrenado desde cero por Rhine AI Lab en la Universidad de Basilea. Resuelve el problema de generar texto mediante difusión por bloques (block diffusion) en lugar de decodificación autorregresiva: cada bloque de 32 tokens parte de tokens aleatorios y se refina en paralelo, lo que permite throughput muy superior al de modelos autorregresivos de tamaño equivalente.

El modelo está especializado en matemáticas y código, aunque también es conversacional, y se publica como checkpoint base post-entrenado con licencia Apache 2.0. Su arquitectura es un transformer con profundidad en bucle (looped transformer): 2 bloques de preludio, un núcleo de 5 bloques reutilizado hasta 4 veces y una coda de 7 bloques, ejecutando 29 bloques por forward pass con solo 1B parámetros.

Es relevante ahora porque alcanza el nivel de Gemma-3-1B y LLaDA-8B en GSM8K, MATH-500, MBPP y HumanEval tras entrenar con unos 89B tokens (al menos 22 veces menos que sus comparables) y en unas 1.900 GPU-horas. En una H200 en FP8 registra 49,71% de media a 1.185 tok/s, y con el checkpoint TSD llega a 1.459 tok/s.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión por bloques con profundidad en bucle (looped transformer); block diffusion uniform-state, tamaño de bloque 32 |
| Parámetros totales | 1.000.251.680 |
| Parámetros activos | No aplica (no es MoE); el forward pass recorre 29 bloques (2 preludio + 5 núcleo repetidos hasta 4 veces + 7 coda) |
| Longitud de contexto | No disponible en la información proporcionada (el motor de inferencia usa max_seq=4864) |
| Tipos de cuantización | BF16, FP8 estática por tensor (float8_e4m3fn, con lm_head en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con código personalizado (trust_remote_code=True) |

## Arquitectura y entrenamiento

La arquitectura combina dos innovaciones: block diffusion y looped depth. En lugar de generar token a token de forma autorregresiva, Basil-1B genera bloques de 32 tokens que comienzan como tokens aleatorios y se refinan en paralelo dentro de un proceso de difusión de estado uniforme; los bloques anteriores permanecen fijos y se cachean, lo que permite paralelizar el cálculo dentro de cada bloque y reutilizar el estado entre bloques. La profundidad se logra reutilizando un núcleo de 5 bloques hasta 4 veces entre un preludio de 2 bloques y una coda de 7 bloques, de modo que un modelo de 1B parámetros ejecuta 29 bloques por forward pass.

El entrenamiento se hizo desde cero, sin pesos preentrenados en su linaje, sobre aproximadamente 89B tokens en unas 1.900 GPU-horas. El post-entrenamiento emplea dos métodos propios del laboratorio: RL con GDSD (arXiv:2605.29398) y Temporal Self-Distillation (TSD, arXiv:2609.15177), este último aplicado en la variante Basil-1B-TSD. La inferencia soporta además modos de decodificación especulativa sin pérdida (`lossless`), gated-OF (`gated_of`, `gated_of_nofree`) y self-OF, así como un modo de razonamiento con etiquetas think dentro de las cuales el modelo delibera antes de responder.

## Capacidades

- Generación de texto en inglés, con modo conversacional (chat template con roles user/assistant).
- Razonamiento matemático: resolución de problemas de competición tipo MATH-500 y problemas de aritmética de nivel escolar tipo GSM8K.
- Generación de código: evaluación en MBPP y HumanEval.
- Modo de razonamiento explícito (etiquetas think) y modo sin razonamiento (bloque think vacío pre-rellenado en el turno del asistente).
- Decodificación especulativa sin pérdida y modos acelerados gated-OF / self-OF para despliegue en producción.
- Procesamiento por bloques en paralelo (block size 32) con caché de bloques previos.
- Batching continuo en el motor `basil-infer` (hasta 13.460 tok/s en FP8 con batch size 64 en una H200).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles de forma explícita en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Multilingüismo: solo inglés según la model card.

## Casos de uso

- Resolución de problemas matemáticos paso a paso: el modelo está entrenado específicamente para matemáticas (47,6% en MATH-500 y 71,6% en GSM8K) y admite modo de razonamiento con etiquetas think, adecuado para tutores automáticos o pipelines de verificación de problemas.
- Generación de código en pipelines de CI/CD: con 42,7% en HumanEval y 37,0% en MBPP, puede generar tests, fragmentos y parches en inglés, aunque para tareas críticas conviene revisión humana.
- Evaluación de soluciones y explicaciones técnicas: el modo conversacional con chat template permite usado como asistente para explicar código y demostraciones matemáticas.
- Investigación en modelos de difusión para lenguaje: es un punto de referencia reproducible (checkpoints base y TSD, métodos GDSD y TSD documentados) para comparar block diffusion frente a autorregresivos con igual presupuesto de cómputo.
- Servicio de alta concurrencia en producción: con el motor `basil-infer` y batching continuo, alcanza hasta 13.460 tok/s en FP8 con batch size 64 sobre una H200, útil para cargas de generación masiva en inglés.
- Despliegue en GPU de gama alta con presupuesto de latencia estricto: los modos gated-OF (1.185 tok/s) y TSD self-OF (1.459 tok/s) permiten servir tokens a velocidad superior a la de modelos autorregresivos de 1B.
- Experimentación académica con licencia permisiva: Apache 2.0 y entrenamiento desde cero permiten estudiar el efecto de la difusión por bloques y la destilación temporal sin restricciones de uso comercial.
- Prototipado de asistentes de matemáticas y programación en inglés: con un único checkpoint de 1B parámetros se cubren ambas áreas sin necesitar modelos separados.

## Benchmarks y rendimiento

Evaluación zero-shot sobre splits completos: GSM8K (1.319), MATH-500 (500, 4k), MBPP (500), HumanEval (164), 2.483 preguntas en total, en 1× H200 y bs=1. FP8 es float8_e4m3fn estática por tensor con lm_head en BF16.

| Punto de operación | `--mode` | `--precision` | GSM8K | MATH-500 | MBPP | HumanEval | Media | tok/s |
|---|---|---|---|---|---|---|---|---|
| Un token por pasada (referencia) | `stepwise` | `bf16` | ~73% | ~46% | ~35% | ~45% | ~50,00% | ~330 |
| Especulativo (sin pérdida) | `lossless` | `bf16` | 72,7% | 44,2% | 36,4% | 46,3% | 49,91% | 651 |
| Especulativo (sin pérdida) | `lossless` | `fp8` | 73,5% | 46,0% | 35,2% | 45,1% | 49,97% | 749 |
| Gated-OF (0 free) | `gated_of_nofree` | `fp8` | 72,0% | 47,8% | 34,2% | 45,1% | 49,78% | 1.111 |
| Gated-OF + free (recomendado) | `gated_of` | `fp8` | 71,6% | 47,6% | 37,0% | 42,7% | 49,71% | 1.185 |

El checkpoint Basil-1B-TSD reproduce los puntos de mayor velocidad y de máxima precisión: BF16 `prefix_eb` con 50,93% a 903 tok/s, FP8 TSD `gated_of` con 48,68% a 1.318 tok/s y FP8 TSD `self_of` con 47,10% a 1.459 tok/s. La model card afirma que el modelo está a la altura de Gemma-3-1B y LLaDA-8B en GSM8K, MATH-500, MBPP y HumanEval, tras entrenar con al menos 22 veces menos tokens, y que es más rápido que cualquier otro modelo de difusión medido; no se publican en la información disponible las cifras exactas de esos comparables para completar una tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.000.251.680 parámetros, en BF16 el peso ocupa aproximadamente 2 GB y en FP8 aproximadamente 1 GB, más estado de KV y búferes del motor, por lo que se espera que quepa con holgura en GPU de gama alta y muy probablemente en GPU de consumo.
- GPU recomendadas: H200 para los puntos de throughput publicados (1.185 tok/s en `gated_of` FP8, hasta 13.460 tok/s FP8 a bs=64 con `eb_t030`).
- Precisión FP8: requiere Hopper o Blackwell (SM90 o superior).
- Precisión BF16: funciona en cualquier GPU CUDA moderna, según la model card.
- Cabe en GPU de consumo: no se publica medición concreta; el tamaño de pesos (~1-2 GB) lo hace viable en GPUs de consumo, aunque no hay cifras oficiales de latencia en esas tarjetas en la información disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; motor propio `basil-infer` (instalación con `uv sync` desde el repositorio GitHub Rhine-AI-Lab/basil); API Python `basil_infer` con `SigmaFastBlockEngine`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 330 tok/s en `stepwise` BF16, 651 tok/s en `lossless` BF16, 749 tok/s en `lossless` FP8, 1.111 tok/s en `gated_of_nofree` FP8, 1.185 tok/s en `gated_of` FP8 y 1.459 tok/s en TSD `self_of` FP8, todo con bs=1 en una H200. En batching continuo, 13.460 tok/s FP8 con batch size 64 en una H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (referencia model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basil-1B | 1.000.251.680 | No disponible | 49,71% de media a 1.185 tok/s (H200, FP8); 49,97% a 749 tok/s en modo lossless | Apache 2.0 | Hugging Face (Rhine-AI/basil-1b) y checkpoint TSD |
| Gemma-3-1B | 1B | No disponible en la información | A la altura de Basil-1B en GSM8K, MATH-500, MBPP y HumanEval según la model card de Basil | No disponible en la información | No disponible en la información |
| LLaDA-8B | 8B (difusión) | No disponible | A la altura de Basil-1B en los mismos benchmarks según la model card de Basil; Basil-1B es más rápido que todos los modelos de difusión medidos | No disponible en la información | No disponible en la información |
| Basil-1B-TSD | 1.000.251.680 | No disponible | 50,93% BF16 `prefix_eb` a 903 tok/s; 48,68% FP8 `gated_of` a 1.318 tok/s; 47,10% FP8 `self_of` a 1.459 tok/s | Apache 2.0 | Hugging Face (Rhine-AI/basil-1b-tsd) |

No se dispone de los valores numéricos exactos de Gemma-3-1B y LLaDA-8B en la información proporcionada; la comparación se limita a lo que declara la model card de Basil-1B.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; no hay datos de calidad en castellano ni en otros idiomas.
- Especialización: el entrenamiento y la evaluación se centran en matemáticas y código; el rendimiento en otras tareas (redacción general, diálogo abierto, dominios legales o médicos) no está documentado.
- Riesgo de alucinación: no se publican tasas de alucinación ni evaluaciones de veracidad; como modelo de 1B parámetros entrenado con ~89B tokens, la fiabilidad factual no está garantizada.
- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no hay restricciones adicionales documentadas.
- Requiere `trust_remote_code=True` y código personalizado para cargar el modelo en `transformers`, con el riesgo de seguridad que implica ejecutar código remoto.
- FP8 solo está soportado en SM90 o superior (Hopper/Blackwell); en GPU anteriores hay que recurrir a BF16.
- La longitud de contexto no está especificada en la model card; el ejemplo del motor usa max_seq=4864, pero no se confirma como límite oficial del modelo.
- La decodificación por bloques de 32 tokens implica que la generación no es token a token; flujos que requieran streaming estricto token a token pueden no encajar sin adaptación.
- Los resultados publicados incluyen valores aproximados (~) para el punto `stepwise` de referencia, por lo que la comparación exacta con esa configuración es limitada.
- Un checkpoint de 1B parámetros entrenado con ~89B tokens puede tener menor cobertura de conocimiento general que modelos entrenados con presupuestos mucho mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rhine-AI/basil-1b
- Checkpoint TSD: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Blog: https://basil.rhinelab.ai
- Paper principal (basil): https://arxiv.org/abs/2612.37545
- Paper GDSD (RL post-entrenamiento): https://arxiv.org/abs/2605.29398
- Paper Temporal Self-Distillation (TSD): https://arxiv.org/abs/2609.15177
- Código de inferencia: https://github.com/Rhine-AI-Lab/basil
- Laboratorio: https://rhinelab.ai
