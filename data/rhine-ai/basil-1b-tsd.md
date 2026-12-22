# Rhine-AI/basil-1b-tsd

## Resumen

Basil-1B-TSD es un checkpoint de un modelo de lenguaje de difusión de 1.000 millones de parámetros especializado en matemáticas y código, desarrollado por Rhine AI Lab en la Universidad de Basilea. Se trata de un ajuste fino de Basil-1B entrenado con Temporal Self-Distillation (TSD), una técnica del propio laboratorio para acelerar la decodificación paralela en modelos de difusión. El modelo se entrenó desde cero sobre aproximadamente 89.000 millones de tokens en unas 1.900 horas de GPU, sin pesos preentrenados en su linaje.

La arquitectura es un transformer con profundidad en bucle (looped transformer): un preludio de 2 bloques, un núcleo de 5 bloques reutilizado hasta 4 veces y una coda de 7 bloques, lo que da 29 bloques por pasada hacia delante con 1B de parámetros. Emplea difusión por bloques con estado uniforme y tamaño de bloque 32: cada bloque parte de tokens aleatorios y se refina en paralelo, mientras los bloques anteriores permanecen fijos y se cachean. El checkpoint TSD es el punto de máxima precisión y velocidad: alcanza 50,93 % de media en BF16 a 903 tok/s y hasta 1.459 tok/s en FP8 sobre una H200.

