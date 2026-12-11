# NeuralNotwerk/d1-2B-Radiance

## Resumen

d1-2B-Radiance es un paquete de pesos del modelo de decisión LiquidAI/d1-2B, redistribuido por NeuralNotwerk para su uso con Radiance, un motor de inferencia orientado a GPUs AMD RDNA4 (gfx1201). El modelo original, desarrollado por Liquid AI, no es un generador de texto al uso: lee un estado (un texto, un JSON, un log) y responde preguntas tipadas devolviendo probabilidades calibradas, lo que lo encuadra en la categoría de modelos de decisión o "system one".

El repositorio incluye dos variantes del tronco del modelo: una en BF16 (3,56 GB) y otra cuantizada a int8 W8A8 con esquema IQ8R y transformada FWHT de 128 puntos (2,11 GB), manteniendo en BF16 la compuerta de atención, las normas y el embedding. Solo se sirven estados de texto: la torre de visión no está incluida.

Su relevancia es doble. Por un lado, demuestra el despliegue de un modelo de decisión calibrado sobre hardware AMD consumer y profesional mediante un motor específico. Por otro, documenta con detalle el coste de la cuantización int8 en un modelo cuya salida es una distribución de probabilidad, midiendo desplazamientos de probabilidad y cambios de respuesta cerca del umbral de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decisión basado en LiquidAI/d1-2B (arquitectura Liquid, con capas de atención completa, ventana deslizante y convolucionales); no disponible el detalle exacto de capas |
| Parametros totales | 2B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; el motor empaqueta el estado y hasta 16 preguntas en una sola secuencia |
| Tipos de cuantizacion | BF16 y int8 W8A8 (IQ8R, fwht128) con atención, normas y embedding en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia "other", con umbral de uso comercial) |
| Formato de pesos | `.rad` (formato propietario del motor Radiance); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B es un modelo de decisión construido sobre la familia Liquid (etiquetada como lfm3 en los tags). En lugar de generar tokens, procesa un estado y un conjunto de preguntas tipadas y emite probabilidades calibradas mediante cabezas especializadas: `noul` (sí/no/no sé), `choice` (incluida selección múltiple), `score` (escala ordinal), `number` con rango (estimaciones) y lecturas de span con cabeza de punteros. La calibración se aplica mediante temperaturas y tablas definidas en un fichero `calibration.json` del release original.

En este paquete, el motor Radiance ejecuta la atención de conjunto del modelo en sus capas de atención completa: el estado y hasta 16 preguntas se empaquetan en una única secuencia y se leen en una sola pasada, de modo que el estado ve toda la fila y cada pregunta ve el estado más sí misma. Las capas de ventana deslizante y convolucionales permanecen causales, igual que en el release original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión sobre estados de texto: preguntas de tipo `noul` (sí/no/no sé) con probabilidad calibrada.
- Selección entre opciones (`choice`), incluida la selección múltiple con umbral a 0,5.
- Puntuación ordinal (`score`) con entre 3 y 10 niveles.
- Estimaciones numéricas con rango e intervalo opcional (`number` con `range` y `step`).
- Procesamiento de estados heterogéneos: JSON, logs, texto con tokens especiales y tickets largos.
- Lectura de spans (texto, número o fecha): no implementada en este motor, se rechaza con error explícito.
- Preguntas de tipo `box`/`boxes` y contenido multimedia: no soportadas (la torre de visión no está incluida).
- Tool calling, agentes y razonamiento multi-paso: no disponibles; el modelo no genera texto ni ejecuta planes.

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del ticket como estado y formular preguntas `noul` del estilo "¿es una incidencia de facturación?" o "¿requiere escalado?", usando las probabilidades calibradas para enrutar con umbrales ajustables.
- Validación de duplicados en pagos: pasar el detalle de la transacción y preguntar si es un cargo duplicado, como en el ejemplo de la model card, integrado en un pipeline de antifraude.
- Clasificación de logs y alertas: usar el estado con líneas de log y preguntas `choice` para asignar severidad o categoría, aprovechando la capacidad de leer estados con tokens especiales.
- Encuestas y feedback con escala: aplicar preguntas `score` de 3 a 10 niveles para convertir texto libre en una puntuación ordinal calibrada, útil en análisis de satisfacción.
- Extracción de estimaciones numéricas: preguntas `number` con rango y paso para obtener medias o cantidades aproximadas con intervalos, por ejemplo en informes financieros o partes de incidencia.
- Moderación y cumplimiento: preguntas `noul` sobre si un contenido infringe una política concreta, con la probabilidad como señal para revisión humana.
- Enrutado en asistentes conversacionales: decidir la intención o el siguiente paso de un flujo antes de invocar un LLM generativo, reduciendo coste y latencia.

## Benchmarks y rendimiento

