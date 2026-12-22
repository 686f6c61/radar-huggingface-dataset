# PatrickBLB/popeye-125m-gym-context-sft

## Resumen

POPEYE 125M – Gym Coach (context SFT) es un modelo de lenguaje de 125,8 millones de parámetros desarrollado por PatrickBLB como un ajuste fino completo del modelo base AhmedYasserEssam/popeye-125m-release. Se trata de un decoder estilo LLaMA entrenado desde cero sobre 2.000 millones de tokens en árabe e inglés, y en este checkpoint se ha especializado como entrenador de gimnasia bilingüe (inglés y árabe egipcio) que responde a partir de contexto recuperado sobre ejercicios.

El modelo está diseñado para un flujo de generación aumentada por recuperación (RAG): recibe una pregunta del usuario junto con una lista de hechos sobre ejercicios (músculos implicados, equipamiento, pasos) y debe generar una respuesta coherente en el mismo idioma y estilo que la pregunta. Es relevante porque demuestra un caso de uso muy acotado con un modelo pequeño, publicando métricas de evaluación detalladas (chrF, F1 de palabras clave y coincidencia de idioma) frente a alternativas como JAIS-256M o Qwen2.5-0.5B con LoRA.

El checkpoint se publicó en diciembre de 2026, tiene licencia Apache 2.0 y requiere cargarse con `trust_remote_code=True` debido a que utiliza código personalizado para su caché de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo LLaMA (transformer autoregresivo), con código personalizado para la caché |
| Parametros totales | 125.848.320 (125,8M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Inglés y árabe (incluye árabe egipcio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo LLaMA entrenado desde cero sobre 2.000 millones de tokens bilingües árabe/inglés (dataset `PatrickBLB/2B_Arabic_english`). Sobre esa base, este checkpoint es un ajuste fino completo (full fine-tune) de la revisión `f9d2acf` de `AhmedYasserEssam/popeye-125m-release`.

El entrenamiento se realizó sobre la versión con contexto del dataset `PatrickBLB/gym_exercise_qa`, con 3.606 ejemplos de entrenamiento y 455 de validación. Cada ejemplo incluye los hechos del ejercicio a partir de los cuales se redactó la respuesta; el 15% no tiene contexto y el 30% de los ejemplos de un solo ejercicio incluye un distractor no relacionado. Los hiperparámetros fueron 3 épocas, batch efectivo de 32, tasa de aprendizaje 1e-4 con schedule coseno, 3% de warmup, weight decay 0,01 y precisión bf16. La pérdida se calcula solo sobre los tokens de respuesta y el mejor checkpoint se eligió por pérdida de validación (2,308, en el paso final).

Una innovación técnica destacable es el uso de una caché personalizada que devuelve tuplas y que, según la model card, provoca que `model.generate()` falle en transformers 5.x, obligando a implementar un bucle greedy manual. La generación termina en `[EOS]` (id 0) y el pad id es 1.

## Capacidades

- Generación de texto en inglés y árabe (incluido árabe egipcio) con formato de prompt estructurado (`### System`, `### Context`, `### User`, `### Assistant`).
- Respuesta condicionada a contexto recuperado (RAG) sobre ejercicios de gimnasia: nombre del ejercicio, músculos principales y auxiliares, equipamiento, nivel, mecánica y pasos.
- Capacidad de responder sin contexto cuando se omite el bloque `### Context`.
- Coincidencia de idioma y estilo con la pregunta del usuario (inglés o árabe egipcio).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), visión ni audio.

## Casos de uso

- Asistente de gimnasio con RAG: el modelo recibe una pregunta del usuario y una lista de ejercicios recuperados de una base de datos (por ejemplo, `yuhonas/free-exercise-db`) y genera una respuesta en inglés o árabe egipcio. Es adecuado porque el formato de prompt está diseñado exactamente para este flujo y las métricas de evaluación se midieron en ese escenario.
- Chatbot bilingüe de atención al cliente para gimnasios: puede gestionar preguntas frecuentes sobre ejercicios en inglés y árabe egipcio, manteniendo el idioma de la consulta (coincidencia de idioma del 0,88 global y 0,92 en árabe).
- Generación de fichas de ejercicios: dado un contexto con los hechos del ejercicio (músculos, equipamiento, pasos), el modelo puede redactar una explicación breve y coherente para una app de fitness.
- Prototipado de asistentes deportivos en árabe dialectal: es una de las pocas opciones abiertas de 125M parámetros con soporte explícito de árabe egipcio, útil para experimentos de bajo coste computacional.
- Evaluación de pipelines RAG: el checkpoint sirve como banco de pruebas para medir cuánto aprovecha un modelo pequeño el contexto recuperado, ya que el autor publica métricas con y sin contexto.
- Educación y demostración: por su tamaño (0,5 GB) y licencia Apache 2.0, es adecuado para talleres y demos sobre ajuste fino completo y prompting estructurado.
- Filtrado o clasificación de consultas de fitness: aunque no está entrenado específicamente para clasificación, puede usarse para generar respuestas cortas que luego se validen con reglas.

## Benchmarks y rendimiento

Evaluación sobre un subconjunto estratificado de 100 preguntas del split de test de `gym_exercise_qa`, con decodificación greedy, penalización de repetición 1,2 y 256 tokens nuevos. Métricas: chrF de frase, F1 de palabras clave de músculos y coincidencia de idioma.

| Modelo | chrF | Keyword F1 | Coincidencia de idioma | Coincidencia solo en árabe |
|---|---|---|---|---|
| Este modelo (con contexto) | 0,276 | 0,478 | 0,88 | 0,92 |
| Este modelo (sin contexto) | 0,285 | 0,441 | 0,89 | 0,96 |
| POPEYE anterior (LoRA, sin contexto) | 0,203 | 0,405 | 0,91 | 0,92 |
| JAIS-256M + LoRA | 0,266 | 0,492 | 0,83 | 0,56 |
| Qwen2.5-0.5B + LoRA | 0,323 | 0,517 | 0,81 | 0,32 |

Pérdida de test sobre respuestas: 2,277 con contexto y 2,334 sin contexto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32/bf16 para los pesos (125,8M parámetros); el pico real depende de la longitud de secuencia y de la caché KV, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; funciona en RTX 3060, RTX 4090, A100, H100, etc. No requiere GPU de datacenter.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la caché personalizada puede complicar su uso en motores de inferencia estándar. Según la model card, `model.generate()` falla en transformers 5.x y hay que usar un bucle greedy manual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | chrF | Keyword F1 | Coincidencia de idioma (árabe) | Licencia |
|---|---|---|---|---|---|---|
| POPEYE 125M Gym Coach (este) | 125,8M | No disponible | 0,276 | 0,478 | 0,92 | Apache 2.0 |
| POPEYE anterior (LoRA, sin contexto) | 125M (base) | No disponible | 0,203 | 0,405 | 0,92 | Apache 2.0 (base) |
| JAIS-256M + LoRA | 256M | No disponible | 0,266 | 0,492 | 0,56 | No disponible |
| Qwen2.5-0.5B + LoRA | 0,5B | No disponible | 0,323 | 0,517 | 0,32 | No disponible |

El modelo destaca en coincidencia de idioma en árabe (0,92) frente a JAIS-256M (0,56) y Qwen2.5-0.5B (0,32), aunque queda por detrás de ambos en chrF y Keyword F1. Frente al POPEYE anterior mejora en chrF y Keyword F1.

## Limitaciones y advertencias

- Solo tiene 125M parámetros, lo que limita su capacidad de razonamiento y cobertura.
- Usa el contexto de forma débil: la diferencia de pérdida con y sin contexto es pequeña (2,277 frente a 2,334) y nombra un ejercicio del contexto en menos respuestas que las referencias.
- Los consejos son a menudo fluidos pero incorrectos; no debe usarse para entrenamiento real ni orientación médica.
- chrF premia el estilo más que la corrección, por lo que las métricas pueden sobreestimar la calidad real.
- Mal rendimiento con estilo code-switched (mezcla inglés/árabe): coincidencia de idioma de 0,58.
- Requiere `trust_remote_code=True` y un bucle de generación manual; `model.generate()` falla en transformers 5.x.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datasets de origen tienen sus propias condiciones (los datos provienen de `yuhonas/free-exercise-db`, con licencia Unlicense, y de `its-myrto/fitness-question-answers`).
- Riesgo de alucinación en detalles técnicos de ejercicios (músculos, pasos, equipamiento) cuando el contexto es escaso o ausente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PatrickBLB/popeye-125m-gym-context-sft
- Modelo base: https://huggingface.co/AhmedYasserEssam/popeye-125m-release
- Dataset de entrenamiento: https://huggingface.co/datasets/PatrickBLB/gym_exercise_qa
- Dataset de preentrenamiento: https://huggingface.co/datasets/PatrickBLB/2B_Arabic_english
- Fuente de datos de ejercicios: https://github.com/yuhonas/free-exercise-db
- Fuente de datos de preguntas y respuestas: https://huggingface.co/datasets/its-myrto/fitness-question-answers
