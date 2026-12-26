# vifhlab/distilcamembert-ha-intents-fr-small-int8

## Resumen

`distilcamembert-ha-intents-fr-small-int8` es la version cuantizada en int8 del modelo pequeno destilado de la familia `distilcamembert-ha-intents-fr`, un clasificador de intenciones en frances para domotica orientado a Home Assistant. Lo desarrolla el usuario de Hugging Face vifhlab y su proposito es convertir frases libres en castellano no, en frances, en una de 53 intenciones concretas (encender luces, armar la alarma, iniciar robots de limpieza, etc.) sin depender de la nube.

El modelo deriva de un Camembert destilado (arquitectura transformer encoder de tipo RoBERTa adaptada al frances) y se distribuye como un unico fichero ONNX de 54 MB, lo que lo convierte en la variante mas ligera y rapida de la familia: 1,6 ms por frase en un servidor x86 con VNNI, frente a 3,5 ms del modelo pequeno en fp32 y 5,3 ms del modelo completo. Es relevante porque permite ejecutar clasificacion de intenciones en local sobre CPU, incluso en un Raspberry Pi, manteniendo un 98,16 % de exactitud y un F1 macro de 98,43 % sobre 5 163 frases de test.

La ficha corresponde a la version v1.1 (26 de diciembre de 2026); la v1.0 sigue disponible mediante `revision="v1.0"`. Existe una integracion para Home Assistant y una demo en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Camembert destilado, familia RoBERTa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unica variante publicada en este repo) |
| Idiomas soportados | frances (fr) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_int8.onnx`, 54 MB) |
| Tarea | Clasificacion de texto (53 intenciones) |
| Biblioteca | onnxruntime |
| Tamano del repositorio | 0,1 GB |
| Modelo base | vifhlab/distilcamembert-ha-intents-fr-small |
| Dataset de evaluacion | vifhlab/ha-intents-fr (split test) |

## Arquitectura y entrenamiento

Se trata de un encoder transformer de tipo Camembert (RoBERTa adaptado al frances) sometido a un proceso de destilacion desde el modelo `distilcamembert-ha-intents-fr` completo, y posteriormente cuantizado a int8. La cuantizacion se realizo en un unico intento, con los mismos ajustes que los empleados para el modelo completo y sin seleccionar hiperparametros a partir de los resultados de test. El autor advierte que, entre ejecuciones, unas pocas frases cambian de respuesta por simple efecto de redondeo.

Los datos de entrenamiento y evaluacion provienen del dataset `vifhlab/ha-intents-fr`, compuesto por ocho conjuntos de test con un total de 5 163 frases etiquetadas sobre 53 intenciones de domotica. De esas 5 163 frases, 311 estan tambien presentes en el entrenamiento, por lo que el autor reporta tanto el resultado global como el resultado excluyendo esas frases. No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no disponible).

## Capacidades

- Clasificacion de texto en frances en 53 intenciones de domotica (encender/apagar luces, control de sonido, modos de casa, arranque de robots aspiradores, armado de alarma, entre otras).
- Inferencia sobre CPU mediante ONNX Runtime, con latencia de 1,6 ms por frase en servidor x86 con VNNI.
- Ejecucion local sin conexion a la nube, adecuada para entornos con requisitos de privacidad.
- Integracion con Home Assistant a traves de la integracion `assist-fr-offline` del autor.
- Uso en navegador mediante la demo publicada en Hugging Face Spaces.
- Compatible con text-embeddings-inference y endpoints (segun las etiquetas del repositorio).
- No es un modelo generativo: no produce texto ni mantiene conversaciones; solo asigna una etiqueta de intencion a una frase de entrada.

## Casos de uso

- Control por voz o texto de una instalacion domotica local: el clasificador transforma una frase en frances en una intencion que la integracion de Home Assistant traduce a una accion concreta (por ejemplo, `light_on`, `mower_start`), sin salir del dispositivo.
- Automatizacion en Raspberry Pi: al requerir aproximadamente 140 MB de memoria con ONNX Runtime y entre 25 y 40 ms por frase estimados en un Pi 4 (6 a 10 ms en un Pi 5), cabe en un dispositivo de bajo consumo para domotica domestica.
- Enrutamiento de comandos en asistentes de voz offline: el modelo clasifica en 1,6 ms por frase, lo que permite encadenar decenas de comandos por segundo en un servidor modesto.
- Preprocesado en pipelines de agentes: clasificar la intencion antes de invocar una herramienta o un LLM mayor, reduciendo coste y latencia en escenarios con intenciones repetitivas.
- Filtrado y monitorizacion de registros de comandos: procesar en lote frases de usuarios para analizar que intenciones se usan mas o detectar patrones de error.
- Validacion de prototipos en navegador: la demo en Hugging Face Spaces permite probar el modelo sobre frases nuevas sin infraestructura propia.
- Integracion en aplicaciones de terceros con licencia MIT: el modelo puede empaquetarse en productos comerciales siempre que se cumplan los terminos de la licencia.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`) sobre el split de test de `vifhlab/ha-intents-fr` (5 163 frases, 8 conjuntos de test, 53 intenciones):

