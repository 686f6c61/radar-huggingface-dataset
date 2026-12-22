# vifhlab/distilcamembert-ha-intents-fr-int8

## Resumen

`distilcamembert-ha-intents-fr-int8` es la versión cuantizada en INT8 de un clasificador de intenciones en francés para domótica, desarrollado por vifhlab y pensado para integrarse en Home Assistant sin depender de la nube. A partir de una frase libre del usuario, el modelo la asigna a una de 53 intenciones (encender luces, cerrar persianas, armar la alarma, etc.). Está construido sobre una destilación de Camembert y se distribuye como un único archivo ONNX de 69 MB ejecutable en CPU mediante ONNX Runtime.

Su relevancia práctica radica en el compromiso entre tamaño, latencia y precisión: frente al modelo original en fp32 (273 MB, 5,5 ms por frase), esta versión ocupa cuatro veces menos (69 MB) y tarda aproximadamente la mitad (2,8 ms por frase en un servidor x86 de 12 núcleos con VNNI y 4 hilos), perdiendo solo 5 aciertos sobre 5 022 frases de test (98,05 % de exactitud y 98,3 % de F1 macro). El modelo está publicado con licencia MIT, lo que permite uso comercial y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de Camembert (destilado, `distilcamembert`), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca `input_ids` a 64 tokens) |
| Tipos de cuantizacion | INT8 dinámica (escala por canal) con ONNX Runtime `quantize_dynamic` |
| Idiomas soportados | fr (francés) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_int8.onnx`), tokenizer.json, config.json |

## Arquitectura y entrenamiento

El modelo es la versión cuantizada de `vifhlab/distilcamembert-ha-intents-fr`, un clasificador de secuencias basado en una destilación de Camembert (familia RoBERTa adaptada al francés). La cuantización se aplicó con `quantize_dynamic` de ONNX Runtime: tanto las matrices de pesos como las proyecciones de embeddings pasan a enteros con una escala por canal, lo que según la model card es imprescindible para no perder la mitad de los aciertos. No se realizó búsqueda de hiperparámetros de cuantización: la model card indica que se hizo un único intento, sin seleccionar según los tests.

Los datos de entrenamiento originales pertenecen al dataset `vifhlab/ha-intents-fr`, con 53 intenciones de domótica. El conjunto de evaluación citado en el model-index incluye siete conjuntos de test con un total de 5 022 frases, de las cuales 311 también aparecen en el entrenamiento (la model card reporta métricas separadas con y sin esas frases). No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre si hubo ajuste con RLHF o DPO; el modelo base es un clasificador, no un generador.

## Capacidades

- Clasificación de texto en francés en 53 intenciones de domótica (acciones sobre luces, persianas, climatización, alarmas, etc.).
- Salida de logits por clase, convertibles en probabilidades mediante softmax; el ejemplo de la model card muestra una confianza de 0,99 para "ferme les volets de la chambre" → `close`.
- Inferencia en CPU con ONNX Runtime, sin GPU ni servicios en la nube.
- Integración con Home Assistant mediante la integración `vifhlab/assist-fr-offline`.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador.
- Capacidad multilingüe limitada al francés.

## Casos de uso

- Asistente de voz local en Home Assistant: el modelo clasifica la transcripción de una frase en francés y devuelve la intención para que la integración ejecute la acción, sin enviar audio ni texto a servicios externos.
- Automatización de hogar en Raspberry Pi: con 69 MB y unos 156 MB de memoria total con ONNX Runtime, cabe en un Pi 4 o Pi 5 y permite domótica offline con latencias estimadas de 40-60 ms (Pi 4) o 9-15 ms (Pi 5) por frase.
- Enrutado de comandos en un pipeline de voz a acción: al ser un clasificador ligero, puede colocarse delante de un sistema de ejecución de acciones para decidir qué skill o servicio invocar.
- Clasificación por lotes de registros de interacciones domóticas: procesar miles de frases registradas para etiquetarlas por intención y analizar patrones de uso.
- Filtro previo de seguridad en sistemas de domótica: usar la confianza del softmax para descartar o derivar a revisión humana las frases con probabilidad baja antes de ejecutar acciones sensibles (la model card advierte que el modelo puede equivocarse con confianza alta, por lo que se necesitan guardas adicionales).
- Demo interactiva en navegador: el autor publica un Space de Hugging Face que permite probar el clasificador sin instalar nada, útil para validar la cobertura de intenciones antes de desplegar.
- Integración en aplicaciones de terceros: al ser un único archivo ONNX con dependencias mínimas (`onnxruntime`, `tokenizers`, `numpy`, `huggingface_hub`), puede embeberse en servicios Python o en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Exactitud | 98,05 % |
| F1 macro (53 intenciones) | 98,3 % |
| Frases correctas sobre 5 022 | 4 924 (98,0 %) |
| Frases correctas excluyendo las 311 presentes en entrenamiento | 4 616 sobre 4 711 |
| Mensajes reales no publicados (228) | 220 correctos |

Comparación con el modelo original en fp32, según la model card:

| Metrica | Original (fp32) | Esta version (int8) |
|---|---|---|
| Tamano | 273 MB | 69 MB |
| Tiempo por frase | 5,5 ms | 2,8 ms |
| Frases correctas / 5 022 | 4 929 (98,1 %) | 4 924 (98,0 %) |
| F1 macro (53 intenciones) | 98,4 % | 98,3 % |
| Errores de seguridad | 2 | los 2 mismos |
| Mensajes reales no publicados / 228 | 225 | 220 |

Las mediciones de latencia se hicieron frase a frase en un procesador x86 de servidor de 12 núcleos con instrucciones VNNI y 4 hilos; no hay mediciones en x86 sin VNNI ni en ARM real.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime: el archivo `onnx/model_int8.onnx` ocupa 69 MB y el proceso completo ronda los 156 MB de memoria en Raspberry Pi (frente a 383 MB del modelo fp32).
- GPU: no es necesaria; el modelo está pensado para ejecución en CPU. No se han publicado requisitos de VRAM.
- Consumer GPU: irrelevante en la práctica, ya que el caso de uso es CPU; no hay datos de rendimiento en GPU.
- Despliegue: ONNX Runtime (CPUExecutionProvider), con dependencias `onnxruntime`, `tokenizers`, `numpy` y `huggingface_hub`. La model card no menciona vLLM, llama.cpp, Ollama ni TGI; el pipeline es `text-classification`.
- Latencia estimada: 2,8 ms por frase en servidor x86 con VNNI y 4 hilos; 40-60 ms en Raspberry Pi 4 y 9-15 ms en Raspberry Pi 5 (estimaciones del autor, no medidas en hardware real).
- Nota de uso: para clasificar varias frases a la vez hay que aplicar una máscara de atención con 0 en el relleno; el ejemplo de la model card trunca a 64 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vifhlab/distilcamembert-ha-intents-fr-int8` | no disponible | no disponible | 98,05 % exactitud, 98,3 % F1 macro (53 intenciones) | MIT | Hugging Face, ONNX |
| `vifhlab/distilcamembert-ha-intents-fr` (fp32) | no disponible | no disponible | 98,1 % exactitud, 98,4 % F1 macro | MIT | Hugging Face, ONNX |
| Otros clasificadores de intenciones en francés para domótica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo clasifica frases, no decide acciones: la model card advierte explícitamente de que puede equivocarse con confianza alta, incluso hacia acciones sensibles como armar la alarma. El programa que lo use debe añadir sus propias guardas de seguridad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea; la model card reporta 23 frases mal clasificadas hacia una acción con confianza ≥ 0,85 y 18 con confianza ≥ 0,95.
- En mensajes reales no publicados (228 frases) la exactitud baja a 220/228, un diferencial mayor que en el conjunto de test.
- La cuantización se hizo en un único intento; pequeñas variaciones de redondeo pueden cambiar la respuesta de unas pocas frases entre versiones int8.
- El cálculo int8 en ARM no es idéntico bit a bit al de x86; los aciertos no se han recalculado en Raspberry Pi.
- Solo francés; no hay soporte multilingüe.
- Licencia MIT: permite uso comercial, modificación y redistribución, con la obligación de mantener el aviso de copyright.
- No hay datos de rendimiento en GPU ni de longitud de contexto máxima más allá del truncado a 64 tokens del ejemplo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-int8
- Modelo base (fp32): https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr
- Demo en navegador: https://huggingface.co/spaces/vifhlab/ha-intents-fr-demo
- Integración Home Assistant: https://github.com/vifhlab/assist-fr-offline
- Dataset: https://huggingface.co/datasets/vifhlab/ha-intents-fr
- Home Assistant: https://www.home-assistant.io/
- Apoyo al autor: https://ko-fi.com/vifhlab
