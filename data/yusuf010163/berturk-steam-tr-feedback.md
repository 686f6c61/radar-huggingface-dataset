# yusuf010163/berturk-steam-tr-feedback

## Resumen

`yusuf010163/berturk-steam-tr-feedback` es un modelo de clasificación de texto en turco, obtenido mediante fine-tuning de `dbmdz/bert-base-turkish-cased`, que asigna cada reseña de Steam a una de diez clases orientadas al desarrollador: `onboarding`, `performance`, `bug`, `content_value`, `balance_difficulty`, `controls_ui`, `localization`, `multiplayer_social`, `praise` y `noise`. El objetivo no es solo detectar si una reseña es positiva o negativa, sino indicar que accion concreta puede tomar un estudio a partir de ella.

El modelo lo publica el usuario `yusuf010163` como proyecto de la asignatura CIF425 y se distribuye con licencia MIT. Se trata de un modelo pequeño (110,6 millones de parametros), de tipo encoder BERT con arquitectura transformer, longitud maxima de entrada de 256 tokens y etiquetado unico (single-label). Su relevancia es acotada: es un ejemplo de clasificacion de feedback de jugadores en un idioma de recursos medios, pero con un rendimiento modesto y limitaciones metodologicas explicitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, cased) |
| Parametros totales | 110.625.034 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | dbmdz/bert-base-turkish-cased |
| Pipeline | text-classification |
| Tarea | clasificacion multietiqueta unica (10 clases) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un BERT base en turco con fine-tuning para clasificacion de secuencias. La cabeza de clasificacion mapea la representacion del token `[CLS]` a diez clases. No hay innovaciones arquitectonicas: es un fine-tuning estandar sobre el checkpoint publico `dbmdz/bert-base-turkish-cased`.

El entrenamiento se realizo durante 8 epocas con tamano de lote 16, longitud maxima 256, tasa de aprendizaje 4e-05, optimizador AdamW y decaimiento lineal con 10 % de calentamiento. Se uso entropia cruzada con pesos de clase `n/(k*count)`, agrupacion por longitud y padding al maximo del lote. Todo el entrenamiento se ejecuto en CPU en 39 minutos (semilla 20250602) y se conservo el checkpoint de la epoca 6 por mayor macro F1 en validacion. El corpus tiene 1.192 etiquetas asignadas por un LLM contra una guia escrita, sin verificacion humana posterior, y 719 filas de entrenamiento. Los splits estan agrupados por juego, de modo que ningun juego del test aparece en entrenamiento.

## Capacidades

- Clasificacion de reseñas de Steam en turco en una de diez clases definidas por el autor.
- Deteccion de categorias de feedback accionable: rendimiento, bugs, controles/UI, localizacion, balance/dificultad, contenido, multijugador/social, onboarding y elogios.
- Clase `noise` para reseñas sin contenido util.
- Salida de etiqueta unica (single-label): una reseña con varios temas recibe solo la clase dominante.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues: solo turco; no se ha evaluado en otros idiomas.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Triage de reseñas de Steam para estudios: el modelo puede clasificar lotes de reseñas en turco y agruparlas por categoria (`bug`, `performance`, `localization`, etc.) para priorizar el backlog de desarrollo.
- Monitorizacion de localizacion: la clase `localization` obtiene el mejor F1 del modelo (0,800), por lo que puede usarse para detectar reseñas que reportan problemas de traduccion o ausencia de idioma.
- Deteccion de problemas de rendimiento: la clase `performance` tiene recall 0,727, util para alertar sobre incidencias de framerate o estabilidad en reseñas recientes.
- Filtrado de ruido: la clase `noise` (F1 0,842) permite descartar reseñas sin informacion accionable antes de un analisis mas profundo.
- Analisis de sentimiento complementario: aunque el modelo no predice polaridad, la clase `praise` puede usarse como proxy de reseñas positivas en un panel de seguimiento.
- Prototipado academico o de investigacion: por su tamano y coste (entrenamiento en CPU en 39 minutos), sirve como linea base reproducible para clasificacion de feedback de jugadores en turco.

