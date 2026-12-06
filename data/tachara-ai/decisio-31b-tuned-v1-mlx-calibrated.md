# tachara-ai/Decisio-31b-tuned-v1-mlx-calibrated

## Resumen

Decisio-31b-tuned-v1-mlx-calibrated es un modelo derivado de google/gemma-4-31B-it, desarrollado por tachara-ai, que ha sido ajustado mediante un adaptador LoRA fusionado en los pesos para servir como motor de decisión probabilística. No es un modelo generativo en el sentido habitual: en lugar de producir texto, el modelo responde a preguntas cerradas (sí/no, elección entre hasta 255 opciones, o una puntuación en una escala definida) devolviendo una probabilidad para cada opción en un único pase forward, sin generar tokens que parsear.

El modelo está pensado para integrarse con decisio, el servidor open source del mismo autor que convierte un texto (o una imagen) y un conjunto de preguntas tipadas en probabilidades accionables. Esta variante concreta es la versión calibrada en formato MLX de 6 bits (24,9 GB), diseñada para ejecutarse en un Mac con Apple Silicon y 64 GB de memoria unificada. Incluye soporte de imágenes mediante un complemento de visión de 1,15 GB.

Su relevancia radica en que ofrece una precisión superior a la del modelo base y a la de la variante más pequeña Decisio v3 (12B), especialmente en preguntas formuladas en idiomas distintos del inglés (71,3% frente a 63,1% del base y 66,4% de v3), y en que sus probabilidades están calibradas: la confianza declarada se desvía de la frecuencia real de acierto en solo 1,9 puntos de media. Con 30.697.345.280 parámetros totales, la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) con adaptador LoRA fusionado; cabecera de decisión probabilística |
| Parámetros totales | 30.697.345.280 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (probado hasta 32.000 tokens en consumo de memoria) |
| Tipos de cuantización | MLX 6 bits (24,9 GB); pesos bf16 de referencia para validación |
| Idiomas soportados | no disponible (evaluado explícitamente en idiomas distintos del inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 6 bits) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer de 31B parámetros, sobre el que se aplicó un ajuste fino mediante un adaptador LoRA que posteriormente se fusionó en los pesos. La innovación principal no está en la arquitectura del backbone, sino en la tarea para la que se ha ajustado: en lugar de generar texto, el modelo produce una distribución de probabilidad sobre las opciones de una pregunta tipada (noul para sí/no, choice para elección múltiple, score para escala) en un solo pase forward. El modelo base incluye capacidades de visión que se aprovechan con el complemento de visión de Gemma (1,15 GB) y la opción `--images on`.

El ajuste se realizó con preguntas mantenidas fuera de entrenamiento para la evaluación. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí indica que el conjunto mixto de 800 preguntas y el conjunto de verificación de 1.178 preguntas se usaron también para seleccionar el checkpoint, mientras que las 4.848 preguntas en otros idiomas no se emplearon en esa selección. La calibración es explícita: en esas 4.848 preguntas la confianza declarada se desvía de la tasa de acierto real en 1,9 puntos de media. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Respuesta a preguntas cerradas de tipo sí/no (`noul`), devolviendo la probabilidad de "sí".
- Elección entre hasta 255 opciones (`choice`), con distribución de probabilidad completa sobre cada criterio.
- Puntuación en una escala definida por el usuario (`score`), devolviendo el nivel esperado y su distribución.
- Múltiples preguntas por petición en un único pase forward.
- Procesamiento de imágenes con `--images on`: un placeholder en el estado representa la imagen enviada en `assets`.
- No genera texto: la salida es siempre probabilística y no requiere parseo.
- Capacidades multilingües evaluadas explícitamente (conjunto de 4.848 preguntas en idiomas distintos del inglés).
- Integración con el servidor decisio mediante API HTTP (`/v1/systemone`).
- Soporte de calibración de confianza (variante "calibrated").

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica urgencia (sí/no), categoría (elección entre billing, access, bug, other) y severidad (escala) en una sola petición, devolviendo probabilidades que permiten enrutar automáticamente y priorizar según confianza.
- Moderación de contenido con umbral configurable: usar la probabilidad de "sí" en preguntas de política para decidir con un umbral calibrado, aprovechando que la confianza declarada se ajusta a la tasa real de acierto.
- Enrutamiento de correo o mensajes: elección entre departamentos o colas con distribución de probabilidad, útil cuando la opción más probable no supera un umbral y conviene derivar a revisión humana.
- Análisis de imágenes en flujos de inspección: con `--images on`, responder preguntas cerradas sobre una foto (por ejemplo, "¿el cielo está despejado?") con probabilidad asociada, validado al 90,3% en 257 preguntas de imagen.
- Extracción de señales para pipelines de decisión: generar probabilidades que alimenten reglas de negocio o modelos de scoring posteriores, sin necesidad de parsear texto libre.
- Evaluación de riesgo en documentos largos: aprovechar la ventana de contexto (probada hasta 32.000 tokens con 38,7 GB de memoria) para responder preguntas sobre textos extensos en un solo pase.
- Clasificación multilingüe: aplicar el modelo a textos en idiomas distintos del inglés, donde supera al base (71,3% frente a 63,1%) y a Decisio v3 (66,4%).

