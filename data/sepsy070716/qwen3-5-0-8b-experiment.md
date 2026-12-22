# sepsy070716/qwen3.5-0.8b-experiment

## Resumen

`sepsy070716/qwen3.5-0.8b-experiment` es un repositorio experimental de adaptadores LoRA sobre el modelo base Qwen3.5-0.8B, publicado por el usuario sepsy070716. No es un modelo entrenado de cero, sino una colección de 15+ adaptadores LoRA resultantes de un experimento de 25 etapas cuyo objetivo declarado era superar el rendimiento de Qwen3.5-2B en benchmarks estándar (GSM8K, ARC-Challenge, HellaSwag) partiendo de un modelo de 0.8B parámetros. Todo el trabajo se realizó en un entorno solo CPU (AMD EPYC, ~7.8 GB de RAM, sin GPU), lo que condiciona fuertemente el alcance y los resultados.

El resultado más destacado es que, mediante self-consistency con 31 muestras y votación por mayoría, el adaptador `student_claude19b_lora` alcanza un 64% en GSM8K sobre 100 problemas nuevos, frente al 63% del Qwen3.5-2B oficial. Sin embargo, el propio autor reconoce que esta diferencia de 1 problema está dentro del ruido estadístico (±5 pp con n=100), depende de la regla de desempate, y supone un coste de inferencia ~20.5x superior (unos 367 segundos por problema). En el promedio de los tres benchmarks, el modelo pierde claramente frente al 2B (41.8% vs 53.7%).

