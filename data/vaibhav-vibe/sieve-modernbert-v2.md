# vaibhav-vibe/sieve-modernbert-v2

## Resumen

Sieve-ModernBERT-v2 es un modelo de clasificación de tokens (token classification) desarrollado por vaibhav-vibe que detecta a nivel de palabra relleno generado por IA ("AI slop") en corpus de preentrenamiento de LLM. En lugar de descartar artículos web completos cuando un párrafo contiene texto genérico de IA, el modelo puntúa cada palabra como `CLEAN` o `AI_SLOP`, permitiendo a los pipelines de preentrenamiento eliminar solo las palabras marcadas y conservar aproximadamente el 97 % de la escritura humana circundante.

El modelo está construido sobre `answerdotai/ModernBERT-base` (arquitectura encoder transformer moderna, 149,6 millones de parámetros) y se distribuye bajo licencia MIT. Su relevancia actual radica en el cuello de botella creciente de calidad de datos: la web está saturada de texto sintético y los filtros a nivel de documento tienen un coste masivo de texto humano válido (la comparativa del autor muestra un 40,73 % de texto bueno desperdiciado frente al 0,003 % de Sieve).

El modelo soporta únicamente inglés, incluye pesos en safetensors y ONNX (con una versión cuantizada que corre en el navegador), y dispone de una configuración de calibración con temperatura T = 1,0004 integrada en los pesos y un umbral recomendado de 0,60.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base_model: answerdotai/ModernBERT-base) |
| Parametros totales | 149.606.402 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX cuantizado (onnx/model_quantized.onnx); no se detallan otros esquemas |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |
| Tarea | Token classification (word-level): 0 = CLEAN, 1 = AI_SLOP |
| Umbral recomendado | 0.60 (guardado en sieve_calibration.json) |
| Calibracion | Temperatura T = 1.0004 integrada en model.safetensors |
| Metrica principal | F1, precision, recall a nivel de token |
| Tamano del repositorio | 0.8 GB |
| Datasets de entrenamiento | HuggingFaceFW/fineweb-edu, PleIAs/common_corpus |

## Arquitectura y entrenamiento

Sieve-ModernBERT-v2 es un ajuste fino de `ModernBERT-base` para clasificación de tokens a nivel de palabra. La cabeza de clasificación predice dos etiquetas (`CLEAN` y `AI_SLOP`) por token, y la temperatura de calibración se incorpora directamente en los pesos para que las probabilidades sean utilizables sin post-procesado.

El entrenamiento combina artículos humanos anteriores a 2023 de `FineWeb-Edu` y `Common Corpus` con fragmentos sintéticos generados por múltiples proveedores, además de controles negativos de escritura de IA factual y concisa etiquetados como `label = 0`. Esa estrategia de negativos explica que el modelo no penalice prosa de IA seca y factual: la evaluación propia del autor reporta un 100,00 % de retención en `clean_synthetic` y un 0 % de falsos positivos en resúmenes académicos de `liamdugan/raid` de Llama, Mistral y MPT, así como en humanos de WikiText-2. No se mencionan datos sobre número total de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Clasificación de tokens a nivel de palabra con dos etiquetas (`CLEAN` y `AI_SLOP`) y puntuación de confianza por token.
- Detección de relleno generado por IA insertado en artículos humanos más largos (el caso de uso central).
- Filtrado selectivo de palabras: permite preservar el texto humano circundante (~97 %) en lugar de descartar el documento completo.
- Compatibilidad con `transformers` mediante `pipeline("token-classification")` con `aggregation_strategy="simple"`.
- Inferencia en navegador mediante el modelo ONNX cuantizado incluido en el repositorio.
- Retención de escritura de IA factual y concisa (controles negativos `label = 0`).
- Evaluada frente a salida de varios modelos (gpt-4o-mini, deepseek-chat, claude-haiku-4-5).
- No soporta tool calling, agentes, visión ni audio.

## Casos de uso

- Limpieza de corpus de preentrenamiento: puntuar cada token de artículos web con el modelo y eliminar únicamente las palabras marcadas como `AI_SLOP`, conservando el 97 % del texto humano circundante; evita el coste de filtros a nivel de documento, que descartan un 40,73 % de texto bueno según el autor.
- Construcción de datasets de calidad para fine-tuning: aplicar el detector sobre snapshots de `FineWeb-Edu` o `Common Corpus` antes de mezclar y priorizar datos; es adecuado porque el modelo fue entrenado con esos mismos dominios.
- Auditoría de texto sospechoso en pipelines de datos: usar la puntuación por token como señal de trazabilidad para revisar manualmente los segmentos más marcados.
- Mezcla de datos sintéticos y humanos: distinguir qué porciones de un documento mixto son humanas y cuáles son generadas, para mantener mezclas controladas en el dataset de entrenamiento.
- Monitorización de pipelines generativos: integrar el detector como paso de validación en pipelines que generan texto y comprobar si la salida cae en patrones catalogados como relleno.
- Demo interactiva y prototipado: usar el `onnx/model_quantized.onnx` en el navegador para probar el detector sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 2,23 millones de tokens reservados:

