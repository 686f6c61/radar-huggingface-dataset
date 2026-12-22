# vifhlab/distilcamembert-ha-intents-fr-small-int8

## Resumen

`distilcamembert-ha-intents-fr-small-int8` es un clasificador de intenciones en francés orientado a domótica, desarrollado por vifhlab. Su función es mapear frases libres del usuario (por ejemplo, órdenes sobre luces, persianas, alarmas o climatización) a una de 53 intenciones predefinidas, pensadas para integrarse en Home Assistant sin depender de servicios en la nube.

El modelo es la versión cuantizada a int8 del pequeño modelo destilado de la familia `distilcamembert-ha-intents-fr`, que a su vez deriva de un modelo Camembert completo. Se distribuye como un único archivo ONNX de 54 MB, lo que lo convierte en la variante más ligera y rápida de la familia, con un tiempo medido de 1,8 ms por frase en CPU x86 con instrucciones VNNI.

Su relevancia radica en que permite ejecutar clasificación de intenciones en local, incluso en hardware modesto como una Raspberry Pi, manteniendo una precisión declarada del 98,15 % en exactitud y un F1 macro del 98,4 % sobre un conjunto de test de 5 022 frases. La licencia MIT facilita su uso comercial e integración en proyectos de código abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Camembert destilado (transformer encoder) cuantizado a int8 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la inferencia de ejemplo trunca a 64 tokens) |
| Tipos de cuantización | int8 (ONNX) |
| Idiomas soportados | francés (fr) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es una versión cuantizada a int8 de `vifhlab/distilcamembert-ha-intents-fr-small`, que a su vez es un modelo destilado de `vifhlab/distilcamembert-ha-intents-fr`. La arquitectura subyacente es un encoder tipo Camembert (familia RoBERTa adaptada al francés) con una cabeza de clasificación de secuencias para 53 intenciones. La cuantización se realizó en un único ensayo con los mismos ajustes empleados para el modelo completo, sin selección basada en los resultados de test.

El entrenamiento se realizó sobre el dataset `vifhlab/ha-intents-fr`, orientado a domótica en francés. No se dispone de información detallada sobre el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que la evaluación se realizó sobre siete conjuntos de test con un total de 5 022 frases, y que 311 de esas frases también estaban presentes en el entrenamiento, por lo que se reportan métricas tanto con como sin esas frases.

## Capacidades

- Clasificación de texto en francés en 53 intenciones de domótica (luces, sonido, alarmas, modos, climatización, etc.).
- Inferencia local en CPU mediante ONNX Runtime, sin dependencia de la nube.
- Ejecución en hardware de bajo consumo, incluida Raspberry Pi (estimaciones de 25-40 ms por frase en Pi 4 y 6-10 ms en Pi 5).
- Integración con Home Assistant a través de la integración `assist-fr-offline`.
- Compatible con Text Embeddings Inference y endpoints compatibles según los tags del repositorio.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno por sí mismo.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al francés.

## Casos de uso

- Control por voz de domótica en Home Assistant: el modelo clasifica frases como "apaga la luz del salón" en la intención correspondiente, permitiendo ejecutar acciones locales sin enviar audio ni texto a servicios externos.
- Asistentes offline en Raspberry Pi: gracias a su tamaño de 54 MB y su consumo estimado de 140 MB de memoria con ONNX Runtime, puede desplegarse en dispositivos de borde para clasificar órdenes domésticas en tiempo real.
- Automatización de rutinas del hogar: integrado en pipelines de Home Assistant para disparar escenas o automatizaciones según la intención detectada, con latencia de milisegundos en servidores x86.
- Clasificación de mensajes en sistemas de chat o Telegram para controlar dispositivos: el modelo asigna una intención a cada mensaje recibido y el sistema actúa en consecuencia con los guardarraíles adecuados.
- Prototipado rápido de interfaces de voz en francés: al ser un único archivo ONNX con tokenizer incluido, permite montar demos en navegador (existe un Space de demostración) o en aplicaciones locales.
- Filtrado previo en pipelines de atención al cliente domótica: clasificar consultas entrantes en intenciones para enrutarlas a los flujos adecuados antes de un procesamiento más costoso.
- Evaluación comparativa de cuantización: sirve como referencia para medir el impacto de int8 frente a fp32 en precisión y velocidad en tareas de clasificación de intenciones.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el dataset `vifhlab/ha-intents-fr` (split test, siete conjuntos, 5 022 frases):

