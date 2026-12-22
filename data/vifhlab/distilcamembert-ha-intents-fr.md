# vifhlab/distilcamembert-ha-intents-fr

## Resumen

`vifhlab/distilcamembert-ha-intents-fr` es un clasificador de intenciones en frances disenado para controlar una casa conectada mediante frases libres, sin depender de la nube ni de un modelo de lenguaje grande. Lo desarrolla el usuario vifhlab y se publica bajo licencia MIT. El modelo recibe una frase corta (por ejemplo, "allume la lampe du salon" o "quelle temperature fait-il dans le bureau ?") y la asigna a una de 53 intenciones, devolviendo ademas una puntuacion de confianza.

Esta construido sobre `cmarkea/distilcamembert-base`, un modelo CamemBERT destilado de 6 capas y 68,1 millones de parametros, afinado especificamente para la tarea de clasificacion de intenciones en el ambito de la domotica. Su relevancia actual radica en que permite ejecutar comprension de lenguaje natural en local sobre hardware muy modesto: el autor reporta entre 2 y 6 milisegundos por frase en un servidor x86 y estima decenas de milisegundos en un Raspberry Pi, con un consumo de memoria que va de los 140 MB (version pequena int8) a los 383 MB (version completa fp32).

El proyecto forma parte de una familia de seis variantes (completa y pequena, en fp32, fp16 e int8) orientadas a Home Assistant, con el objetivo declarado de ofrecer inferencia sin nube y sin GPU. La model card advierte explicitamente de que el modelo clasifica frases pero no decide por si solo acciones sobre la casa, por lo que la aplicacion que lo integra debe anadir sus propias salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (CamemBERT destilado, 6 capas) |
| Parametros totales | 68.135.477 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int8 (ONNX Runtime) |
| Idiomas soportados | frances (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), ONNX (fp32 y fp16); int8 en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `cmarkea/distilcamembert-base`, un encoder tipo RoBERTa/CamemBERT destilado con 6 capas y 68 millones de parametros. La tarea es de clasificacion de secuencias (`text-classification`) sobre 53 clases de intencion relacionadas con domotica y Home Assistant. El pipeline declarado en el Hub es `text-classification` y la libreria es `transformers`.

Los datos de entrenamiento y evaluacion proceden del dataset `vifhlab/ha-intents-fr`, cuyo split de test comprende 5.022 frases repartidas en siete conjuntos de prueba. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; en un modelo de clasificacion de este tipo lo habitual es un ajuste supervisado con entropia cruzada, pero no se especifica en la informacion disponible. Como innovacion practica, el autor publica variantes cuantizadas en ONNX (fp16 e int8) y una version destilada de 4 capas, con el criterio de que ninguna version alligera pierda mas de un punto de exactitud ni introduzca mas errores de seguridad que el modelo completo.

## Capacidades

- Clasificacion de intenciones en frances en 53 clases orientadas a domotica (luces, persianas, temperatura, puertas, alarmas, modos, etc.).
- Salida con puntuacion de confianza por clase, util para umbrales y salvaguardas.
- Procesamiento de frases cortas de lenguaje natural, no de documentos largos.
- Ejecucion en CPU sin GPU, con latencias de milisegundos en x86 y decenas de milisegundos estimadas en Raspberry Pi.
- Formatos de despliegue multiples: PyTorch (`safetensors`) y ONNX (fp32, fp16, int8).
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: es un clasificador puro.
- Capacidad multilingue limitada al frances; no se declaran otros idiomas.

## Casos de uso

- Control por voz de Home Assistant: el modelo recibe la transcripcion de una frase corta ("ferme les volets de la chambre") y devuelve la intencion con confianza, que el sistema de automatizacion traduce en una accion concreta sobre las entidades.
- Asistentes domoticos locales sin nube: al ejecutarse en CPU con 140-383 MB de memoria, permite montar un asistente de voz privado en un Raspberry Pi o en un mini-PC sin enviar audio ni texto a servicios externos.
- Enrutado de comandos en pipelines de automatizacion: actua como primer clasificador que decide si una frase corresponde a una accion de casa, una consulta de estado o una intencion no soportada, antes de invocar logica adicional.
- Consultas de estado en lenguaje natural: frases como "est-ce que le portail est ferme ?" o "quelle temperature fait-il dans le bureau ?" se clasifican en intenciones de consulta que el sistema responde leyendo el estado de las entidades.
- Sistemas empotrados y dispositivos con recursos limitados: la variante `small-int8` (54 MB, 140 MB en servicio) cabe en dispositivos ARM con poca RAM y ofrece latencias estimadas de 6-10 ms por frase en Raspberry Pi 5.
- Filtrado previo en asistentes conversacionales: como clasificador rapido y barato, puede descartar o etiquetar frases antes de pasarlas a un LLM mayor, reduciendo coste y latencia en el camino critico.
- Evaluacion y benchmarking de clasificadores de intenciones en frances: el dataset `vifhlab/ha-intents-fr` y las seis variantes publicadas sirven como referencia reproducible para comparar cuantizacion y destilacion en tareas de domotica.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 98,15 % |
| F1 macro (53 intenciones) | 98,39 % |
| Frases correctas sobre 5.022 | 4.929 (98,1 %) |