## Benchmarks y rendimiento

Resultados en el split de test (258 reseñas de juegos no presentes en entrenamiento):

| Metrica | Valor |
|---|---|
| Macro F1 | 0,487 |
| Accuracy | 0,609 |
| Macro F1 (subconjunto de muestreo aleatorio) | 0,499 |
| Linea base siempre `praise` | macro F1 0,059, accuracy 0,422 |

Comparacion con linea base:

| Modelo | Macro F1 | Accuracy |
|---|---|---|
| TF-IDF char n-gram + regresion logistica | 0,425 | 0,543 |
| BERTurk fine-tuned | 0,487 | 0,609 |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| onboarding | 0,429 | 0,500 | 0,462 | 12 |
| performance | 0,421 | 0,727 | 0,533 | 11 |
| bug | 0,125 | 0,143 | 0,133 | 7 |
| content_value | 0,231 | 0,115 | 0,154 | 26 |
| balance_difficulty | 0,278 | 0,385 | 0,323 | 13 |
| controls_ui | 0,333 | 0,857 | 0,480 | 7 |
| localization | 0,714 | 0,909 | 0,800 | 11 |
| multiplayer_social | 0,462 | 0,400 | 0,429 | 15 |
| praise | 0,774 | 0,661 | 0,713 | 109 |
| noise | 0,833 | 0,851 | 0,842 | 47 |

## Requisitos de hardware

- Inferencia en CPU es viable: el modelo tiene 110,6 millones de parametros y el entrenamiento completo se ejecuto en CPU en 39 minutos.
- VRAM estimada: aproximadamente 0,5-1 GB en fp32 y menos de 0,5 GB en fp16, suficiente para cualquier GPU consumer.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en portatiles sin GPU dedicada.
- Opciones de despliegue: `transformers` con pipeline `text-classification`; tambien es compatible con servidores de inferencia basados en transformers (TGI, vLLM para modelos encoder) aunque no hay configuraciones publicadas especificas.
- Latencia y throughput: no disponibles; al ser un modelo BERT base, la latencia por solicitud es del orden de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yusuf010163/berturk-steam-tr-feedback | 110,6 M | 256 tokens | Clasificacion de reseñas Steam en turco (10 clases) | MIT | Hugging Face |
| dbmdz/bert-base-turkish-cased | 110,6 M | 512 tokens | Modelo base turco (sin cabeza de clasificacion) | MIT | Hugging Face |
| TF-IDF char n-gram + regresion logistica (linea base del autor) | no aplica | no aplica | Clasificacion de reseñas Steam en turco | no disponible | No publicada |

No se dispone de otros modelos comparables especificos de clasificacion de feedback de juegos en turco en la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas del corpus fueron asignadas por un LLM contra una guia escrita y no han sido verificadas por anotadores humanos; las metricas miden acuerdo con ese anotador, no con verdad de referencia.
- Corpus pequeno: 719 filas de entrenamiento; las clases `bug` y `controls_ui` tienen menos de 40 ejemplos y sus resultados varian mucho entre ejecuciones.
- Salida de etiqueta unica: una reseña que reporta un fallo y elogia la historia recibe solo la clase dominante; las reseñas reales suelen ser multitema.
- Dominio restringido a reseñas de Steam de juegos de PC en turco; no se ha probado en otros textos, otros idiomas ni reseñas posteriores a la recogida del corpus.
- Los splits de validacion y test se completaron mediante busqueda por palabras clave para asegurar soporte de cada clase, por lo que la accuracy en ellos no es una afirmacion a nivel de corpus; la cifra de muestreo aleatorio (macro F1 0,499) es la representativa.
- Rendimiento bajo en clases minoritarias (`bug` F1 0,133, `content_value` F1 0,154), lo que limita su uso en produccion para esas categorias.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de falsos positivos y negativos en clases con poco soporte.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la calidad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusuf010163/berturk-steam-tr-feedback
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Repositorio del proyecto (privado, segun la model card): no disponible publicamente.