La relevancia de este repositorio es metodológica más que práctica: documenta de forma transparente 25 etapas con pre-registro, resultados negativos incluidos, y proporciona adaptadores y código reproducibles. Es un caso de estudio sobre los límites de la destilación y el test-time compute en modelos pequeños, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B); adaptadores LoRA sobre el modelo base |
| Parametros totales | ~0.8B (modelo base Qwen3.5-0.8B); parámetros LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; el base soporta las cuantizaciones de Qwen3.5-0.8B) |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA: `adapter.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-0.8B, un transformer decoder-only de ~0.8B parámetros. Sobre él se aplican adaptadores LoRA entrenados en distintas etapas del experimento. El entrenamiento se realizó íntegramente en CPU, con técnicas de destilación (teacher-student) desde Qwen3.5-2B y desde un "teacher" denominado Muse, sobre datos derivados de GSM8K, ARC-Challenge y HellaSwag, además de conjuntos sintéticos de problemas matemáticos y tareas de terminal.

Las innovaciones técnicas del experimento incluyen: edición de columnas MLP (etapas 2-3, sin efecto), interpolación de pesos base (etapa 4, sin efecto), destilación SFT con LoRA (etapa 5, que elevó la tasa de terminación del 20% al 100%), cirugía estructural con 9 variantes (etapas 9-10), reestructuración con bucles/MoE/scratchpad/verificador (etapa 11, derrota 12/24 vs 16/24), self-consistency con k=5, 15 y 31 muestras (etapas 21-23), y un piloto de entrenamiento específico para preguntas de opción múltiple (etapas 24-25). El código de reproducción del self-consistency está en `code/stage21.py` a `code/stage23.py` (temperatura 0.8, top_p 0.95, selección de la respuesta más frecuente).

## Capacidades

- Generación de texto y razonamiento matemático (GSM8K) mediante el adaptador `student_claude19b_lora`.
- Razonamiento de opción múltiple (ARC-Challenge, HellaSwag) mediante el adaptador `student_mc24_lora`.
- Self-consistency: muestreo múltiple con votación por mayoría (k=5, 15, 31) para mejorar la precisión a costa de mayor coste de inferencia.
- Destilación de soluciones de un modelo teacher (Qwen3.5-2B o Muse) para mejorar la tasa de terminación de respuestas.
- Capacidades multilingües limitadas a inglés y coreano según los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación sobre límites de modelos pequeños: el repositorio sirve como caso de estudio reproducible para analizar cuánto se puede mejorar un modelo de 0.8B con LoRA, destilación y test-time compute, con 25 etapas documentadas y resultados negativos incluidos.
- Experimentos de destilación teacher-student: los adaptadores y el código de las etapas 5, 14 y 18 permiten reproducir y comparar estrategias de destilación desde un modelo 2B o desde un teacher externo (Muse) sobre un modelo base pequeño.
- Evaluación de self-consistency en entornos con recursos limitados: el código de las etapas 21-23 permite medir el trade-off entre precisión y coste de inferencia (hasta 31 muestras por problema, ~367 s por problema en CPU) en máquinas sin GPU.
- Benchmarking metodológico con pre-registro: los documentos de `reports/` (PREREGISTRATION, REPORT) son un ejemplo de protocolo experimental transparente aplicable a estudios de ablación en IA open source.
- Docencia y formación en fine-tuning con LoRA: el repositorio incluye adaptadores con y sin `adapter_config.json`, checkpoints intermedios y scripts por etapa, útil para demostrar el flujo completo de entrenamiento y evaluación en CPU.
- Análisis de fallos y generalización: los resultados de las etapas 24-25 (caída de 105.0 a 82.5 al pasar de problemas reutilizados a nuevos) sirven para estudiar overfitting y generalización en benchmarks de opción múltiple.

## Benchmarks y rendimiento

Resultados reportados por el autor (entorno CPU, n=100 problemas nuevos salvo indicación):

| Benchmark / metrica | Qwen3.5-0.8B + adaptador | Qwen3.5-2B oficial | Notas |
|---|---|---|---|
| GSM8K greedy (student_claude19b_lora) | 49% | 63% | Nuevos problemas |
| GSM8K self-consistency k=31 | 64% | 63% | Depende de regla de desempate; 60-61% con otra regla; ruido ±5 pp |
| GSM8K self-consistency k=15 | 63% | 63% | Empate |
| GSM8K self-consistency k=5 | 57% | 63% | |
| ARC-Challenge | 42.0 | No disponible | Etapa 12 |
| HellaSwag | 51.5 | No disponible | Etapa 12 |
| Promedio (GSM/ARC/Hella) | 41.8 | 53.7 | Derrota clara |
| MC piloto (reutilizados) | 105.0 (suma) | No disponible | Etapa 24 |
| MC piloto (nuevos) | 82.5 (suma) | 98.5 (suma) | Etapa 25, verificación fallida |
| Destilacion 2B (295 problemas) | GSM 46%, promedio 44.7 | No disponible | Etapa 14 |
| Destilacion Muse (295 problemas) | GSM 48%, promedio 45.5 | No disponible | Etapa 18, mejor single |
| Ensemble de 5 adaptadores | 59% (mayoria) vs 49% single | 63% | Etapa 20 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0.8B en bfloat16 ocupa aproximadamente 1.6 GB de pesos; con cuantización de 4 bits podría bajar a ~0.5-0.8 GB. Los adaptadores LoRA añaden una fracción mínima. No se proporcionan cifras oficiales en la información disponible.
- GPU recomendadas: cualquier GPU consumer con ≥4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para el modelo base; el experimento se realizó sin GPU, en CPU (AMD EPYC, ~7.8 GB RAM).
- Cabe en GPU consumer: sí, con margen amplio, incluso en GPUs de gama de entrada.
- Opciones de despliegue: el autor documenta uso con `transformers` + `peft` (`PeftModel.from_pretrained`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: en el entorno CPU del autor, el self-consistency con k=31 tarda ~367 segundos por problema, aproximadamente 20.5x el coste del Qwen3.5-2B oficial. No hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Promedio 3 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen3.5-0.8b-experiment (este) | ~0.8B + LoRA | No disponible | 64% (k=31) / 49% (greedy) | 41.8 | Apache-2.0 | Hugging Face |
| Qwen3.5-2B oficial | 2B | No disponible | 63% | 53.7 | Apache-2.0 (segun base) | Hugging Face |
| Qwen3.5-0.8B base | ~0.8B | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |

El repositorio no incluye comparativas con otros modelos de tamaño similar (p. ej. Llama 3.2 1B, Gemma 2 2B) en la información disponible.

## Limitaciones y advertencias

- El resultado de 64% en GSM8K depende de la regla de desempate en la votación por mayoría; con otra regla baja a 60-61%, y con n=100 el margen de error es ±5 pp, por lo que no constituye una victoria estadísticamente significativa.
- El coste de inferencia es ~20.5x superior al del Qwen3.5-2B oficial (367 s por problema en CPU con k=31), lo que hace inviable su uso en producción con self-consistency.
- En el promedio de los tres benchmarks (GSM8K, ARC-Challenge, HellaSwag) pierde claramente frente al 2B: 41.8 vs 53.7.
- El piloto de opción múltiple no generaliza: cae de 105.0 en problemas reutilizados a 82.5 en problemas nuevos, por debajo del 2B (98.5).
- Riesgo de alucinación no cuantificado en la información disponible; el autor documenta que la destilación mejora la tasa de terminación pero no garantiza la corrección de las respuestas.
- Idiomas limitados a inglés y coreano; no hay evaluación en castellano ni en otros idiomas.
- Algunos adaptadores iniciales pueden carecer de `adapter_config.json`, lo que dificulta su carga directa.
- Los datos de entrenamiento incluyen derivados de los splits de train de GSM8K, ARC-Challenge y HellaSwag; es necesario verificar las licencias de cada dataset para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no ha sido validado por la comunidad.
- No se documenta soporte de tool calling, agentes ni modo de pensamiento; no es apto para pipelines de agentes sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/sepsy070716/qwen3.5-0.8b-experiment
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de datos GSM8K: no disponible en la información proporcionada
- Repositorio de datos ARC-Challenge: no disponible en la información proporcionada
- Repositorio de datos HellaSwag: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
