# vifhlab/distilcamembert-ha-intents-fr-small

## Resumen

`distilcamembert-ha-intents-fr-small` es un clasificador de intenciones en frances desarrollado por vifhlab, pensado para pilotar una casa conectada mediante Home Assistant a partir de frases libres y sin depender de la nube. Es una version destilada del modelo `distilcamembert-ha-intents-fr`, que a su vez deriva de CamemBERT: mantiene 4 capas de las 6 originales, con lo que pasa de 68 a 54 millones de parametros y reduce el tiempo de inferencia por frase de 5,3 ms a 3,5 ms en fp32 (medido en CPU x86 de 12 nucleos con VNNI y 4 hilos).

El modelo resuelve el problema de mapear lenguaje natural frances a una de 53 intenciones de domotica (encender luces, cerrar persianas, consultar el estado de un porton, etc.) con un coste muy bajo de computo y memoria. Su relevancia practica esta en la ejecucion local en hardware modesto: 216 MB en ONNX fp32 y 108 MB en fp16, con estimaciones de 15 a 25 ms por frase en Raspberry Pi 5 y de 30 a 50 ms en Raspberry Pi 4, sin medir sobre hardware real.

La publicacion es reciente (creado el 22 de diciembre de 2026, actualizado el 30 de diciembre de 2026) y la descripcion corresponde a la version v1.1 del 26 de diciembre de 2026; la v1.0 sigue accesible con `revision="v1.0"`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder CamemBERT destilado, 4 capas (frente a 6 del modelo base) |
| Parametros totales | 53.959.733 |
| Parametros activos | no es MoE |
| Longitud de contexto | no disponible (el ejemplo de tokenizacion trunca a 64 tokens) |
| Tipos de cuantizacion | fp32, fp16 en ONNX; version int8 en `vifhlab/distilcamembert-ha-intents-fr-small-int8` |
| Idiomas soportados | frances (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX (fp32, fp16) |

## Arquitectura y entrenamiento

Se trata de un encoder transformer de la familia CamemBERT al que se ha aplicado una reduccion estructural: 4 capas en lugar de 6, lo que deja 54 millones de parametros frente a 68 del modelo del que parte. El modelo es un fine-tune de `vifhlab/distilcamembert-ha-intents-fr`, que a su vez es la referencia completa. Esta version anade el sufijo `-small` y corresponde a la v1.1 del 26 de diciembre de 2026.

El entrenamiento se apoya en el dataset `vifhlab/ha-intents-fr`, con ocho conjuntos de test que suman 5 163 frases sobre 53 intenciones. No se detalla en la informacion disponible el numero de tokens, la composicion del preentrenamiento ni si se aplico RLHF o DPO; al ser un modelo discriminativo de clasificacion, la model card se centra en la evaluacion por intencion y en las convenciones de etiquetado del modelo original, que no se reproducen en esta ficha.

Un detalle tecnico relevante de la evaluacion: 311 de las 5 163 frases de test aparecen tambien en el entrenamiento. El autor reporta por separado el resultado sobre las 4 852 frases restantes (4 768 correctas en esta version frente a 4 777 del modelo completo), lo que permite estimar la generalizacion mas alla de la fuga de datos.

## Capacidades

- Clasificacion de texto en frances hacia 53 intenciones de domotica para Home Assistant.
- Incluye intenciones de consulta de estado ("est-ce que le portail est ferme ?") ademas de acciones de encendido, apagado, apertura o cierre.
- Ejecucion local sin nube, con pesos ONNX y tokenizer en JSON para inferencia con ONNX Runtime sin PyTorch.
- Compatible con `text-embeddings-inference` y `endpoints_compatible` segun los tags del Hub.
- No soporta generacion de texto, razonamiento libre, codigo, matematicas, vision ni audio: es exclusivamente un clasificador de secuencia.
- No hay informacion sobre tool calling, function calling ni cadenas de razonamiento multi-paso; la logica de decision recae en la integracion que consume las etiquetas.

## Casos de uso

- Control por voz del hogar en un Raspberry Pi: la integracion de Home Assistant `zelie` traduce la transcripcion a una intencion con este modelo, con estimaciones de 15 a 25 ms por frase en Pi 5. Es el caso de diseno principal.
- Automatizacion offline sin dependencia de asistentes en la nube: el modelo consulta o actua sobre entidades de Home Assistant con 216 MB en ONNX fp32 o 108 MB en fp16, lo que permite mantenerlo residente en dispositivos con pocos recursos.
- Clasificador de intenciones como microservicio HTTP en CPU: con 3,5 ms por frase en un servidor x86 de 12 nucleos y VNNI, puede atender peticiones concurrentes desde varios clientes domoticos internos.
- Enrutado de comandos en asistentes de terceros: si se integra en un backend propio, las 53 etiquetas permiten despachar a distintas integraciones (luces, persianas, portones, cortadora de cesped, alarma) a partir de una sola llamada de clasificacion.
- Evaluacion de deteccion de fallos en dispositivos: las intenciones de estado responden a preguntas sobre el estado de un dispositivo y permiten construir flujos de diagnostico simples con una unica inferencia.
- Baseline de investigacion en destilacion de clasificadores: al publicar por separado el rendimiento sobre las frases con fuga de entrenamiento y sobre frases nuevas (4 768 de 4 852), sirve como referencia para medir el efecto de reducir capas en tareas de clasificacion en frances.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (metricas no verificadas):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificacion de intenciones | `vifhlab/ha-intents-fr`, test (8 conjuntos, 5 163 frases) | Exactitud | 98,31 |
| Clasificacion de intenciones | `vifhlab/ha-intents-fr`, test (8 conjuntos, 5 163 frases) | F1 macro (53 intenciones) | 98,53 |

Comparacion interna declarada en la model card entre modelo completo y version `small`:

| Metrica | Modelo original (6 capas, 68 M) | Este modelo (4 capas, 54 M) |
|---|---|---|
| Tamaño ONNX fp32 | 273 MB | 216 MB |
| Tamaño ONNX fp16 | 136 MB | 108 MB |
| Tiempo por frase (fp32) | 5,3 ms | 3,5 ms |
| Frases correctas sobre 5 163 | 5 085 (98,5 %) | 5 076 (98,3 %) |
| Frases correctas sin las 311 frases presentes en entrenamiento | 4 777 de 4 852 | 4 768 de 4 852 |
| F1 macro (53 intenciones) | 98,7 % | 98,5 % |
| Clasificadas erroneamente como accion con confianza >= 0,85 | 20 | 32 |
| Clasificadas erroneamente como accion con confianza >= 0,95 | 18 | 26 |
| Errores de seguridad | 0 | 0 |
| Mensajes reales no publicados (sobre 228) | 225 | 223 |

## Requisitos de hardware

- Memoria en inferencia con ONNX Runtime: aproximadamente 306 MB en fp32 y 249 MB en fp16; el modelo original requiere 383 MB.
- GPU: no se indican GPU recomendadas. El autor solo reporta tiempos medidos en CPU x86 de 12 nucleos con instrucciones VNNI y 4 hilos.
- Consumer GPU: no disponible. Con 54 millones de parametros y pesos de 216 MB en fp32, cabe sin problema en cualquier GPU de consumo, pero no hay datos oficiales de rendimiento en GPU.
- Raspberry Pi: estimaciones sin medir en hardware real, de 30 a 50 ms por frase en Pi 4 y de 15 a 25 ms en Pi 5.
- Opciones de despliegue: transformers con `pipeline("text-classification")`, ONNX Runtime con el tokenizer JSON del repositorio, y text-embeddings-inference segun los tags del Hub.
- Latencia: 3,5 ms por frase en fp32 y 3,8 ms en fp16 en el entorno de referencia; el fp16 no es mas rapido en CPU. No hay mediciones en CPU x86 sin VNNI.

## Comparativa con modelos similares

No se dispone de resultados publicados de otros clasificadores de intenciones de domotica en frances en la informacion proporcionada. La unica comparacion documentada es la del modelo base del que se destila:

| Modelo | Capas | Parametros | Tamaño ONNX fp32 / fp16 | Exactitud | F1 macro | Licencia |
|---|---|---|---|---|---|---|
| `vifhlab/distilcamembert-ha-intents-fr` | 6 | 68 M | 273 MB / 136 MB | 98,5 % (5 085/5 163) | 98,7 % | MIT |
| `vifhlab/distilcamembert-ha-intents-fr-small` (este) | 4 | 54 M | 216 MB / 108 MB | 98,3 % (5 076/5 163) | 98,5 % | MIT |
| `distilcamembert-ha-intents-fr-small-int8` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo clasifica frases; no decide por si mismo. Puede equivocarse con confianza alta hacia acciones sensibles como armar la alarma. El programa que lo consume debe anadir sus propios mecanismos de seguridad.
- La version `small` comete mas errores de alta confianza que el modelo completo: 32 frente a 20 con confianza >= 0,85, y 26 frente a 18 con confianza >= 0,95. Ejemplo documentado: "allume le toasteur" se clasifica como `mower_start` con 0,91.
- La evaluacion publica incluye 311 frases que tambien estan en el entrenamiento; conviene mirar la cifra corregida (4 768 de 4 852) para estimar generalizacion.
- Ambito linguistico limitado al frances, con 53 intenciones fijas: cualquier peticion fuera de ese conjunto se asignara a alguna de las etiquetas existentes.
- Errores de seguridad reportados: 0 en la evaluacion del autor, pero es un dato declarado y no verificado externamente.
- Los tamanos de memoria y los tiempos en Raspberry Pi son estimaciones; el autor indica que no ha medido sobre un Raspberry Pi real ni sobre CPU x86 sin VNNI.
- Licencia MIT: permite uso comercial, pero el autor recomienda explicitamente leer la seccion de seguridad y limites del modelo original antes de actuar sobre una vivienda.
- Las metricas del `model-index` aparecen marcadas como no verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small
- Modelo original (6 capas): https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr
- Version int8: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small-int8
- Dataset: https://huggingface.co/datasets/vifhlab/ha-intents-fr
- Integracion Home Assistant (zelie): https://github.com/vifhlab/zelie
- Apoyo al autor (Ko-fi): https://ko-fi.com/vifhlab
- Home Assistant: https://www.home-assistant.io/
- Evaluacion por intencion: `evaluation/scores_par_intention.md` dentro del repositorio del modelo
