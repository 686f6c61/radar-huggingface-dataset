# vifhlab/distilcamembert-ha-intents-fr-int8

## Resumen

`vifhlab/distilcamembert-ha-intents-fr-int8` es la versión cuantizada en int8 de un clasificador de intenciones en francés para domótica, desarrollado por vifhlab y pensado para pilotar Home Assistant con frases libres sin depender de la nube. El modelo clasifica una frase de usuario en una de 53 intenciones (por ejemplo, cerrar persianas o armar la alarma), lo que permite a un sistema domótico traducir lenguaje natural en acciones.

Está construido sobre `distilcamembert-ha-intents-fr` (familia CamemBERT destilada) y se distribuye como un único archivo ONNX de 69 MB que se ejecuta en CPU con ONNX Runtime. Frente al modelo original en fp32 (273 MB), la versión int8 es cuatro veces más pequeña y aproximadamente dos veces más rápida (2,6 ms por frase frente a 5,3 ms en un servidor x86 de 12 núcleos con VNNI y 4 hilos), con una pérdida mínima de precisión: 98,37 % de exactitud y 98,54 % de F1 macro sobre 5 163 frases de prueba.

Su relevancia ahora es práctica: demuestra que un clasificador de intenciones específico de dominio puede ejecutarse localmente en hardware modesto, incluido un Raspberry Pi, con licencia MIT y sin servicios externos, lo que encaja con la filosofía de privacidad de Home Assistant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de CamemBERT destilado (clasificación de secuencias), exportado a ONNX y cuantizado dinámicamente en int8 |
| Parametros totales | No disponible (el repositorio ocupa 0,1 GB; archivo ONNX int8 de 69 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como máximo del modelo; el ejemplo de uso trunca la entrada a 64 tokens (`ids[:64]`) |
| Tipos de cuantizacion | int8 (cuantización dinámica con `quantize_dynamic` de ONNX Runtime); el modelo base se publica en fp32 |
| Idiomas soportados | Francés (fr) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_int8.onnx`), con `tokenizer.json` y `config.json` en el repositorio |

## Arquitectura y entrenamiento

El modelo es la versión int8 de `vifhlab/distilcamembert-ha-intents-fr`, un clasificador de intenciones basado en una variante destilada de CamemBERT, la familia de encoders BERT preentrenados para francés. La tarea es clasificación de texto con 53 etiquetas de intención orientadas a Home Assistant (etiquetas como `close`, según el ejemplo de la model card). El repositorio base declara el dataset `vifhlab/ha-intents-fr` como origen de datos.

La cuantización se realizó con cuantización dinámica de ONNX Runtime (`quantize_dynamic`), pasando matrices de pesos y embeddings a int8. Según el autor, se hizo un único intento de cuantización sin seleccionar según resultados de test, y la respuesta difiere de la del modelo original en 35 de las 5 163 frases, en ambos sentidos. El modelo declara la versión v1.1 (26 de diciembre de 2026); la v1.0 sigue accesible con `revision="v1.0"`. No hay información disponible sobre volumen de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación de intenciones en francés en 53 categorías de domótica (acciones como cerrar persianas, armar la alarma u otras operaciones sobre Home Assistant).
- Clasificación de una frase libre a una etiqueta de intención con puntuación de confianza (softmax sobre los logits), en un solo paso y sin generación de texto.
- Ejecución local en CPU con ONNX Runtime, con solo cuatro dependencias: `onnxruntime`, `tokenizers`, `numpy` y `huggingface_hub`.
- Procesamiento por lotes posible, aunque requiere máscara de atención a 0 sobre el relleno para no alterar las respuestas.
- Compatible con text-embeddings-inference y con endpoints compatibles, según los tags del repositorio.
- Integración directa con la integración de Home Assistant publicada por el autor (`github.com/vifhlab/zelie`).
- Demostración interactiva en el navegador vía Hugging Face Spaces (`vifhlab/ha-intents-fr-demo`).
- No dispone de generación de texto, razonamiento multi-paso, tool calling, visión ni audio.

## Casos de uso

- Control por voz o texto de Home Assistant: el modelo recibe la transcripción de una frase en francés y devuelve la intención más probable; la integración zelie la traduce en una acción domótica concreta. Es adecuado porque las 53 etiquetas cubren las operaciones habituales y la inferencia (2,6 ms por frase en CPU x86) permite respuesta sensiblemente instantánea.
- Automatización local sin nube: al ejecutarse como ONNX en CPU con 69 MB de archivo y alrededor de 156 MB de memoria con ONNX Runtime, cabe en un servidor doméstico, NAS o Raspberry Pi (40-60 ms estimados por frase en Pi 4, 9-15 ms en Pi 5), manteniendo los comandos del hogar dentro de la red local.
- Enrutado previo en un asistente conversacional: como clasificador barato de primera etapa para decidir si una frase es un comando domótico antes de invocar un LLM más grande o un sistema de reglas. La latencia y el tamaño reducidos lo hacen apto para descartar rápido entradas irrelevantes.
- Filtrado y moderación de comandos sensibles: el par (intención, confianza) puede alimentar reglas de seguridad, por ejemplo exigir confirmación cuando la intención es armar una alarma. El autor documenta 19 frases mal clasificadas con confianza de al menos 0,85, lo que justifica añadir guardas en la aplicación.
- Prototipado y evaluación de datasets de intenciones: el modelo sirve como línea base rápida para medir nuevas frases o intenciones en francés antes de entrenar un clasificador propio sobre el dataset `vifhlab/ha-intents-fr`.
- Demo y pruebas en navegador sin infraestructura: el Space `ha-intents-fr-demo` permite probar el modelo desde el navegador, útil para validar el comportamiento con frases reales de un hogar antes de desplegarlo.
- Clasificación por lotes de registros de comandos: gracias a ONNX y a la inferencia en CPU, se pueden procesar históricos de frases offline (respetando la máscara de relleno en lotes) para analizar qué intenciones usa más cada usuario.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados externamente). Evaluación sobre el split de test de `vifhlab/ha-intents-fr` (8 conjuntos de prueba, 5 163 frases):

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 98,37 % |
| F1 macro (53 intenciones) | 98,54 % |

Comparación declarada por el autor entre el modelo base en fp32 y esta versión int8:

| Metrica | Modelo original (ONNX fp32) | Esta version (int8) |
|---|---|---|
| Tamano | 273 MB | 69 MB |
| Tiempo por frase | 5,3 ms | 2,6 ms |
| Frases correctas sobre 5 163 | 5 085 (98,5 %) | 5 079 (98,4 %) |
| Sin las 311 frases también presentes en entrenamiento | 4 777 de 4 852 | 4 772 de 4 852 |
| F1 macro (53 intenciones) | 98,7 % | 98,5 % |
| Frases mal clasificadas hacia una acción con confianza >= 0,85 | 20 | 19 |
| Las mismas con confianza >= 0,95 | 18 | 16 |
| Errores de seguridad | 0 | 0 |
| Mensajes reales no publicados (sobre 228) | 225 | 223 |

Los tiempos se midieron frase a frase en un procesador de servidor x86 de 12 núcleos con instrucciones VNNI y 4 hilos; no se realizaron mediciones en x86 sin VNNI ni en un Raspberry Pi real. En Pi 4 se estiman 40-60 ms por frase y en Pi 5, 9-15 ms, sin reunir las frases correctas en ARM. No hay más benchmarks publicados (MMLU, HumanEval, GSM8K y similares no aplican a un clasificador de este tipo).

## Requisitos de hardware

- VRAM para GPU: no disponible; el modelo está orientado a CPU con ONNX Runtime y no se han publicado requisitos de VRAM.
- Memoria en CPU: aproximadamente 156 MB de RAM con ONNX Runtime para la versión int8, frente a 383 MB del modelo original fp32.
- GPU recomendadas: no disponible; no es el escenario previsto. No se indica ni una GPU concreta.
- Cabe en hardware de consumo y embebido: sí, según el autor cabe en Raspberry Pi (estimaciones de 40-60 ms por frase en Pi 4 y 9-15 ms en Pi 5), además de PC y servidores x86 convencionales.
- Despliegue: ONNX Runtime en Python (`CPUExecutionProvider` en el ejemplo), integración de Home Assistant (zelie), y compatibilidad declarada con text-embeddings-inference y endpoints compatibles. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 2,6 ms por frase (una a una) en x86 de 12 núcleos con VNNI y 4 hilos; no se publica throughput agregado por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vifhlab/distilcamembert-ha-intents-fr-int8 | No disponible (ONNX de 69 MB) | No disponible; ejemplo con truncado a 64 tokens | Exactitud 98,37 %, F1 macro 98,54 % (5 163 frases, 53 intenciones) | MIT | Hugging Face, 205 descargas, 0 likes |
| vifhlab/distilcamembert-ha-intents-fr (ONNX fp32) | No disponible (ONNX de 273 MB) | No disponible | 5 085 de 5 163 frases correctas (98,5 %), F1 macro 98,7 % | MIT | Hugging Face |
| Otros clasificadores de intenciones en francés | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos alternativos comparables de la misma categoría con datos verificables; la única comparación documentada es con el modelo base fp32 del propio autor.

## Limitaciones y advertencias

- El modelo solo clasifica frases; no decide ni ejecuta acciones. El programa que lo use debe aplicar sus propios mecanismos de seguridad. El autor advierte explícitamente de que puede equivocarse con confianza alta, incluso hacia acciones sensibles como armar la alarma.
- Se documentan 19 frases clasificadas erróneamente hacia una acción con confianza de al menos 0,85 (16 con confianza de al menos 0,95), por lo que el umbral de confianza por sí solo no evita errores.
- Solo soporta francés; no está validado para otros idiomas.
- La cuantización int8 cambia la respuesta en 35 de 5 163 frases respecto al modelo fp32, en ambos sentidos. Se hizo un único intento de cuantización sin selección por resultados, y pequeñas diferencias entre versiones int8 son efecto de redondeo.
- En ARM (Raspberry Pi) el cálculo int8 no es idéntico bit a bit al de x86 y las cifras de acierto no se han recalculado sobre esa arquitectura; las latencias en Pi son estimaciones, no mediciones reales.
- El truncado a 64 tokens en el ejemplo de uso implica que frases más largas pueden perder información; el comportamiento más allá de esa longitud no está documentado.
- En inferencia por lotes es obligatorio usar máscara de atención a 0 sobre el relleno; de lo contrario cambian las respuestas.
- Licencia MIT: permite uso comercial y modificación con atribución; no se indican restricciones adicionales en la información disponible.
- Los benchmarks declarados están marcados como no verificados; los resultados sobre mensajes reales no publicados (228 mensajes) también los reporta el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-int8
- Modelo base (fp32): https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr
- Dataset: https://huggingface.co/datasets/vifhlab/ha-intents-fr
- Demo en navegador: https://huggingface.co/spaces/vifhlab/ha-intents-fr-demo
- Integración de Home Assistant: https://github.com/vifhlab/zelie
- Página de apoyo del autor: https://ko-fi.com/vifhlab
- Home Assistant: https://www.home-assistant.io/
