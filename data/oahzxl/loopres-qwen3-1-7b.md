# oahzxl/LoopRes-Qwen3-1.7B

## Resumen

LoopRes-Qwen3-1.7B es un modelo de generación de texto desarrollado por el autor oahzxl (vinculado al NUS-HPC-AI-Lab) que aplica una arquitectura de transformer con bucles (looped transformer) sobre el modelo base Qwen/Qwen3-1.7B-Base. La innovación principal es que un bloque de capas del decodificador se ejecuta varias veces por token: una sección de preludio se ejecuta una sola vez, las capas centrales se repiten en bucle con residuales de atención por bloques, y una sección de coda lee el último paso. Este checkpoint ejecuta 3 pasos de bucle sobre las capas 7-21 en 2 bloques de 7 capas.

El modelo resuelve el problema de mejorar el razonamiento en modelos pequeños sin aumentar el número de parámetros: al reutilizar las mismas capas varias veces, incrementa la profundidad efectiva de cómputo manteniendo el tamaño del checkpoint en 1.721 millones de parámetros. Está afinado sobre las respuestas del modelo Qwen3-8B del dataset LoopRes-Qwen3-SFT, lo que le permite aproximar parte de la capacidad de razonamiento de un modelo mucho mayor.

Es relevante porque demuestra ganancias sustanciales en matemáticas y código frente al fine-tuning estándar del mismo modelo base: en AIME 2025 pasa de 13,8 a 26,9, y en MATH-500 de 73,8 a 82,2. Su licencia MIT y su tamaño contenido lo hacen atractivo para investigación y despliegue en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) sobre Qwen3-1.7B-Base; preludio + núcleo en bucle (capas 7-21, 2 bloques de 7, 3 pasos) + coda |
| Parámetros totales | 1.721.009.152 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 16k tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LoopRes-Qwen3-1.7B se construye sobre Qwen3-1.7B-Base aplicando un esquema de bucle en el que un bloque de capas del decodificador se ejecuta varios pasos por token. La estructura consta de un preludio que se ejecuta una sola vez, un núcleo de capas que se repite bajo residuales de atención por bloques, cuyas fuentes portan claves estáticas entrenadas y se leen mediante claves de bucle y de contenido aprendidas, y una coda que extrae la salida del último paso. En este checkpoint concreto se ejecutan 3 pasos de bucle sobre las capas 7-21 organizadas en 2 bloques de 7 capas, de modo que cada lectura alcanza los bloques del paso anterior.

El entrenamiento consistió en 12.000 pasos con secuencias de 16k tokens sobre las respuestas de Qwen3-8B del dataset LoopRes-Qwen3-SFT. El modelo de referencia SFT es el mismo Qwen3-1.7B-Base entrenado sobre los mismos datos con un solo paso, lo que permite aislar el efecto del bucle. No se especifica en la información disponible si hubo RLHF o DPO, ni la composición detallada del dataset.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activable mediante el parámetro enable_thinking de la plantilla de chat.
- Razonamiento matemático: resolución de problemas de competición (AIME, AMC, OlympiadBench, MATH-500).
- Generación de código: evaluado en HumanEval+ y MBPP+.
- Conversación multi-turno mediante plantilla de chat compatible con el formato de Qwen3.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de pensamiento permite cadenas de razonamiento largas (hasta 32.768 tokens nuevos).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: profundidad efectiva ampliada mediante bucles de capas; no se reportan visión ni audio.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está entrenado y evaluado en AIME, AMC y OlympiadBench, y su modo de pensamiento permite cadenas de razonamiento largas de hasta 32.768 tokens nuevos, adecuado para tutoría automatizada o generación de problemas resueltos.
- Generación de código asistida: con resultados de 75,5 en HumanEval+ y 79,4 en MBPP+, puede integrarse en asistentes de programación o pipelines de generación de tests donde se requiera un modelo pequeño desplegable en una sola GPU.
- Investigación en arquitecturas eficientes: sirve como referencia reproducible para estudiar el efecto del bucle de capas frente al fine-tuning estándar, ya que el checkpoint SFT equivalente está disponible para comparación directa.
- Prototipado de razonamiento en entornos con recursos limitados: sus 1.721 millones de parámetros permiten ejecutarlo en GPUs de consumo, útil para experimentar con modos de pensamiento sin infraestructura de datacenter.
- Evaluación comparativa de modelos pequeños: útil como baseline en estudios de escalado donde se compara un modelo de 1,7B con bucle frente a modelos densos de mayor tamaño.
- Generación de datos sintéticos de razonamiento: puede producir trazas de solución largas en matemáticas y código que sirvan para destilar o aumentar datasets de entrenamiento.
- Educación y documentación técnica: generación de explicaciones paso a paso en inglés sobre problemas cuantitativos, aprovechando la ventana de generación extendida.