| Métrica | Valor |
|---|---|
| Exactitud (accuracy) | 98,15 % |
| F1 macro (53 intenciones) | 98,4 % |
| Frases justas sobre 5 022 | 4 929 |
| Frases justas sin las 311 presentes en entrenamiento | 4 621 sobre 4 711 |
| Frases clasificadas erróneamente como acción con confianza ≥ 0,85 | 30 |
| Frases clasificadas erróneamente como acción con confianza ≥ 0,95 | 23 |
| Errores de seguridad | 2 |
| Mensajes reales no publicados clasificados correctamente | 222 sobre 228 |

Comparación con otras versiones de la familia (datos del autor):

| Versión | Tamaño | Tiempo por frase | Exactitud | F1 macro |
|---|---|---|---|---|
| Modelo completo (ONNX fp32) | 273 MB | 5,5 ms | 98,1 % | 98,4 % |
| Pequeño (ONNX fp32) | 216 MB | 3,7 ms | 98,3 % | 98,5 % |
| Pequeño int8 (esta versión) | 54 MB | 1,8 ms | 98,1 % | 98,4 % |

Los tiempos se midieron frase a frase en un procesador de servidor x86 de 12 núcleos con instrucciones VNNI y 4 hilos de ejecución. No se realizaron mediciones en CPU x86 sin VNNI ni en Raspberry Pi real.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 140 MB de memoria con ONNX Runtime en Raspberry Pi, frente a 383 MB del modelo original en fp32.
- GPU: no requiere GPU; está diseñado para ejecución en CPU mediante ONNX Runtime (`CPUExecutionProvider`).
- Cabe en cualquier GPU consumer, aunque no es su escenario objetivo.
- Despliegue: ONNX Runtime, Text Embeddings Inference (según tags), integración Home Assistant `assist-fr-offline` y el Space de demostración en navegador.
- Latencia: 1,8 ms por frase en servidor x86 con VNNI y 4 hilos; estimaciones de 25-40 ms por frase en Raspberry Pi 4 y 6-10 ms en Raspberry Pi 5 (sin medición real en Pi).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Exactitud / F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `distilcamembert-ha-intents-fr-small-int8` (este) | 54 MB | no disponible | 98,15 % / 98,4 % | MIT | Hugging Face |
| `distilcamembert-ha-intents-fr-small` (fp32) | 216 MB | no disponible | 98,3 % / 98,5 % | MIT | Hugging Face |
| `distilcamembert-ha-intents-fr` (completo fp32) | 273 MB | no disponible | 98,1 % / 98,4 % | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables de clasificación de intenciones domóticas en francés en la información proporcionada.

## Limitaciones y advertencias

- El modelo clasifica frases, no decide acciones por sí solo; el sistema que lo integra debe añadir guardarraíles propios.
- Puede equivocarse con confianza elevada, incluso hacia acciones sensibles como armar la alarma; con umbral de confianza 0,85 se registraron 30 clasificaciones erróneas hacia acciones, frente a 23 en el modelo completo.
- Esta versión int8 se equivoca con más seguridad que las versiones fp32: 30 errores con confianza ≥ 0,85 frente a 23-26 en las otras.
- La respuesta difiere del modelo completo en 59 frases de 5 022, aunque el número total de aciertos sea el mismo.
- La cuantización se realizó en un único ensayo sin selección basada en test; pequeños cambios de redondeo pueden alterar algunas respuestas.
- No se han medido tiempos en CPU x86 sin VNNI ni en Raspberry Pi real; las cifras en ARM son estimaciones.
- En ARM el cálculo int8 no es idéntico bit a bit, y los aciertos no se recomputaron en esa plataforma.
- Soporte exclusivo de francés; no apto para otros idiomas sin reentrenamiento.
- Riesgo de alucinación bajo en sentido generativo (no genera texto), pero sí riesgo de clasificación errónea en frases ambiguas o fuera de dominio.
- Licencia MIT: permite uso comercial sin restricciones significativas, manteniendo el aviso de copyright.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small-int8
- Modelo base (pequeño fp32): https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small
- Modelo completo: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr
- Dataset: https://huggingface.co/datasets/vifhlab/ha-intents-fr
- Demo en navegador: https://huggingface.co/spaces/vifhlab/ha-intents-fr-demo
- Integración Home Assistant: https://github.com/vifhlab/assist-fr-offline
- Home Assistant: https://www.home-assistant.io/
- Ko-fi del autor: https://ko-fi.com/vifhlab