## Benchmarks y rendimiento

| Conjunto de preguntas (held-out) | Gemma 4 31B | Decisio v3 (12B) | Este modelo |
|---|---:|---:|---:|
| Conjunto mixto, 800, tal como se sirve | no medido así | 81,5% | 84,8% |
| Otros idiomas, 4.848 | 63,1% | 66,4% | 71,3% |
| Fuera de la distribución de entrenamiento, 1.178 | 88,5% | 83,9% | 88,8% |

Lectura directa sin calculadora sobre las mismas 800 preguntas (pesos bf16): el base acierta el 70,0% y este modelo el 83,1%. En preguntas de imagen (257), este modelo obtiene 90,3% frente a 90,7% de los pesos bf16, con la misma respuesta principal en el 99,6% de los casos. Con `--images on`, las respuestas a preguntas de texto son idénticas a sin la opción (82,3% en 300 preguntas, misma respuesta principal en el 98,7%). Calibración: desviación media de 1,9 puntos entre confianza declarada y tasa de acierto en las 4.848 preguntas en otros idiomas.

Rendimiento en un Mac M5 Pro con 64 GB: una pregunta corta tarda una mediana de 0,49 s (0,63 s con imágenes). Memoria en uso: 26,8 GB tras cargar, 32 GB con un texto de 1.300 tokens, 35 GB a 8.000 tokens y 38,7 GB a 32.000 tokens (con imágenes, 36,5 GB a 16.000 tokens).

## Requisitos de hardware

- VRAM/memoria: 26,8 GB tras la carga; hasta 38,7 GB con textos de 32.000 tokens. Requiere un Mac con Apple Silicon y 64 GB de memoria unificada como mínimo; no se soportan máquinas con menos de 64 GB.
- GPU recomendadas: Apple Silicon (M5 Pro con 64 GB validado en la model card). No se documentan requisitos para GPU NVIDIA en la información disponible.
- ¿Cabe en GPU de consumo? No aplica en el sentido habitual: el formato es MLX para Apple Silicon; no se indica compatibilidad con GPUs de consumo NVIDIA.
- Despliegue: servidor decisio con backend MLX (`python -m decisio.serve.vllm_engine --backend mlx`), versión 0.61.0 o posterior. El primer arranque descarga los pesos, el complemento de visión de Gemma (1,15 GB) y el tagger de la calculadora.
- Latencia y throughput: mediana de 0,49 s por pregunta corta (0,63 s con imágenes) en M5 Pro; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (otros idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-31b-tuned-v1-mlx-calibrated | 30.697.345.280 | no disponible | 71,3% | apache-2.0 | Hugging Face (MLX 6 bits) |
| Decisio v3 (12B) | 12B (aprox.) | no disponible | 66,4% | no disponible | Hugging Face (MLX calibrado) |
| Gemma 4 31B (base) | 31B (aprox.) | no disponible | 63,1% | no disponible | Hugging Face (google/gemma-4-31B-it) |

Decisio v3 (12B) requiere 9 GB de memoria y es la opción cuando priman memoria, precio o velocidad; este modelo aporta unos 3 puntos de precisión a cambio de un consumo mucho mayor. El modelo base Gemma 4 31B queda por debajo en la tarea de decisión, lo que refleja el efecto del ajuste LoRA.

## Limitaciones y advertencias

- El modelo no genera texto: solo responde a preguntas cerradas tipadas; no sirve para generación libre, código ni razonamiento abierto.
- Requiere un Mac con Apple Silicon y al menos 64 GB de memoria; no se documenta soporte para otras plataformas o GPUs.
- El consumo de memoria crece con la longitud del texto (38,7 GB a 32.000 tokens); conviene cerrar programas que consuman mucha memoria antes de arrancarlo.
- Riesgo de alucinación presente en la medida en que las probabilidades pueden ser altas para respuestas incorrectas; la calibración reduce pero no elimina este riesgo.
- La evaluación en otros idiomas muestra un 71,3% de acierto, lo que implica un 28,7% de respuestas principales incorrectas en ese conjunto.
- El conjunto mixto de 800 preguntas y el de 1.178 se usaron para seleccionar el checkpoint, por lo que sus cifras pueden estar optimistas; las preguntas en otros idiomas no se usaron para esa selección.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Gemma 4 31B, no detallada en la información disponible.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que limita la evaluación de riesgos.
- La versión MLX 6 bits puede diferir ligeramente de los pesos bf16 en los últimos dígitos de las probabilidades.

## Enlaces

- Hugging Face: https://huggingface.co/tachara-ai/Decisio-31b-tuned-v1-mlx-calibrated
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Decisio v3 (12B): https://huggingface.co/tachara-ai/Decisio-12b-tuned-v3-mlx-calibrated
- Repositorio decisio: https://github.com/aminry/decisio
