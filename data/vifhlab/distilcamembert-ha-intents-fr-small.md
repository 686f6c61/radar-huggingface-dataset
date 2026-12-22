# vifhlab/distilcamembert-ha-intents-fr-small

## Resumen

`distilcamembert-ha-intents-fr-small` es un clasificador de intenciones en francés para domótica, destilado a partir de `vifhlab/distilcamembert-ha-intents-fr` y orientado a controlar Home Assistant mediante frases libres sin depender de la nube. Lo desarrolla el usuario de Hugging Face vifhlab y se publica bajo licencia MIT, con pesos en safetensors y exportaciones ONNX en fp32 y fp16 (además de una variante int8 en un repositorio separado).

El modelo es un CamemBERT reducido a 4 capas (frente a las 6 del modelo original), con 53.959.733 parámetros y una tarea de clasificación de texto sobre 53 intenciones. Su relevancia práctica está en el despliegue local: con 54 millones de parámetros y ~216 MB en ONNX fp32 (~108 MB en fp16), está pensado para ejecutarse en CPU, incluidos dispositivos como Raspberry Pi, con latencias del orden de milisegundos en servidor x86 y decenas de milisegundos estimados en Pi 4/Pi 5.

La ficha del autor declara exactitud del 98,27 % y F1 macro del 98,52 % sobre un conjunto de test de 5.022 frases repartidas en siete conjuntos de prueba. El modelo no genera texto ni decide acciones: solo etiqueta la intención de una frase, por lo que el sistema que lo integra debe aplicar sus propios controles de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo CamemBERT (RoBERTa francés), destilado a 4 capas |
| Parametros totales | 53.959.733 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; los ejemplos de inferencia truncan a 64 tokens |
| Tipos de cuantizacion | fp32 y fp16 en ONNX; versión int8 en repositorio separado (`vifhlab/distilcamembert-ha-intents-fr-small-int8`) |
| Idiomas soportados | francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX (fp32, fp16) |
| Tarea / pipeline | text-classification (intent-classification) |
| Numero de clases | 53 intenciones |
| Modelo base | vifhlab/distilcamembert-ha-intents-fr |
| Dataset | vifhlab/ha-intents-fr |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de la familia CamemBERT con 4 capas y 54 millones de parámetros, obtenido por destilación del modelo `vifhlab/distilcamembert-ha-intents-fr` (6 capas, 68 millones de parámetros). Según la model card, el alumno parte de los pesos del modelo original: reutiliza sus embeddings, las capas 0, 2, 4 y 5 y la cabeza de clasificación, y se entrena tanto con las etiquetas correctas como con las respuestas del profesor (destilación de conocimiento).

El modelo original se entrenó sobre el dataset `vifhlab/ha-intents-fr`, con 53 intenciones orientadas a Home Assistant. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO, por lo que esos datos se consideran no disponibles. Como innovación práctica destacable, el autor publica exportaciones ONNX listas para ejecutarse con ONNX Runtime sin PyTorch, y una variante cuantizada a int8.

## Capacidades

- Clasificación de intenciones en francés sobre 53 clases relacionadas con domótica (encender, apagar, abrir, cerrar, consultar estados, etc.).
- Procesamiento de frases libres, no solo comandos canónicos, según los ejemplos de la model card («allume la lampe du salon», «ferme les volets de la chambre», «est-ce que le portail est fermé ?»).
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU ni de PyTorch.
- Ejecución local y sin nube, apta para entornos con requisitos de privacidad.
- No es un modelo generativo: no produce texto, no hace razonamiento multi-paso ni soporta tool calling o function calling.
- No dispone de modo de visión, audio ni etiquetas think.
- Capacidad multilingüe limitada al francés.

## Casos de uso

- Control de Home Assistant por voz o texto: el modelo clasifica la frase del usuario en una de las 53 intenciones y el sistema traduce esa etiqueta a una acción sobre las entidades del hogar. Encaja por su baja latencia y su ejecución local.
- Asistentes de domótica en Raspberry Pi: con ~306 MB de memoria en ONNX Runtime fp32 (~249 MB en fp16) y latencias estimadas de 30-50 ms en Pi 4 y 15-25 ms en Pi 5, es viable en hardware de bajo consumo.
- Automatización de rutinas por lenguaje natural: integrado en un pipeline que recibe frases de un bot de mensajería o de un panel web y despacha la intención detectada a los servicios de Home Assistant.
- Clasificación por lotes de registros de comandos: permite analizar históricos de frases para etiquetar intenciones y detectar patrones de uso, siempre que se use un mask de atención correcto en el padding.
- Filtrado previo en asistentes conversacionales: como primera etapa para decidir si una frase corresponde a una orden domótica antes de enviarla a un LLM generativo, reduciendo coste y latencia.
- Despliegue en entornos sin conectividad: al no requerir nube, sirve en instalaciones aisladas o con requisitos estrictos de soberanía de datos.
- Prototipado de interfaces de voz en francés: base rápida para experimentar con reconocimiento de intenciones domóticas antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 98,27 % |
| F1 macro (53 intenciones) | 98,52 % |
| Conjunto de evaluacion | ha-intents-fr, split test, 7 conjuntos, 5.022 frases |