## Benchmarks y rendimiento

Evaluado a 32.768 tokens nuevos, temperatura 0,6, top-p 0,95, top-k 20. Matemáticas mediante math_verify; HumanEval+ y MBPP+ pass@1 mediante EvalPlus. SFT es Qwen3-1.7B-Base entrenado sobre los mismos datos con un solo paso.

| Benchmark | Muestras | SFT | LoopRes |
|---|---|---|---|
| AIME 2025 | 16 | 13,8 | 26,9 |
| AIME 2026 | 16 | 10,8 | 21,7 |
| AMC 2023 | 16 | 46,7 | 61,3 |
| OlympiadBench | 1 | 43,6 | 53,0 |
| MATH-500 | 1 | 73,8 | 82,2 |
| HumanEval+ (base/plus) | 4 | 62,7 / 57,6 | 75,5 / 71,2 |
| MBPP+ (base/plus) | 2 | 64,4 / 55,4 | 79,4 / 67,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 3,5 GB solo para pesos, más caché KV y activaciones; el repositorio ocupa 6,9 GB, lo que sugiere pesos en precisión completa o múltiples formatos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 con contexto moderado; A100 o H100 para contextos de 32k tokens y mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con cuantización o contexto reducido.
- Opciones de despliegue: requiere el paquete `loopres` del repositorio NUS-HPC-AI-Lab/LoopRes, que registra el tipo de modelo `loopres` en transformers; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; el bucle de 3 pasos sobre las capas 7-21 incrementa el coste de cómputo respecto a un transformer estándar del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | HumanEval+ | Licencia |
|---|---|---|---|---|---|
| LoopRes-Qwen3-1.7B | 1,72B | no disponible (entreno 16k) | 82,2 | 71,2 | MIT |
| Qwen3-1.7B-Base + SFT (1 paso) | 1,72B | no disponible | 73,8 | 57,6 | MIT (derivado) |
| Qwen3-1.7B-Base | 1,72B | no disponible | no disponible | no disponible | Apache 2.0 |

La comparación directa con el SFT de un solo paso sobre los mismos datos muestra la ganancia atribuible al bucle: +8,4 puntos en MATH-500 y +13,6 en HumanEval+ plus. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación: no se reportan evaluaciones de veracidad ni de tasa de alucinación; como modelo pequeño afinado sobre respuestas de un modelo mayor, puede reproducir errores de su profesor.
- Contexto: la longitud máxima de contexto no se especifica; el entrenamiento usó secuencias de 16k tokens y las evaluaciones generan hasta 32.768 tokens nuevos, pero no se garantiza un contexto de entrada mayor.
- Dependencia de código: requiere instalar el paquete `loopres` desde el repositorio; sin él, transformers no reconoce el tipo de modelo y la carga falla.
- Coste computacional: el bucle de 3 pasos multiplica el cómputo por token respecto a un transformer equivalente, lo que reduce el throughput frente a modelos densos del mismo tamaño.
- Licencia: MIT permite uso comercial, pero al derivar de Qwen3-1.7B-Base conviene verificar las condiciones del modelo base.
- Producción: sin soporte documentado en servidores de inferencia estándar (vLLM, TGI), la integración en producción requiere trabajo adicional de empaquetado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oahzxl/LoopRes-Qwen3-1.7B
- Paper (arXiv): https://arxiv.org/abs/2611.31094
- Paper en Hugging Face: https://huggingface.co/papers/2611.31094
- Código: https://github.com/NUS-HPC-AI-Lab/LoopRes
- Dataset: https://huggingface.co/datasets/oahzxl/LoopRes-Qwen3-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