Los datos publicados miden exactitud frente al código de referencia (HF transformers en BF16) y velocidad, sobre 120 peticiones y 1.273 preguntas en una AMD Radeon AI PRO R9700, en serie.

| Metrica | Radiance BF16 | Radiance IQ8R | HF transformers (referencia) |
|---|---|---|---|
| Tiempo total, 120 peticiones | 4,18 s (p50 32 ms, p90 51 ms) | 3,25 s (p50 26 ms, p90 40 ms) | 9,52 s (p50 40 ms, p90 77 ms) |
| Cambios de respuesta vs HF: choice / multiple / score / noul | 1 / 4 / 2 / 5 (de 260 / 271 / 251 / 254) | 2 / 6 / 3 / 4 | referencia |
| Máx. \|Δp\| (todo salvo estimaciones) | 0,038 | 0,038 | — |
| Estimaciones: exactas / dentro de un paso (de 237) | 212 / 21 | 197 / 35 | — |
| Recuentos de tokens de entrada idénticos | 120 / 120 | 120 / 120 | — |

Los cambios de respuesta se concentran cerca del límite de decisión (0,5 en `noul` y `multiple`, argmax en `choice`, nivel en `score`). Las estimaciones más alejadas (hasta 5 pasos en una rejilla de 128 valores en [0, 200]) corresponden a distribuciones casi planas, con intervalos del 80 % en torno a [0, 97], donde p10 y p90 siguen coincidiendo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 3,56 GB para el tronco BF16 y 2,11 GB para IQ8R, más overhead del motor y del contexto de estado y preguntas.
- GPU de referencia: AMD Radeon AI PRO R9700 (RDNA4, gfx1201). El motor Radiance está compilado específicamente para gfx1201.
- GPUs NVIDIA (A100, H100, RTX 4090) y consumer en general: no soportadas por este motor; requerirían el código original de Liquid AI con `trust_remote_code` en transformers.
- Despliegue: contenedor Docker de Radiance con acceso a `/dev/kfd` y `/dev/dri/renderD128`, configuración en `serve/radiance.yaml` y endpoint `POST /v1/systemone`.
- Latencia observada: p50 de 26 ms (IQ8R) y 32 ms (BF16) por petición en la R9700, con p90 de 40 y 51 ms respectivamente.
- Throughput: 120 peticiones en 3,25 s (IQ8R) y 4,18 s (BF16) en ejecución serial; no se documenta throughput en paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-2B-Radiance (este) | 2B | no disponible | Decisión con probabilidades calibradas, motor Radiance | LFM Open License v1.0 | Pesos `.rad` en HF, motor en Codeberg |
| LiquidAI/d1-2B | 2B | no disponible | Decisión con probabilidades calibradas, transformers | LFM Open License v1.0 | Pesos originales en HF |
| LLM generativos de ~2B (p. ej. familia Qwen o Llama pequeña) | ~1-3B | variable | Generación de texto y clasificación vía prompting | variable | amplia |

La comparación directa con LLM generativos no es homogénea: d1-2B no produce texto libre y su salida es una distribución calibrada sobre preguntas tipadas, lo que cambia el régimen de evaluación. No se dispone de comparativas publicadas frente a otros modelos de decisión en la información proporcionada.

## Limitaciones y advertencias

- Solo estados de texto: la torre de visión no está incluida, por lo que no admite imágenes ni audio.
- No soporta lecturas de span (texto, número o fecha sin rango) porque la cabeza de punteros no está portada; el motor devuelve error.
- No admite preguntas `box`/`boxes` ni contenido multimedia.
- Limitado a un máximo de 16 preguntas por petición en el empaquetado de secuencia del motor.
- La cuantización IQ8R introduce cambios de respuesta cerca del umbral (hasta 6 en `multiple`) y desplazamientos de probabilidad de hasta 0,038; en aplicaciones sensibles al umbral conviene usar BF16 o revisar los márgenes.
- Las estimaciones numéricas pueden desviarse hasta 5 pasos en distribuciones casi planas.
- Licencia LFM Open License v1.0: permite redistribución y modificación, pero restringe el uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de dólares; hay que leer `LICENSE` antes de un uso comercial.
- El repositorio no está afiliado ni respaldado por Liquid AI; es un derivado con cambios listados en `NOTICE`.
- Dependencia de hardware muy concreta (AMD RDNA4, gfx1201) y de un parche sobre un commit específico de Radiance 2.9.0, lo que complica el mantenimiento y la portabilidad.
- No se documentan sesgos, comportamiento multilingüe ni tasas de alucinación; al no generar texto, el riesgo de alucinación se traslada a calibración incorrecta en estados fuera de distribución.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria independiente.

## Enlaces

- Repositorio del modelo: https://huggingface.co/NeuralNotwerk/d1-2B-Radiance
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Pull request del motor: https://codeberg.org/StillDeadcode/radiance/pulls/1106
