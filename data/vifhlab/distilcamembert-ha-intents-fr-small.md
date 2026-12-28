# vifhlab/distilcamembert-ha-intents-fr-small

## Resumen

`distilcamembert-ha-intents-fr-small` es un clasificador de intenciones en frances para domotica, desarrollado por vifhlab y disenado para pilotar Home Assistant con lenguaje natural sin depender de la nube. Deriva del modelo `vifhlab/distilcamembert-ha-intents-fr` (68 millones de parametros, 6 capas) mediante una poda de dos capas: conserva 4 capas y 53,96 millones de parametros, con una velocidad aproximadamente un tercio superior.

El modelo se entrena sobre el conjunto `vifhlab/ha-intents-fr` y distingue 53 intenciones distintas (encender, apagar, cerrar persianas, consultar estado de un porton, etc.). Su relevancia actual radica en que permite ejecutar la clasificacion integramente en local, incluso en un Raspberry Pi, manteniendo una precision del 98,31 % en exactitud y 98,53 % de F1 macro segun los datos declarados por el autor. La version 1.1 fue publicada el 26 de diciembre de 2026 bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo CamemBERT destilado (4 capas, derivado de un modelo de 6 capas) |
| Parametros totales | 53.959.733 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de inferencia trunca a 64 tokens |
| Tipos de cuantizacion | fp32, fp16 e int8 (esta ultima en repositorio separado `vifhlab/distilcamembert-ha-intents-fr-small-int8`) |
| Idiomas soportados | fr (frances) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX (fp32 y fp16) |
| Tarea (pipeline) | text-classification / intent-classification |
| Numero de clases | 53 intenciones |

## Arquitectura y entrenamiento

Se trata de un encoder de tipo transformer (familia CamemBERT, derivada de RoBERTa adaptada al frances) al que se ha aplicado una reduccion estructural: frente a las 6 capas y 68 millones de parametros del modelo original, esta version conserva 4 capas y 53,96 millones. El proceso de destilacion mantiene el vocabulario y el tokenizador del modelo base, por lo que el cabezal de clasificacion sigue operando sobre las mismas 53 etiquetas de intencion.

El entrenamiento de clasificacion se realiza sobre el dataset `vifhlab/ha-intents-fr`. El autor no detalla en la model card el numero total de tokens ni la composicion exacta del conjunto de entrenamiento, ni indica si hubo fases de RLHF o DPO (en un clasificador supervisado de este tipo no son habituales). Como innovacion practica destacable, se ofrecen exportaciones a ONNX en fp32 y fp16 con resultados equivalentes al modelo PyTorch, y una variante int8 independiente, ademas de una integracion de Home Assistant llamada `assist-fr-offline` en GitHub.

## Capacidades

- Clasificacion de texto en frances en 53 clases de intencion relacionadas con domotica y Home Assistant.
- Reconocimiento de comandos de accion (encender, apagar, abrir, cerrar, armar la alarma, etc.) y de preguntas de consulta de estado (por ejemplo, saber si un porton esta cerrado).
- Inferencia local sin cloud, compatible con entornos de bajos recursos (Raspberry Pi).
- Exportacion ONNX para uso con ONNX Runtime sin depender de PyTorch.
- Integracion directa con la integracion Home Assistant `assist-fr-offline`.
- Soporte de `text-embeddings-inference` y endpoints compatibles segun los tags del Hub.
- No soporta tool calling, agentes multi-paso, vision ni audio: es un clasificador puro, no un modelo generativo.

## Casos de uso

- Control por voz o texto de Home Assistant: el modelo recibe una frase libre en frances y devuelve la intencion (por ejemplo, `turn_on`), que la integracion `assist-fr-offline` traduce en llamada de servicio sobre las entidades del hogar. Apropiado por su baja latencia (3,5 ms por frase en CPU x86 con VNNI) y su ejecucion 100 % local.
- Automatizacion domotica en Raspberry Pi: con un consumo estimado de 306 Mb en ONNX fp32 (249 Mb en fp16) y 30-50 ms por frase en Pi 4, permite mantener el asistente activo sin enviar datos del hogar a terceros.
- Asistentes de voz offline en hogares con preocupaciones de privacidad: al no requerir nube, elimina la exposicion de frases personales a proveedores externos mientras mantiene una precision del 98,3 % en los conjuntos de prueba declarados.
- Enrutado de comandos en agregadores multi-skill: para escenarios con muchas intenciones (luces, persianas, portones, alarma, tondeadora de cesped), el modelo pre-clasifica y despacha cada peticion a la skill adecuada, acelerando el pipeline respecto al modelo base de 68 M.
- Clasificacion por lotes en pipelines de analisis de registros de voz: permite etiquetar grandes volumenes de transcripciones para estudiar patrones de uso domotico sin costo de inferencia en cloud.
- Componente embebido en appliances o hubs de hogar con CPU limitada: su tamano (216 Mo en ONNX fp32, 108 Mo en fp16) lo hace viable en dispositivos con memoria modesta donde el modelo de 6 capas no cabe.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) en `ha-intents-fr`, split test (8 conjuntos, 5 163 frases) | 98,31 % |
| F1 macro (53 intenciones) | 98,53 % |