Comparativa de variantes publicada por el autor (tiempos medidos en x86 de 12 nucleos con VNNI, 4 hilos, una frase a la vez):

| Version | Tamano | Tiempo por frase | Frases correctas / 5.022 |
|---|---|---|---|
| Completa fp32 (este repo) | 273 MB | 5,5 ms | 4.929 (98,1 %) |
| Completa fp16 | 136 MB | 5,9 ms | 4.929 (98,1 %) |
| Completa int8 | 69 MB | 2,8 ms | 4.924 (98,0 %) |
| Pequena fp32 (4 capas) | 216 MB | 3,7 ms | 4.935 (98,3 %) |
| Pequena int8 | 54 MB | 1,8 ms | 4.929 (98,1 %) |

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU. El autor reporta 2-6 ms por frase en un servidor x86 de 12 nucleos con instrucciones VNNI y 4 hilos de ejecucion.
- Memoria en servicio con ONNX Runtime (proceso completo, una frase a la vez): 383 MB para la version completa fp32, 318 MB en fp16, 156 MB en int8, 306 MB para la pequena fp32, 249 MB en fp16 y 140 MB en int8.
- Raspberry Pi: estimaciones del autor (no medidas en hardware ARM real) de 45-75 ms por frase en Pi 4 y 20-35 ms en Pi 5 para la version completa fp32; 6-10 ms en Pi 5 para la pequena int8.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU y no se publican datos de rendimiento en GPU.
- Cabe en cualquier GPU de consumo, pero no se recomienda su uso en GPU por ser innecesario para un encoder de 68 millones de parametros.
- Opciones de despliegue: `transformers` (PyTorch, safetensors), ONNX Runtime (fp32, fp16, int8) y Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` aparece en el Hub).
- Latencia y throughput: latencias por frase segun la tabla anterior; no se publica throughput agregado en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vifhlab/distilcamembert-ha-intents-fr` | 68,1 M | no disponible | 98,15 % accuracy, 98,39 % F1 macro en `ha-intents-fr` | MIT | Hugging Face |
| `cmarkea/distilcamembert-base` (modelo base) | 68 M (6 capas) | no disponible | no disponible para esta tarea | MIT | Hugging Face |
| `vifhlab/distilcamembert-ha-intents-fr-small` | no disponible (4 capas) | no disponible | 98,3 % frases correctas en `ha-intents-fr` | MIT | Hugging Face |
| `vifhlab/distilcamembert-ha-intents-fr-int8` | 68,1 M (cuantizado) | no disponible | 98,0 % frases correctas en `ha-intents-fr` | MIT | Hugging Face |

No se dispone de datos de benchmarks de otros clasificadores de intenciones en frances comparables en la informacion proporcionada, por lo que la comparativa se limita a las variantes de la misma familia y al modelo base.

## Limitaciones y advertencias

- El modelo clasifica frases, no decide acciones: la model card advierte de que puede equivocarse con confianza alta, incluso hacia acciones sensibles como armar la alarma. La aplicacion debe implementar salvaguardas propias.
- Errores con confianza alta: el autor reporta 23 frases clasificadas erroneamente hacia una accion con confianza >= 0,85 en el modelo completo (19 a partir de 0,95), y 30 en la variante pequena.
- Solo frances: no se declara soporte de otros idiomas.
- Frases cortas: el modelo esta disenado para comandos breves de domotica; no hay informacion sobre su comportamiento con textos largos o conversaciones multi-turno.
- Longitud de contexto no disponible en la informacion proporcionada.
- Las estimaciones de rendimiento en Raspberry Pi no se han medido en hardware ARM real, segun el propio autor.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con confianza alta; no es un modelo generativo, por lo que no produce texto libre.
- Licencia MIT: permite uso comercial y modificacion, pero no se detallan condiciones adicionales de atribucion en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos especificos en la model card.

## Enlaces

- Repositorio principal: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr
- Variante int8: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-int8
- Variante pequena: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small
- Variante pequena int8: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small-int8
- Modelo base: https://huggingface.co/cmarkea/distilcamembert-base
- Dataset: vifhlab/ha-intents-fr (referenciado en la model card; no se incluye URL directa en la informacion disponible)
- Home Assistant: https://www.home-assistant.io/
- Apoyo al autor: https://ko-fi.com/vifhlab