Su relevancia actual radica en que iguala en GSM8K, MATH-500, MBPP y HumanEval a Gemma-3-1B y LLaDA-8B habiendo usado al menos 22 veces menos tokens de entrenamiento, y es más rápido que cualquier otro modelo de difusión medido por el equipo. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad en bucle y difusión por bloques con estado uniforme (block-diffusion, uniform-state diffusion) |
| Parametros totales | 1.000.251.680 (1B) |
| Parametros activos | No aplica (no es MoE); el núcleo de 5 bloques se reutiliza hasta 4 veces, con 29 bloques ejecutados por pasada |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de código usa `max_seq=4864`) |
| Tipos de cuantizacion | BF16 y FP8 estático por tensor (`float8_e4m3fn`, con `lm_head` en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Basil-1B es un modelo de difusión para texto con arquitectura de transformer en bucle. La red se organiza en un preludio de 2 bloques, un núcleo de 5 bloques que se reutiliza hasta 4 veces y una coda de 7 bloques, sumando 29 bloques ejecutados por pasada hacia delante con un total de 1B de parámetros. La generación utiliza difusión por bloques con estado uniforme y tamaño de bloque 32: cada bloque se inicializa con tokens aleatorios y se refina de forma paralela, mientras los bloques ya comprometidos se mantienen fijos y se almacenan en caché. El modelo base se entrenó desde cero sobre unos 89.000 millones de tokens en aproximadamente 1.900 horas de GPU, sin pesos preentrenados.

El postentrenamiento combinó RL con GDSD (arXiv:2605.29398) y, para este checkpoint, Temporal Self-Distillation (TSD, arXiv:2609.15177). TSD aplica destilación temporal por bloques: la distribución top-K del profesor en el momento de compromiso de cada bloque se destila en los pasos de denoising anteriores mediante JSD top-K con α=0,5 más un ancla de reverse-KL congelada por semilla emparejada, sobre rollouts verificados de matemáticas, código y STEM. Esto agudiza la confianza en los pasos tempranos y eleva la aceptación paralela entre un 11 % y un 17 %, permitiendo comprometer más tokens por pasada a cambio de aproximadamente 1 punto de precisión frente a `basil-1b` en FP8.

## Capacidades

- Generación de texto con razonamiento en modo *think* (el modelo razona dentro de etiquetas think antes de responder) y modo *no-think* (el turno del asistente se prellena con un bloque think vacío).
- Razonamiento matemático: resolución de problemas de competición y aritmética (GSM8K, MATH-500).
- Generación de código: síntesis de funciones y resolución de problemas de programación (MBPP, HumanEval).
- Razonamiento de múltiples pasos en dominios STEM.
- Decodificación paralela por bloques con distintos modos de operación: `prefix_eb`, `gated_of` y `self_of`, que intercambian precisión por velocidad.
- Capacidad multilingüe: no disponible; el modelo solo declara inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Resolución de problemas matemáticos en producción educativa: el modelo puede resolver ecuaciones y problemas de competición (73,5 % en GSM8K y 46,2 % en MATH-500 en modo `prefix_eb`) para generar explicaciones paso a paso en plataformas de tutoría.
- Generación de código en pipelines de desarrollo: con 47,0 % en HumanEval y 37,0 % en MBPP, es adecuado para autocompletar funciones, generar tests unitarios o resolver problemas de programación en entornos con latencia estricta.
- Evaluación de razonamiento STEM a bajo coste: su entrenamiento con 22 veces menos tokens que modelos comparables lo hace útil como banco de pruebas para investigar decodificación paralela y métodos de destilación en modelos de difusión.
- Servicio de inferencia de alta velocidad: en FP8 con modo `self_of` alcanza 1.459 tok/s en una H200, lo que permite atender cargas de generación masiva con un solo acelerador.
- Investigación en modelos de difusión para lenguaje: los distintos puntos operativos (`prefix_eb`, `gated_of`, `self_of`) permiten estudiar el compromiso entre precisión y velocidad de decodificación en un modelo reproducible.
- Despliegue en GPU de consumo: en BF16 funciona en cualquier GPU CUDA moderna, lo que facilita prototipado local de aplicaciones de matemáticas y código sin infraestructura de datacenter.
- Integración en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificación sin restricciones de copyleft.

## Benchmarks y rendimiento

Evaluación zero-shot sobre splits completos de test (GSM8K con 1.319 preguntas, MATH-500 con 500 a 4k, MBPP con 500, HumanEval con 164; 2.483 preguntas en total), en una H200 con batch size 1. FP8 es `float8_e4m3fn` estático por tensor con `lm_head` en BF16.

| Punto operativo | `--mode` | `--precision` | GSM8K | MATH-500 | MBPP | HumanEval | Media | tok/s |
|---|---|---|---|---|---|---|---|---|
| Prefix-EB (máxima precisión) | `prefix_eb` | bf16 | 73,5 % | 46,2 % | 37,0 % | 47,0 % | 50,93 % | 903 |
| Gated-OF + free | `gated_of` | fp8 | 70,8 % | 45,2 % | 34,2 % | 44,5 % | 48,68 % | 1.318 |
| Order-free (máxima velocidad) | `self_of` | fp8 | 70,1 % | 41,2 % | 35,0 % | 42,1 % | 47,10 % | 1.459 |

El checkpoint base `basil-1b` reproduce los puntos lossless y equilibrado recomendado: BF16/FP8 sin pérdida (49,97 % a 749 tok/s), `gated_of_nofree` (49,78 % a 1.111 tok/s) y FP8 `gated_of` (49,71 % a 1.185 tok/s). El autor afirma que Basil-1B es más rápido que cualquier otro modelo de difusión medido y que iguala a Gemma-3-1B y LLaDA-8B en precisión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1.000 millones de parámetros, en BF16 el peso ocupa aproximadamente 2 GB y en FP8 aproximadamente 1 GB, más memoria para caché de bloques y estados intermedios.
- GPU recomendadas: H200 para los puntos de rendimiento publicados (1.459 tok/s en FP8). En BF16 funciona en cualquier GPU CUDA moderna.
- FP8 requiere arquitectura Hopper o Blackwell (SM90+).
- GPU de consumo: en BF16 cabe en cualquier GPU CUDA moderna con suficiente VRAM; no se especifica el mínimo exacto.
- Opciones de despliegue: repositorio propio `Rhine-AI-Lab/basil` con `basil-infer` (CLI) y la librería Python `basil_infer` (`SigmaFastBlockEngine`, `generate`, `load_basil_checkpoint`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 903 tok/s en BF16 (`prefix_eb`), 1.318 tok/s en FP8 (`gated_of`) y 1.459 tok/s en FP8 (`self_of`), todos con batch size 1 en una H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basil-1B-TSD | 1B | No disponible | 50,93 % media (GSM8K/MATH-500/MBPP/HumanEval), 903–1.459 tok/s | Apache 2.0 | Hugging Face |
| Gemma-3-1B | 1B | No disponible | El autor indica precisión comparable en los cuatro benchmarks | No disponible | No disponible |
| LLaDA-8B | 8B | No disponible | El autor indica precisión comparable en los cuatro benchmarks | No disponible | No disponible |
| Basil-1B (base) | 1B | No disponible | 49,97 % media (lossless), 749–1.185 tok/s | Apache 2.0 | Hugging Face |

El autor destaca que Basil-1B iguala a Gemma-3-1B y LLaDA-8B en GSM8K, MATH-500, MBPP y HumanEval con al menos 22 veces menos tokens de entrenamiento, y que es más rápido que cualquier otro modelo de difusión medido. No se proporcionan tablas comparativas detalladas con cifras de los modelos alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo de razonamiento matemático y código de 1B, es esperable que cometa errores en problemas complejos (precisión media de 50,93 % en los benchmarks evaluados).
- Limitaciones de idioma: el modelo solo declara inglés; no hay soporte multilingüe documentado.
- Limitaciones de contexto: la longitud de contexto no está especificada; el ejemplo de código configura `max_seq=4864`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- FP8 requiere hardware Hopper o Blackwell (SM90+); en GPU anteriores solo está disponible BF16.
- El modo FP8 pierde aproximadamente 1 punto de precisión frente a `basil-1b` en el mismo punto operativo.
- El modelo está especializado en matemáticas y código; su rendimiento en tareas generales de lenguaje no está documentado.
- La inferencia se realiza con código propio del laboratorio (`basil_infer`); no hay soporte documentado en frameworks estándar de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Checkpoint base: https://huggingface.co/Rhine-AI/basil-1b
- Blog: https://basil.rhinelab.ai
- Código de inferencia: https://github.com/Rhine-AI-Lab/basil
- Laboratorio: https://rhinelab.ai
- Paper TSD: https://arxiv.org/abs/2609.15177
- Paper GDSD: https://arxiv.org/abs/2605.29398
