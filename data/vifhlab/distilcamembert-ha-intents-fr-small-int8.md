# vifhlab/distilcamembert-ha-intents-fr-small-int8

## Resumen

distilcamembert-ha-intents-fr-small-int8 es la versión cuantizada en int8 del modelo pequeño destilado de la familia distilcamembert-ha-intents-fr, desarrollada por vifhlab. Se trata de un clasificador de intenciones en francés diseñado específicamente para domótica: interpreta frases libres del usuario y las mapea a una de 53 intenciones orientadas a controlar dispositivos en Home Assistant sin depender de la nube.

El modelo parte de vifhlab/distilcamembert-ha-intents-fr-small (a su vez destilado del modelo completo distilcamembert-ha-intents-fr) y aplica una cuantización estática en int8 sobre un único archivo ONNX de 54 MB. La versión v1.1 (26 de diciembre de 2026) mantiene el 98,16 % de exactitud y un F1 macro del 98,43 % sobre un conjunto de test de 5 163 frases repartidas en ocho subconjuntos, con un coste de inferencia de 1,6 ms por frase en un servidor x86 con VNNI.

Su relevancia actual radica en que demuestra que es posible ejecutar clasificación de intenciones en francés para automatización del hogar con precisión muy alta sobre hardware modesto (incluso Raspberry Pi), sin salida a servicios externos. Es un componente de la integración Home Assistant zelie publicada por el mismo autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder destilado (familia CamemBERT) con cuantización int8 sobre ONNX |
| Parámetros totales | No disponible (el repo ocupa 0,1 GB; el archivo ONNX int8 pesa 54 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (cuantización estática aplicada al modelo pequeño en fp32) |
| Idiomas soportados | Francés (fr) |
| Licencia | MIT |
| Formato de pesos | ONNX (un único archivo `onnx/model_int8.onnx`) |
| Tarea | Clasificación de texto multiclase (53 intenciones) |
| Librería | onnxruntime |
| Dataset de entrenamiento/evaluación | vifhlab/ha-intents-fr |
| Modelo base | vifhlab/distilcamembert-ha-intents-fr-small |
| Versión descrita | v1.1 (v1.0 accesible con revision="v1.0") |
| Integración específica | Home Assistant (integración zelie) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura CamemBERT de tipo encoder transformer, destilada primero al tamaño pequeño y posteriormente cuantizada a int8 mediante un único ensayo de cuantización estática en ONNX Runtime, sin ajuste de hiperparámetros ni selección de la configuración a partir de los resultados de evaluación. La cuantización reduce el tamaño del archivo de 216 MB (fp32 del modelo pequeño) a 54 MB y el tiempo de inferencia por frase de 3,5 ms a 1,6 ms en un servidor x86 de 12 núcleos con VNNI.

El conjunto de evaluación es ha-intents-fr, que contiene 5 163 frases distribuidas en ocho subconjuntos de test y cubre 53 intenciones de domótica. De esas 5 163 frases, 311 aparecen también en el conjunto de entrenamiento, y el propio autor desglosa los resultados con y sin esa superposición (4 760 aciertos sobre 4 852 frases no solapadas para esta versión). No se documentan en la información disponible detalles sobre composición del dataset de entrenamiento, número de tokens vistos ni uso de RLHF o DPO.

La innovación técnica principal es el pipeline de destilación seguido de cuantización int8 orientada a despliegue en CPU. El autor advierte que un único ensayo de cuantización puede producir variaciones de unas pocas frases entre ejecuciones int8 distintas por puro efecto de redondeo.

## Capacidades

- Clasificación de intenciones en francés libre sobre 53 categorías orientadas a domótica (luces, sonido, modos, robots, alarma, etc.).
- Integración directa con Home Assistant mediante la integración zelie del mismo autor.
- Inferencia en CPU sin GPU gracias al formato ONNX int8.
- Ejecución en dispositivos de borde: el autor estima 140 MB de memoria con ONNX Runtime y 25-40 ms por frase en Raspberry Pi 4 y 6-10 ms en Pi 5 (estimaciones, no medidas sobre hardware real).
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No dispone de generación de texto, razonamiento libre, tool calling, agentes ni vision. Es exclusivamente un clasificador de etiquetas.

## Casos de uso

- Automatización del hogar por voz o texto en francés: el modelo convierte frases como "allume le salon" en la intención correspondiente y el sistema orquestador (Home Assistant) ejecuta la acción. Adecuado por su latencia de 1,6 ms en CPU y su tamaño de 54 MB.
- Despliegue local en Raspberry Pi o mini-PC sin conexión a internet: la cuantización int8 permite ejecutar la clasificación en 140 MB de RAM, con lo que una instalación de domótica puede prescindir de servicios en la nube.
- Integración en Home Assistant vía la integración zelie: el modelo se usa como backend de reconocimiento de intenciones en el pipeline de asistente conversacional de Home Assistant.
- Filtrado previo de comandos antes de invocar modelos generativos: en arquitecturas híbridas, este clasificador rápido descarta o enruta intenciones simples antes de pasar el texto a un LLM más caro.
- Sistemas de domótica multisensorial con texto transcrito: si el usuario escribe o dicta frases (después de ASR), el clasificador puede etiquetar la intención e invocar la acción en un pipeline de extremo a extremo en tiempo real.
- Aplicaciones de accesibilidad y control por texto en hogares francófonos: personas con movilidad reducida pueden controlar dispositivos con una frase escrita sin depender de un servicio en la nube ni de un LLM grande.
- Investigación en cuantización agresiva de clasificadores compactos: el modelo sirve como referencia reproducible de cómo la int8 afecta la calibración de confianza en un clasificador de 53 clases (26 errores con confianza ≥0,85 frente a 20 del modelo completo).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente, valor `verified: false` en el model-index):