Comparativa interna con el modelo original de 6 capas (segun la model card):

| Metrica | Modelo original (68 M) | Este modelo (54 M) |
|---|---|---|
| Frases correctas sobre 5 163 | 5 085 (98,5 %) | 5 076 (98,3 %) |
| F1 macro sobre 53 intenciones | 98,7 % | 98,5 % |
| Frases clasificadas erroneamente como accion con confianza >= 0,85 | 20 | 32 |
| Frases clasificadas erroneamente como accion con confianza >= 0,95 | 18 | 26 |
| Errores de seguridad | 0 | 0 |
| Mensajes reales no publicados acertados (sobre 228) | 225 | 223 |
| Tiempo por frase (fp32) | 5,3 ms | 3,5 ms |
| Tamano ONNX fp32 / fp16 | 273 Mo / 136 Mo | 216 Mo / 108 Mo |

No se han publicado comparaciones con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un encoder de 54 M de parametros, cabe en GPU consumer con margen amplio; el autor solo reporta consumo en CPU (306 Mb con ONNX Runtime fp32, 249 Mb en fp16, 383 Mb en el modelo original).
- GPU recomendadas: no hay recomendaciones explicitas del autor; en la practica cualquier RTX 3060 o superior puede servir, pero el perfil de uso es CPU.
- Cabe en consumer GPU y en Raspberry Pi: si, con estimaciones de 30-50 ms por frase en Pi 4 y 15-25 ms en Pi 5 (valores no medidos realmente en Pi segun el autor).
- Opciones de despliegue: Transformers (pipeline de text-classification), ONNX Runtime (con `onnx/tokenizer.json` y `onnx/model.onnx`), Text Embeddings Inference segun los tags del Hub, y la integracion Home Assistant `assist-fr-offline`.
- Latencia y throughput: 3,5 ms por frase en ONNX fp32 sobre CPU x86 de 12 nucleos con VNNI y 4 hilos; 3,8 ms en fp16 (el fp16 no es mas rapido en CPU pese a ser la mitad de tamano). No hay mediciones en CPU x86 sin VNNI ni en Raspberry Pi real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vifhlab/distilcamembert-ha-intents-fr-small` (este) | 53,96 M, 4 capas | no disponible (ejemplo a 64 tokens) | 98,31 % accuracy, 98,53 % F1 macro | MIT | Hugging Face (safetensors, ONNX fp32/fp16) |
| `vifhlab/distilcamembert-ha-intents-fr` (base) | 68 M, 6 capas | no disponible | 98,5 % accuracy, 98,7 % F1 macro | MIT | Hugging Face |
| `vifhlab/distilcamembert-ha-intents-fr-small-int8` | 54 M (int8) | no disponible | no disponible | MIT | Hugging Face |
| No hay comparacion con modelos de terceros publicada | - | - | - | - | - |

El modelo original y la variante int8 pertenecen a la misma familia y mismo autor; no se conocen modelos open-source comparables para esta tarea concreta con datos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explicita; al operar solo en frances y sobre un dominio domestico concreto, exhibira sesgos de vocabulario restringido y de las frases de entrenamiento.
- Riesgo de alucinacion y falsos positivos de alta confianza: el autor advierte que el modelo se equivoca con confianza elevada con cierta frecuencia; por ejemplo, "allume le toasteur" se clasifica como `mower_start` con confianza 0,91. En total, 32 frases se clasifican erroneamente como accion con confianza >= 0,85 (26 con >= 0,95).
- Acciones sensibles: aunque el autor declara 0 errores de seguridad en sus pruebas, recomienda que cualquier sistema que ejecute acciones sobre la casa anada sus propios guardas (confirmaciones, umbrales de confianza adicionales, listas negras de intenciones peligrosas como armar la alarma).
- Idioma: solo frances; no es apto para castellano ni otras lenguas.
- Contexto: la model card no declara una longitud de contexto; el ejemplo trunca a 64 tokens, lo que sugiere frases cortas propias de comandos.
- Licencia MIT: permite uso comercial sin restricciones de atribucion mas alla de la licencia; no obstante, la responsabilidad de validar el comportamiento en produccion recae en el integrador.
- Sobrecarga de confianza respecto al modelo base: el modelo small comete mas errores con alta confianza que el de 6 capas, por lo que no es intercambiable sin ajustar los umbrales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small
- Modelo base (6 capas): https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr
- Variante int8: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small-int8
- Dataset: https://huggingface.co/datasets/vifhlab/ha-intents-fr
- Integracion Home Assistant offline: https://github.com/vifhlab/assist-fr-offline
- Home Assistant: https://www.home-assistant.io/
- Pagina de apoyo del autor (Ko-fi): https://ko-fi.com/vifhlab
