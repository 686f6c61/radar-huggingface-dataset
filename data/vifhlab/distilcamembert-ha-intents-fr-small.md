# vifhlab/distilcamembert-ha-intents-fr-small

## Resumen

`distilcamembert-ha-intents-fr-small` es un clasificador de intenciones en frances disenado para domotica, concretamente para el asistente conversacional de Home Assistant. Lo desarrolla vifhlab y se presenta como una version reducida del modelo `distilcamembert-ha-intents-fr`: conserva 4 capas de las 6 del original (54 millones de parametros frente a 68) a cambio de un tercio menos de tiempo de inferencia y unos resultados equivalentes en los conjuntos de prueba.

El modelo resuelve el problema de traducir frases libres en frances ("allume la lampe du salon", "ferme les volets de la chambre") a una de 53 intenciones accionables sobre una vivienda conectada, sin depender de la nube. Esta construido sobre CamemBERT, con destilacion a partir del modelo base de la misma familia, y se distribuye tanto en `safetensors` (PyTorch) como en ONNX (fp32 y fp16), con una variante int8 publicada en un repositorio hermano.

Su relevancia actual radica en el enfoque offline y de bajo consumo: el autor estima 30-50 ms por frase en una Raspberry Pi 4 y 15-25 ms en una Pi 5, con unos 306 MB de memoria en ONNX Runtime fp32. La model card informa de una exactitud del 98,27 % y un F1 macro del 98,52 % sobre 5 022 frases de prueba, si bien estas cifras son autoclasificadas por el autor y no estan verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (CamemBERT destilado de 4 capas) |
| Parametros totales | 53.959.733 (metadatos del Hub; la model card indica 54 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de inferencia trunca a 64 tokens |
| Tipos de cuantizacion | fp32 y fp16 en ONNX; int8 en repositorio separado (`vifhlab/distilcamembert-ha-intents-fr-small-int8`) |
| Idiomas soportados | frances (`fr`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (PyTorch) y ONNX (fp32, fp16) |

## Arquitectura y entrenamiento

Se trata de un encoder tipo BERT (familia CamemBERT) para clasificacion de secuencias, reducido mediante destilacion de 6 a 4 capas respecto al modelo `vifhlab/distilcamembert-ha-intents-fr`. La tarea es clasificacion multi-clase sobre 53 intenciones de domotica. El modelo base declarado es `vifhlab/distilcamembert-ha-intents-fr` con relacion `finetune`, y el conjunto de datos de entrenamiento y evaluacion es `vifhlab/ha-intents-fr`.

La model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni el uso de tecnicas como RLHF o DPO (irrelevantes en un modelo discriminativo de este tipo). Como innovaciones practicas, la ficha destaca la destilacion de capas y la publicacion de variantes ONNX optimizadas para CPU: fp32 (216 MB), fp16 (108 MB) y una version int8 externa. El autor senala que fp16 produce las mismas respuestas que fp32 pero no es mas rapido en CPU (3,9 ms frente a 3,7 ms), y que las mediciones de velocidad se hicieron en un procesador x86 de 12 nucleos con VNNI y 4 hilos, sin pruebas en x86 sin VNNI.

## Capacidades

- Clasificacion de texto en frances en 53 intenciones orientadas a domotica (encender y apagar luces, abrir y cerrar persianas, consultas de estado como "est-ce que le portail est ferme ?").
- Inferencia offline en CPU, sin dependencia de servicios en la nube.
- Ejecucion mediante la libreria `transformers` (pipeline `text-classification`) o directamente con ONNX Runtime y `tokenizers`, sin PyTorch.
- Integracion con Home Assistant a traves de la integracion `vifhlab/assist-fr-offline`.
- Compatibilidad declarada con `text-embeddings-inference` y `endpoints_compatible` segun los tags del Hub.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, vision ni audio: es un clasificador discriminativo.

## Casos de uso

- Control por voz o texto de domotica en el hogar: el modelo clasifica una frase libre en una intencion y un sistema posterior ejecuta la accion sobre Home Assistant, manteniendo los datos dentro de la red local.
- Automatizacion de respuestas en un asistente domestico: integrado en el pipeline de Assist, permite interpretar ordenes en frances sin enviar audio o texto a terceros.
- Despliegue en hardware embebido: con ONNX Runtime en fp16 (108 MB) o int8, cabe en una Raspberry Pi 4 o Pi 5 y permite construir un asistente de voz completamente local.
- Filtrado previo en pipelines de comandos: actuar como primera etapa que descarta o enruta peticiones antes de un modelo mayor o de un sistema de reglas, reduciendo coste computacional.
- Clasificacion de estado en paneles de control: detectar intenciones de consulta ("est-ce que le portail est ferme ?") para responder con el estado real de los sensores.
- Prototipado de nuevos dominios de intenciones: al ser un modelo pequeno y con licencia MIT, sirve como punto de partida para reentrenar sobre vocabulario de otros dominios domesticos.
- Anonimizacion o auditoria de registros: procesar localmente transcripciones para etiquetarlas por intencion sin exponer contenido sensible.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| Exactitud (accuracy) | 98,27 | ha-intents-fr, test, 5 022 frases |
| F1 macro (53 intenciones) | 98,52 | ha-intents-fr, test, 5 022 frases |

Comparacion con el modelo de origen segun la propia model card:

| Metrica | Modelo de origen (6 capas) | Este modelo (4 capas) |
|---|---|---|
| Capas y parametros | 6 capas, 68 M | 4 capas, 54 M |
| Tamano ONNX fp32 / fp16 | 273 MB / 136 MB | 216 MB / 108 MB |
| Tiempo por frase (fp32, x86 VNNI, 4 hilos) | 5,5 ms | 3,7 ms |
| Frases correctas sobre 5 022 | 4 929 (98,1 %) | 4 935 (98,3 %) |
| F1 macro (53 intenciones) | 98,4 % | 98,5 % |
| Frases clasificadas como accion con confianza >= 0,85 | 23 | 26 |
| Frases clasificadas como accion con confianza >= 0,95 | 19 | 23 |
| Errores de seguridad | 2 | los mismos 2 |
| Mensajes reales no publicados (228) | 225 | 222 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria estimada: unos 306 MB con ONNX Runtime fp32 y 249 MB en fp16, segun la model card; el repositorio ocupa 0,5 GB.
- CPU: el ejemplo del autor usa `CPUExecutionProvider`; las mediciones de 3,7 ms por frase se hicieron en un x86 de 12 nucleos con VNNI y 4 hilos.
- Raspberry Pi: estimacion de 30-50 ms por frase en Pi 4 y 15-25 ms en Pi 5, sin medicion sobre hardware real segun el autor.
- GPU: no disponible; no se reportan requisitos ni pruebas en GPU (el modelo cabe sobradamente en cualquier GPU consumer, pero no hay datos publicados).
- Opciones de despliegue: `transformers` pipeline, ONNX Runtime, `text-embeddings-inference` (segun tags) y la integracion `vifhlab/assist-fr-offline` para Home Assistant.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vifhlab/distilcamembert-ha-intents-fr-small` (este) | 54 M, 4 capas | no disponible | 98,27 % exactitud, 98,52 F1 macro (autor) | MIT | Hugging Face, ONNX fp32/fp16, int8 en repo aparte |
| `vifhlab/distilcamembert-ha-intents-fr` | 68 M, 6 capas | no disponible | 98,1 % exactitud, 98,4 F1 macro (autor) | MIT | Hugging Face, ONNX fp32/fp16 |
| `vifhlab/distilcamembert-ha-intents-fr-small-int8` | no disponible (cuantizado) | no disponible | no disponible | MIT | Hugging Face |

No se dispone de comparativas con otros clasificadores de intenciones en frances en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo clasifica frases; no decide ni actua por si mismo. La model card advierte explicitamente de que puede equivocarse con confianza alta, incluso en acciones sensibles como armar una alarma, y que la aplicacion debe anadir sus propios mecanismos de seguridad.
- Los errores con confianza alta son algo mas frecuentes que en el modelo de origen: 26 frases mal clasificadas con confianza >= 0,85 frente a 23, y 23 frente a 19 con confianza >= 0,95.
- En mensajes reales no publicados (228 frases) acierta 222, tres menos que el modelo de origen (225).
- El modelo no es estrictamente mejor que el de origen: las respuestas difieren en 50 de las 5 022 frases, por lo que conviene evaluar ambos segun el caso de uso.
- Solo soporta frances; el contexto de ejemplo se trunca a 64 tokens, y no hay datos publicados sobre ventana maxima.
- Entrenado sobre un dominio cerrado de 53 intenciones domesticas: fuera de ese dominio de frases no hay garantia de comportamiento (el modelo devolvera igualmente una de las 53 clases).
- Las metricas son declaradas por el autor y no estan verificadas por terceros.
- Las estimaciones de raspberry no se han medido en hardware real, y no hay mediciones en x86 sin VNNI.
- Restricciones de licencia: MIT, permisiva para uso comercial; no obstante, el uso en domotica real exige controles adicionales en el sistema cliente.
- No se ha publicado evaluacion de sesgos, toxicidad ni robustez frente a prompts adversarios.

## Enlaces

- Hugging Face: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small
- Modelo de origen: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr
- Variante int8: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small-int8
- Dataset: https://huggingface.co/datasets/vifhlab/ha-intents-fr
- Integracion Home Assistant: https://github.com/vifhlab/assist-fr-offline
- Documentacion de referencia (secciones de seguridad y memoria del modelo de origen): https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr#mémoire-et-raspberry-pi
- Apoyo al autor: https://ko-fi.com/vifhlab
- Home Assistant: https://www.home-assistant.io/