| Métrica | Valor |
|---|---|
| Exactitud (5 163 frases, 8 tests) | 98,16 % |
| F1 macro (53 intenciones) | 98,43 % |
| Frases correctas sobre 5 163 | 5 068 |
| Frases correctas sin las 311 presentes en entrenamiento (4 852) | 4 760 |
| Errores con confianza ≥0,85 hacia acciones | 26 |
| Errores con confianza ≥0,95 hacia acciones | 23 |
| Errores de seguridad | 0 |
| Mensajes reales no publicados acertados (de 228) | 223 |

Comparativa interna de la familia publicada por el autor:

| Versión | Tamaño | Tiempo/frase (x86, 4 hilos) | Exactitud | F1 macro | Errores ≥0,85 |
|---|---|---|---|---|---|
| Completo ONNX fp32 | 273 MB | 5,3 ms | 98,5 % (5 085) | 98,7 % | 20 |
| Pequeño ONNX fp32 | 216 MB | 3,5 ms | 98,3 % (5 076) | 98,5 % | 32 |
| Pequeño ONNX int8 (esta versión) | 54 MB | 1,6 ms | 98,2 % (5 068) | 98,4 % | 26 |

No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) porque el modelo no está orientado a tareas generativas.

## Requisitos de hardware

- VRAM: no requiere GPU; consume aproximadamente 140 MB de memoria con ONNX Runtime en CPU (frente a 383 MB del modelo original en fp32).
- CPU: la latencia de 1,6 ms/frase se ha medido en un procesador x86 de servidor de 12 núcleos con instrucciones VNNI y 4 hilos. No hay mediciones en x86 sin VNNI.
- Raspberry Pi: estimaciones del autor de 25-40 ms por frase en Pi 4 y 6-10 ms en Pi 5, sin medición real y sin recuento de exactitud sobre ARM (la aritmética int8 no es idéntica bit a bit).
- GPU: no es necesaria; en GPUs convencionales funcionaría vía ONNX Runtime pero no se han documentado latencias.
- Despliegue: onnxruntime en CPU es la ruta principal. Compatible con text-embeddings-inference y endpoints compatibles según los tags. El repositorio incluye un único archivo `onnx/model_int8.onnx` y `tokenizer.json`.
- No se requiere vLLM, TGI ni llama.cpp: el modelo es un clasificador de texto small, no un modelo generativo.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Exactitud (ha-intents-fr) | Licencia | Formato |
|---|---|---|---|---|---|
| distilcamembert-ha-intents-fr-small-int8 | 54 MB (int8) | No disponible | 98,2 % | MIT | ONNX int8 |
| distilcamembert-ha-intents-fr-small (fp32) | 216 MB | No disponible | 98,3 % | MIT | ONNX fp32 |
| distilcamembert-ha-intents-fr (completo, fp32) | 273 MB | No disponible | 98,5 % | MIT | ONNX fp32 |
| Otros clasificadores multilingües tipo XLM-R (fine-tuned) | No disponible | No disponible | No disponible | Variable | Variable |

No se dispone de comparativas externas con otros clasificadores de intenciones para domótica en la información suministrada. Las únicas comparaciones cuantitativas publicadas son las internas de la propia familia, recogidas arriba.

## Limitaciones y advertencias

- El modelo clasifica frases, no decide ni ejecuta acciones. El autor advierte explícitamente de que el sistema consumidor debe implementar sus propios guardarraíles (umbral de confianza, doble confirmación para acciones sensibles, lista blanca de intenciones).
- Errores con alta confianza: 26 frases con confianza ≥0,85 se clasifican hacia acciones erróneas (frente a 20 del modelo completo). Ejemplo documentado: "allume le toasteur" se confunde con `mower_start` (inicio de cortacésped).
- El modelo pequeño se equivoca más veces con confianza alta que el completo; usar solo un umbral de confianza no es suficiente para acciones sensibles como armar la alarma.
- Solo francés. No cubre otros idiomas.
- Longitud de contexto no disponible en la información proporcionada.
- La cuantización int8 no es reproducible bit a bit: el autor advierte que un único ensayo de cuantización produce diferencias de unas pocas frases entre ejecuciones int8 distintas por redondeo; no debe interpretarse un pequeño diferencial de aciertos como mejora real.
- La exactitud reportada sobre Raspberry Pi no se ha recomputado sobre ARM; la aritmética int8 no es idéntica bit a bit.
- Las latencias en x86 están medidas con VNNI; no hay datos para CPU x86 sin VNNI.
- El dataset de evaluación contiene 311 frases solapadas con el conjunto de entrenamiento; el modelo obtiene 4 760 aciertos sobre 4 852 frases no solapadas (97,9 % aproximadamente), ligeramente por debajo de la exactitud global.
- Licencia MIT: permite uso comercial con atribución de copyright y aviso de licencia; no hay restricciones de campos de uso documentadas.
- Solo 79 descargas y 0 likes en el momento de la consulta: es un modelo joven y poco adoptado, sin validación independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small-int8
- Modelo base (pequeño, fp32): https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small
- Modelo completo de la familia: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr
- Dataset ha-intents-fr: https://huggingface.co/datasets/vifhlab/ha-intents-fr
- Demo en navegador: https://huggingface.co/spaces/vifhlab/ha-intents-fr-demo
- Integración Home Assistant zelie: https://github.com/vifhlab/zelie
- Home Assistant: https://www.home-assistant.io/
- Ko-fi del autor: https://ko-fi.com/vifhlab