Comparación con el modelo original publicada en la model card:

| Metrica | Modelo original | Este modelo |
|---|---|---|
| Capas y parametros | 6 capas, 68 M | 4 capas, 54 M |
| Tamano ONNX fp32 / fp16 | 273 MB / 136 MB | 216 MB / 108 MB |
| Tiempo por frase (fp32) | 5,5 ms | 3,7 ms |
| Frases correctas sobre 5.022 | 4.929 (98,1 %) | 4.935 (98,3 %) |
| Sin las 311 frases presentes tambien en entrenamiento | 4.621 de 4.711 | 4.627 de 4.711 |
| F1 macro (53 intenciones) | 98,4 % | 98,5 % |
| Frases clasificadas erroneamente como accion con confianza >= 0,85 | 23 | 26 |
| Las mismas con confianza >= 0,95 | 19 | 23 |
| Errores de seguridad | 2 | los mismos 2 |
| Mensajes reales no publicados (228) | 225 | 222 |

Notas del autor: el modelo pequeño acierta 6 frases más en los conjuntos públicos, pero no es estrictamente mejor; se equivoca en sitios distintos (50 respuestas diferentes sobre 5.022), acierta 3 frases menos en mensajes reales y falla algo más con confianza alta. El fp16 produce las mismas respuestas que el fp32, es la mitad de pequeño pero no más rápido en CPU (3,9 ms). Las mediciones se hicieron frase a frase en un procesador de servidor x86 de 12 núcleos con VNNI y 4 hilos.

## Requisitos de hardware

- Memoria en inferencia: ~306 MB con ONNX Runtime fp32 y ~249 MB en fp16 en Raspberry Pi; el modelo original requiere ~383 MB.
- GPU: no se especifican GPU recomendadas; el modelo está orientado a CPU. No hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo por tamaño (54 M de parámetros), aunque no es su escenario previsto.
- Despliegue: Transformers (`pipeline("text-classification")`), ONNX Runtime sin PyTorch, y compatibilidad declarada con text-embeddings-inference y endpoints. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia: 3,7 ms por frase en x86 con VNNI (fp32) y 3,9 ms en fp16; estimaciones de 30-50 ms en Raspberry Pi 4 y 15-25 ms en Raspberry Pi 5, sin medición real en Pi.
- No se han hecho mediciones en procesadores x86 sin VNNI.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| distilcamembert-ha-intents-fr-small (este) | 54 M | 4 | no disponible (ejemplos a 64 tokens) | MIT | 98,27 % accuracy, 98,52 % F1 macro |
| distilcamembert-ha-intents-fr (original) | 68 M | 6 | no disponible | MIT | 98,1 % accuracy, 98,4 % F1 macro |
| distilcamembert-ha-intents-fr-small-int8 | no disponible | 4 | no disponible | MIT | no disponible |

No se dispone de datos de otros modelos comparables de clasificación de intenciones domóticas en francés en la información proporcionada.

## Limitaciones y advertencias

- El modelo clasifica frases; no decide ni ejecuta acciones. El programa que lo integra debe añadir sus propios controles de seguridad.
- Puede equivocarse con confianza alta, incluso hacia acciones sensibles como armar la alarma: 26 frases mal clasificadas como acción con confianza >= 0,85 y 23 con confianza >= 0,95.
- Se registran 2 errores de seguridad, los mismos que en el modelo original.
- En 228 mensajes reales no publicados acierta 222, tres menos que el modelo original.
- Solo soporta francés; no hay capacidades multilingües.
- No es un modelo generativo: no sirve para diálogo abierto, resumen, código ni razonamiento.
- En clasificación por lotes es obligatorio usar un mask de atención a 0 en el padding; de lo contrario cambian las respuestas.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre acciones domóticas recae en la aplicación integradora.
- No hay mediciones en x86 sin VNNI ni en Raspberry Pi real; las latencias en Pi son estimaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small
- Modelo original: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr
- Variante int8: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small-int8
- Dataset: https://huggingface.co/datasets/vifhlab/ha-intents-fr
- Home Assistant: https://www.home-assistant.io/
- Apoyo al autor (Ko-fi): https://ko-fi.com/vifhlab