| Modelo | Tamano | ms/frase | Frases justas (5 163) | F1 macro (53 intenciones) |
|---|---|---|---|---|
| Modelo completo (ONNX fp32) | 273 MB | 5,3 | 5 085 (98,5 %) | 98,7 % |
| Pequeno (ONNX fp32) | 216 MB | 3,5 | 5 076 (98,3 %) | 98,5 % |
| Pequeno int8 (esta version) | 54 MB | 1,6 | 5 068 (98,2 %) | 98,4 % |

Metricas oficiales del model-index: accuracy 98,16 y F1 macro 98,43.

Otros indicadores reportados para esta version:
- Sin las 311 frases presentes tambien en entrenamiento: 4 760 correctas sobre 4 852.
- Frases clasificadas erroneamente como accion con confianza >= 0,85: 26 (20 en el modelo completo, 32 en el pequeno fp32).
- Frases clasificadas erroneamente como accion con confianza >= 0,95: 23 (18 en el modelo completo, 26 en el pequeno fp32).
- Errores de seguridad: 0.
- Mensajes reales no publicados: 223 correctos sobre 228.
- Diferencias con el modelo completo: 17 frases correctas menos; la respuesta difiere en 48 de 5 163 frases.

Las mediciones de latencia se realizaron frase a frase, en un procesador de servidor x86 de 12 nucleos con VNNI y 4 hilos de ejecucion. No se han hecho mediciones sobre x86 sin VNNI. En Raspberry Pi las cifras de latencia son estimaciones, no medidas reales.

## Requisitos de hardware

- Memoria: aproximadamente 140 MB con ONNX Runtime para esta variante int8, frente a 383 MB del modelo original en fp32.
- CPU: basta una CPU moderna; las mediciones de 1,6 ms por frase corresponden a un x86 de 12 nucleos con instrucciones VNNI. El comportamiento en x86 sin VNNI no esta medido.
- Raspberry Pi: se estiman 25 a 40 ms por frase en un Pi 4 y 6 a 10 ms en un Pi 5. La exactitud sobre ARM no se ha recontado y la aritmetica int8 en ARM no es identica bit a bit.
- GPU: no se requieren ni se han publicado mediciones en GPU (no disponible).
- Despliegue: ONNX Runtime (proveedor CPU), Home Assistant con la integracion `assist-fr-offline`, y Hugging Face Spaces para demo. Compatible con text-embeddings-inference segun las etiquetas del repositorio.
- Throughput: no se ha publicado un valor agregado; la latencia de 1,6 ms por frase implica un orden de varios cientos de frases por segundo en el mismo procesador, pero el autor no lo reporta explicitamente.

## Comparativa con modelos similares

| Version / modelo | Tamano | ms/frase | Frases justas | F1 macro | Licencia |
|---|---|---|---|---|---|
| distilcamembert-ha-intents-fr-small-int8 (esta version) | 54 MB | 1,6 | 5 068 | 98,4 % | MIT |
| distilcamembert-ha-intents-fr-small (fp32) | 216 MB | 3,5 | 5 076 | 98,5 % | MIT |
| distilcamembert-ha-intents-fr (completo, fp32) | 273 MB | 5,3 | 5 085 | 98,7 % | MIT |

No se identifican modelos de terceros comparables en la informacion disponible: no disponible.

## Limitaciones y advertencias

- El modelo clasifica frases, no decide por si mismo: el sistema que lo utiliza debe incorporar reglas de seguridad y confirmacion para acciones sensibles.
- Puede equivocarse con confianza alta: 26 frases clasificadas erroneamente como accion con confianza >= 0,85 (23 con >= 0,95), por encima de las 20 observadas en el modelo completo. Ejemplo citado: "allume le toasteur" se clasifica como `mower_start`.
- Un umbral de confianza como unico control es menos efectivo en esta variante que en el modelo completo.
- Rendimiento reducido respecto al modelo completo: 17 frases correctas menos sobre 5 163, y 48 frases con respuesta distinta.
- La cuantizacion se probo una sola vez y sin ajuste a partir de los resultados de test; pequenas diferencias en las respuestas entre versiones int8 son atribuibles a redondeo.
- No hay mediciones de latencia en x86 sin VNNI ni de exactitud en ARM.
- Ejecucion restringida al idioma frances; no se garantiza consistencia en castellano ni otros idiomas.
- Licencia MIT: permite uso comercial, pero se deben conservar los avisos de copyright correspondientes.
- Antes de integrar en produccion conviene revisar el documento de errores por intencion y el apartado de seguridad y limites de la ficha del modelo completo.

## Enlaces

- Hugging Face: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small-int8
- Modelo base: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small
- Modelo completo: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr
- Dataset: https://huggingface.co/datasets/vifhlab/ha-intents-fr
- Demo en navegador: https://huggingface.co/spaces/vifhlab/ha-intents-fr-demo
- Integracion Home Assistant: https://github.com/vifhlab/assist-fr-offline
- Apoyo al autor: https://ko-fi.com/vifhlab
- Home Assistant: https://www.home-assistant.io/