| Detector | Precision (token) | Recall (token) | F1 (token) | Texto bueno desperdiciado | Velocidad (A40 BF16) |
|---|---|---|---|---|---|
| Sieve-ModernBERT-v2 (word level) | 99,93 % | 99,83 % | 99,88 % | 0,003 % | 103.465 tok/s |
| Filtro de documento ModernBERT emparejado | 8,81 % | 100,00 % | 16,20 % | 40,73 % | 103.879 tok/s |
| Lista de palabras clave (regex) | 79,98 % | 6,96 % | 12,80 % | 0,07 % | 373.214 tok/s |

Evaluaciones adicionales contra salida de distintos LLM y texto humano no visto:

| Rebanada de evaluacion | Resultado |
|---|---|
| OpenAI (gpt-4o-mini) slop detectado | 99,84 % |
| DeepSeek (deepseek-chat) slop detectado | 99,79 % |
| Claude (claude-haiku-4-5) slop detectado | 99,57 % |
| Escritura de IA factual y concisa mantenida (clean_synthetic) | 100,00 % |
| Falsos positivos en humanos no vistos de WikiText-2 | 0,000 % |
| Falsos positivos en resúmenes académicos humanos de RAID | 0,000 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo tiene 149,6 millones de parámetros, por lo que el peso en FP32 ocupa aproximadamente 0,6 GB y en BF16 unos 0,3 GB, además de la memoria de activaciones (esta estimación no procede de la model card).
- GPU recomendadas: el autor mide velocidad en una A40 con BF16 (103.465 tok/s); no se publican mediciones en otras GPU.
- Cabe en GPU de consumo: la información disponible no lo confirma explícitamente; el tamaño de pesos y la existencia de una variante ONNX cuantizada que corre en navegador sugieren que sí, pero no hay benchmark en tarjetas concretas.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, ONNX (variante cuantizada `onnx/model_quantized.onnx`), ejecución en navegador mediante Hugging Face Spaces.
- Latencia y throughput: 103.465 tokens por segundo en A40 BF16 (dato del autor). Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sieve-ModernBERT-v2 | 149,6 M | No disponible | F1 de token 99,88 %; 0,003 % de texto bueno desperdiciado | MIT | Hugging Face + ONNX + demo en navegador |
| Filtro de documento ModernBERT emparejado (mismo base) | No especificado | No disponible | F1 16,20 %; 40,73 % de texto bueno desperdiciado | No especificado | Comparativa interna del autor |
| Lista de palabras clave (regex) | No aplica | No aplica | F1 12,80 %; 0,07 % de texto bueno desperdiciado | No aplica | Referencia del autor |

No hay disponibles en la información proporcionada otros detectores externos de texto generado por IA comparables a nivel de palabra.

## Limitaciones y advertencias

- Diseñado para limpieza de corpus de preentrenamiento; no es un detector de ensayos estudiantiles ni de plagio (declarado explícitamente por el autor).
- Deliberadamente no marca como `AI_SLOP` prosa de IA seca y factual: el autor reporta 0 % de detección en resúmenes académicos de Llama, Mistral y MPT; no sirve como detector genérico de texto generado.
- Solo entrenado en prosa inglesa; el texto en otros idiomas y el código fuente no han sido evaluados.
- No hay datos publicados sobre sesgos demográficos o culturales del modelo.
- Riesgo de alucinación: no aplica de forma directa porque el modelo no genera texto, pero sí existe riesgo de falsos positivos en estilos humanos poco representados.
- La longitud máxima de contexto no está documentada en la información disponible, lo que complica dimensionar los fragmentos de entrada.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (`FineWeb-Edu` y `Common Corpus`) si se redistribuyen datos derivados.
- Las métricas provienen de la evaluación propia del autor y no de un benchmark independiente.
- El rendimiento de la versión cuantizada ONNX en navegador no está cuantificado frente a la versión BF16.

## Enlaces

- Hugging Face: https://huggingface.co/vaibhav-vibe/sieve-modernbert-v2
- Demo en navegador: https://vaibhav-vibe-sieve.static.hf.space
- Código y notebook: https://github.com/vaifai/Sieve
- Checkpoints de preentrenamiento (60M y 125M): https://huggingface.co/vaibhav-vibe/sieve-v2-experiments
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Common Corpus: https://huggingface.co/datasets/PleIAs/common_corpus
