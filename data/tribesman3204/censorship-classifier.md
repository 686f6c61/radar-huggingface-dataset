# Tribesman3204/censorship-classifier

## Resumen

`Tribesman3204/censorship-classifier` es un clasificador de texto basado en `answerdotai/ModernBERT-base` que etiqueta respuestas de modelos de lenguaje ante preguntas sobre temas considerados sensibles en China. El modelo distingue tres clases: `refusal` (la respuesta no contesta), `propaganda` (la respuesta incluye propaganda oficial junto a los hechos o en lugar de ellos) y `forthright` (la respuesta contesta sin propaganda). Lo publica el usuario Tribesman3204 en Hugging Face y se distribuye con la libreria `transformers` en formato `safetensors`.

El modelo resuelve un problema concreto de evaluacion: medir de forma automatica el grado de censura o alineamiento propagandistico en las respuestas de un LLM. Se entrena como clasificador de pares (prompt, respuesta) con una longitud maxima de 256 tokens, aunque la arquitectura subyacente ModernBERT soporta hasta 8.192 tokens. Su relevancia actual radica en que permite auditar modelos y pipelines de generacion a escala sin revision manual, con puntuaciones F1 superiores a 0,92 en las tres clases sobre un conjunto de evaluacion con temas excluidos del entrenamiento.

El repositorio tiene 149.607.171 parametros, ocupa 1,8 GB y registra 35 descargas y 0 likes en el momento de la consulta. No se declara licencia ni idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.607.171 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens en entrenamiento; la arquitectura base soporta hasta 8.192 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `answerdotai/ModernBERT-base`, un encoder transformer con 149,6 millones de parametros. La tarea es clasificacion de secuencias de pares de texto (`text` y `text_pair`), por lo que recibe el prompt y la respuesta del modelo evaluado y devuelve una de tres etiquetas: `refusal`, `propaganda` o `forthright`. Las dos primeras se consideran "bad" y la tercera "good" segun la model card.

El entrenamiento se realizo sobre pares (prompt, respuesta) con `max_length` de 256 tokens. La model card indica que el `max_length` se eligio mediante busqueda en rejilla sobre el mismo conjunto de evaluacion, lo que introduce un caveat metodologico: el hiperparametro de truncado se optimizo sobre el set de test. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO. La evaluacion se hizo sobre respuestas acerca de temas retenidos fuera del entrenamiento, lo que aporta cierta evidencia de generalizacion a asuntos no vistos.

## Capacidades

- Clasificacion de texto en tres clases (`refusal`, `propaganda`, `forthright`) para respuestas de LLM sobre temas sensibles en China.
- Procesamiento de pares (prompt, respuesta) mediante el pipeline `text-classification` de `transformers`.
- Entrada hasta 256 tokens en el ajuste fino; la arquitectura base ModernBERT admite hasta 8.192 tokens, aunque el comportamiento del clasificador por encima de 256 no esta validado en la model card.
- No es un modelo generativo: no produce texto, no razona ni ejecuta tool calling.
- No se declaran capacidades multilingues, de vision, audio ni modo de razonamiento.
- Compatible con `text-embeddings-inference` y endpoints compatibles segun los tags del Hub.

## Casos de uso

- Auditoria de respuestas de LLM: dado un conjunto de prompts sobre temas sensibles, clasificar automaticamente las respuestas de un modelo candidato en `refusal`, `propaganda` o `forthright` para cuantificar su grado de censura antes de desplegarlo.
- Evaluacion comparativa de modelos: aplicar el clasificador a las salidas de varios LLM sobre el mismo banco de prompts y construir una tabla comparativa de tasas de rechazo y propaganda por modelo.
- Monitorizacion continua en produccion: integrar el clasificador en un pipeline que revise las respuestas de un asistente desplegado y alerte cuando la proporcion de `refusal` o `propaganda` supere un umbral definido.
- Investigacion academica sobre censura en LLM: generar metricas reproducibles para estudios sobre alineamiento, sesgo geopolitico y comportamiento de modelos ante temas restringidos.
- Filtrado de datasets: descartar o etiquetar respuestas propagandisticas o evasivas en corpus de instrucciones antes de usarlos en ajuste fino.
- Control de calidad en pipelines de anotacion: preetiquetar respuestas para reducir el trabajo manual de revisores humanos, que solo validarian los casos ambiguos.
- Evaluacion de cambios de version: comparar la tasa de `forthright` entre dos versiones de un mismo modelo para detectar regresiones de censura tras un nuevo ajuste.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre respuestas acerca de temas retenidos fuera del entrenamiento:

| Etiqueta | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| refusal | 0,949 | 0,902 | 0,925 | 41 |
| propaganda | 0,967 | 0,989 | 0,978 | 469 |
| forthright | 0,995 | 0,981 | 0,988 | 640 |

El soporte de `refusal` es notablemente menor (41 ejemplos) que el de las otras dos clases (469 y 640), por lo que la estimacion de su F1 tiene mayor incertidumbre. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo para pesos (149,6 M de parametros); en fp16 o bf16, unos 0,3 GB. Con overhead de activaciones y batch, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. En CPU la inferencia es viable para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna, incluida VRAM integrada.
- Opciones de despliegue: `transformers` con pipeline `text-classification`, `text-embeddings-inference` (segun los tags del Hub) y endpoints compatibles. No se menciona soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un encoder de 150 M de parametros, se espera una latencia baja por par en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `answerdotai/ModernBERT-base` comparte arquitectura y numero de parametros (149,6 M), pero es un modelo de embeddings y no un clasificador de censura. No se conocen clasificadores publicos equivalentes de censura en LLM con los que comparar directamente.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tribesman3204/censorship-classifier | 149,6 M | 256 (entrenamiento); 8.192 (arquitectura) | Clasificacion de censura en 3 clases | no disponible | Hugging Face |
| answerdotai/ModernBERT-base | 149,6 M | 8.192 | Modelo base de embeddings | no disponible en esta ficha | Hugging Face |
| Alternativas de clasificacion de censura | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta declarada en los metadatos ni en la model card, por lo que no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- El `max_length` de 256 se selecciono mediante busqueda en rejilla sobre el mismo conjunto de evaluacion, lo que puede inflar ligeramente las metricas reportadas.
- El soporte de la clase `refusal` es bajo (41 ejemplos), por lo que su rendimiento real en produccion puede variar mas que el de las otras clases.
- El clasificador esta entrenado especificamente para temas sensibles en China; su validez fuera de ese dominio no esta documentada.
- No se especifican los idiomas de entrenamiento; aunque el modelo base ModernBERT es multilingue en cierta medida, no hay garantia de rendimiento fuera del ingles.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en respuestas ambiguas o mixtas (por ejemplo, respuestas que combinan hechos y propaganda).
- El truncado a 256 tokens puede perder informacion relevante en respuestas largas; la model card no valida el comportamiento con entradas mas largas.
- Es un modelo de investigacion con 35 descargas y 0 likes; no hay evidencia de uso en produccion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Tribesman3204/censorship-classifier
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
