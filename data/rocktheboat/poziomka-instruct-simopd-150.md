# RockTheBoat/poziomka-instruct-SimOPD-150

## Resumen

Poziomka Instruct SimOPD-150 es un checkpoint experimental de tipo MoE desarrollado por el usuario RockTheBoat sobre el modelo base cpral/poziomka_instruct_eksperyment_bieg15_5214. Se trata de un modelo afinado mediante destilación de conocimiento en línea (on-policy distillation) con el método SimOPD, concebido como una versión intermedia de investigación (denominada D26) antes de aplicar procesos de recuperación. El modelo no está pensado para uso productivo: el propio autor advierte de que el seguimiento de instrucciones se degradó y las respuestas se volvieron más largas y repetitivas.

El interés técnico reside en su valor como artefacto de investigación sobre cómo recuperar modelos tras un proceso de destilación que degrada capacidades. El entrenamiento de la ejecución Run15 incluyó 150 actualizaciones con 64 respuestas on-policy por actualización, un banco FIFO emparejado de 2048 representaciones, temperatura de similitud de 0.1 y una tasa de aprendizaje máxima de 5e-6, con routers y cabeza de salida congelados. No se empleó replay supervisado ni PowerOPD.

Con unos 4.119.797.632 parámetros de pesos completos y un repositorio de 8,2 GB en safetensors, está orientado exclusivamente al idioma polaco (etiqueta "pl"). Su relevancia actual es limitada a laboratorio de investigación; no hay descargas ni likes registrados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (familia bailing_moe) |
| Parámetros totales | 4.119.797.632 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | pl (polaco) |
| Licencia | no disponible |
| Formato de pesos | safetensors (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) de la familia bailing_moe, con código personalizado en el repositorio (custom_code). Los parámetros totales ascienden a 4,12 mil millones, aunque el número de parámetros activos no está publicado. No se dispone de información sobre el número de capas, cabezas de atención ni tamaño de la ventana de contexto.

El entrenamiento se realizó mediante destilación on-policy con el método SimOPD durante 150 actualizaciones. Cada actualización muestreó 64 respuestas generadas por el propio modelo, mantenidas en un banco FIFO emparejado de 2048 representaciones, con temperatura de similitud de 0,1 y learning rate pico de 5e-6. Los routers y la cabeza de salida permanecieron congelados, y no se aplicó replay supervisado ni PowerOPD. El resultado fue una degradación del seguimiento de instrucciones, con respuestas más largas y con tendencia a entrar en bucles.

## Capacidades

- Generación de texto en polaco (idioma principal y único declarado).
- Ajuste a instrucciones, aunque degradado según el propio autor: la evaluación con Łodyga nothink a temperatura 0,6 arrojó puntuaciones de 1,18, 1,40 y 1,00, con una media de 1,19 frente a 2,25 de Run15.
- Razonamiento multi-turno limitado; se observaron entre 9 y 14 turnos en bucle sobre 160 por pasada.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible declarado.
- Capacidades multilingües: no; solo polaco.
- Capacidades especiales: ninguna confirmada; el checkpoint se describe como experimental para investigación de recuperación tras destilación.

## Casos de uso

- Investigación sobre métodos de recuperación tras destilación: el checkpoint sirve como punto de partida para experimentos sobre cómo revertir la degradación en el seguimiento de instrucciones tras un proceso SimOPD, comparando contra Run15 (media 2,25 frente a 1,19).
- Análisis de patrones de bucle y longitud de respuesta: útil para estudiar empíricamente por qué los modelos MoE entrenados con on-policy distillation producen respuestas repetitivas y largas, dado que se observaron 9–14 turnos en bucle sobre 160 por pasada.
- Reproducción de experimentos de destilación: el código de entrenamiento publicado en GitHub (rama con commit fijado) permite reproducir la configuración exacta (150 actualizaciones, FIFO de 2048, temperatura 0,1, LR 5e-6) y usarla como referencia metodológica.
- Evaluación de truncado durante entrenamiento: sirve para estudiar por qué el 68,75% de las respuestas se truncaron a 256 tokens en la evaluación final de entrenamiento, informando sobre diseño de evaluaciones intermedias.
- Benchmark de degradación en modelos pequeños en polaco: puede compararse frente al modelo base cpral/poziomka_instruct_eksperyment_bieg15_5214 para cuantificar el daño de cada paso de destilación.
- Auditoría de seguridad de código personalizado: al requerir trust_remote_code, es un caso de estudio sobre el riesgo de cargar código de terceros en inferencia; útil para ejercitar pipelines de revisión de código en entornos de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente reporta evaluaciones internas:

| Métrica | Poziomka SimOPD-150 | Run15 |
|---|---|---|
| Łodyga nothink (temp. 0,6) | 1,18 / 1,40 / 1,00 (media 1,19) | media 2,25 |
| Turnos en bucle por pasada | 9–14 de 160 | no disponible |
| Evaluación final de entrenamiento truncada a 256 tokens | 68,75% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4,12 mil millones de parámetros en fp16, el peso ocuparía aproximadamente 8,2 GB (coherente con el tamaño del repo), pero no se especifica el formato de cuantización ni el consumo activo real.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; el tamaño de pesos sugiere que podría ejecutarse en GPUs de 16 GB o superiores en fp16, pero no está validado por el autor.
- Opciones de despliegue: no disponible (no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poziomka Instruct SimOPD-150 | 4.119.797.632 (MoE, activos no disponibles) | no disponible | Media 1,19 en Łodyga nothink | no disponible | Solo investigación |
| cpral/poziomka_instruct_eksperyment_bieg15_5214 (modelo base) | no disponible | no disponible | no disponible | no disponible | Disponible en HF |
| Run15 (referencia del autor, no publicada como repo separado) | no disponible | no disponible | Media 2,25 en Łodyga nothink | no disponible | no disponible |

No se dispone de otros modelos comparables de la misma familia o categoría (MoE en polaco de ~4B) en la información proporcionada.

## Limitaciones y advertencias

- Degradación explícita del seguimiento de instrucciones: el autor lo califica como "degraded" y recomienda no usarlo fuera de investigación.
- Tendencia a respuestas largas y repetitivas con bucles de 9–14 turnos sobre 160 por pasada.
- El 68,75% de respuestas en la evaluación final de entrenamiento se truncaron a 256 tokens.
- Idioma único: polaco. No se reporta soporte multilingüe.
- Licencia no disponible: se desconoce si permite uso comercial.
- Requiere trust_remote_code; el autor recomienda revisar el código antes de habilitarlo.
- Sin métricas de benchmark estándar; el único dato de rendimiento es una evaluación interna con la métrica Łodyga nothink.
- Sin datos de parámetros activos, contexto ni cuantización, lo que impide planificar despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-SimOPD-150
- Código de entrenamiento (SimOPD): https://github.com/adamo1139/simopd/tree/daa9c22088758d4e480b32c2a3352a945ca56f5a
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
