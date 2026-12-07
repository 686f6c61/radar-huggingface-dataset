# wiklif/Bielik-Minitron-7B-RAG

## Resumen

Bielik-Minitron-7B-RAG es un ajuste fino supervisado del modelo polaco speakleash/Bielik-Minitron-7B-v3.0-Instruct, publicado por el usuario independiente wiklif. El modelo está especializado en una única tarea: responder en polaco a preguntas a partir de fragmentos de documentos proporcionados por un recuperador, citando las fuentes en el formato `[ID:n]` y rechazando explícitamente la respuesta cuando los documentos no contienen la información solicitada. Se desarrolló como componente generativo del sistema RAG de código abierto Wawelsky Dragon.

El ajuste se realizó con LoRA de rango 16 y los pesos se fusionaron posteriormente en el modelo base, que cuenta con 7.477.727.232 parámetros en formato bf16 (unos 14 GB). La relevancia del modelo radica en que demuestra que un modelo de 7B ajustado específicamente para RAG puede igualar estadísticamente a gpt-4.1-mini en su tarea objetivo (79,4% frente a 81,0% de acierto en 462 preguntas, diferencia no significativa según la prueba de McNemar), manteniendo todo el procesamiento en local y sin enviar documentos a servicios externos.

El modelo está pensado para despliegues on-premise en entornos con requisitos de privacidad, y su autor publica además una versión cuantizada en GGUF que permite ejecutar toda la pila RAG (modelo, embedder y OCR) en una única GPU de consumo de 16 GB. Es un ajuste comunitario independiente, no una publicación oficial de SpeakLeash.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, según tag `llama`) |
| Parámetros totales | 7.477.727.232 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (pesos originales); GGUF de 4 bits (4,5 GB) y 8 bits en repo separado |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado en 4 shards, 14 GB); adaptador LoRA en `adapter/` (178 MB, rango 16) |

## Arquitectura y entrenamiento

El modelo parte de Bielik-Minitron-7B-v3.0-Instruct, un transformer decoder-only de aproximadamente 7.500 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA de rango 16 orientado exclusivamente a la tarea de question answering sobre documentos con citación de fuentes. Los pesos del adaptador se fusionaron en el modelo base, dando lugar a los safetensors publicados; el adaptador original se conserva por separado para poder cargarlo junto al modelo base en vLLM mediante `--lora-modules`.

El entrenamiento utilizó el dataset wiklif/wawelsky-dragon-rag-pl. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de que las preguntas de evaluación se construyeron sobre documentos en ocho formatos (anuario estadístico en PDF, tablas, escaneos, hojas de cálculo, informes, sentencias judiciales, un documento en inglés y prosa). El modelo está ajustado a un formato de prompt muy concreto: un mensaje de sistema con el conocimiento y las reglas, y un mensaje de usuario con la pregunta, todo en polaco. Fuera de ese formato, el comportamiento degrada al del modelo base o empeora.

## Capacidades

- Generación de respuestas en polaco fundamentadas exclusivamente en los fragmentos de documento incluidos en el contexto.
- Citación de fuentes en el formato `[ID:n]`, vinculando cada afirmación al fragmento correspondiente.
- Rechazo explícito cuando los documentos no contienen la respuesta, comportamiento entrenado y evaluado como respuesta correcta en el conjunto de control.
- Question answering sobre documentos heterogéneos: PDF, escaneos, hojas de cálculo, informes, sentencias judiciales y prosa.
- Capacidad de trabajar con documentos en inglés dentro de un contexto en polaco (un documento de prueba estaba en inglés).
- No dispone de tool calling ni function calling documentado.
- No dispone de modo de razonamiento extendido ni de etiquetas think documentadas.
- No dispone de capacidades de visión ni audio.
- Capacidades multilingües limitadas al polaco como idioma de trabajo.

## Casos de uso

- Asistencia interna sobre normativa: desplegar el modelo en un servidor propio para responder consultas de empleados sobre actas legales y reglamentos, con citas verificables a los artículos concretos y rechazo cuando la norma no cubre la pregunta.
- Gestión documental en administración pública: responder preguntas sobre anuarios estadísticos y tablas de Statistics Poland manteniendo los documentos dentro de la infraestructura de la organización, algo crítico cuando los datos no pueden salir del país.
- Análisis de informes financieros: consultar informes del banco central polaco (National Bank of Poland) y obtener respuestas con referencia al fragmento exacto, útil para equipos de cumplimiento y análisis regulatorio.
- Búsqueda sobre jurisprudencia: indexar sentencias judiciales y permitir consultas en lenguaje natural con citación de la sentencia y el pasaje relevantes, reduciendo el tiempo de revisión manual.
- Despliegue on-premise con requisitos de soberanía del dato: al ejecutarse íntegramente en local (14 GB en bf16, o 4,5 GB en GGUF de 4 bits), encaja en entornos donde está prohibido enviar documentos a APIs externas.
- Integración en pipelines RAG existentes: el adaptador LoRA puede cargarse en vLLM junto al modelo base, lo que permite servir varias variantes sin duplicar los pesos completos y facilita el enrutado por tarea.
- Evaluación comparativa de stacks RAG: el dataset de preguntas, respuestas de referencia y respuestas de los modelos está publicado, lo que permite reproducir la evaluación y comparar recuperadores o generadores sobre la misma base.

## Benchmarks y rendimiento

La evaluación se realizó sobre el sistema completo (recuperador PolDense-400M con 10 fragmentos, respuesta a temperatura 0 y juez automático DeepSeek V4.1 Flash), no sobre el modelo aislado. Conjunto total de 462 preguntas.

| Modelo | Total (462) | Conjunto principal (293) | Conjunto nuevo (108) | Conjunto de control (61) |
|---|---|---|---|---|
| gpt-4.1-mini (API) | 81,0% | 84,6% | 75,9% | 72,1% |
| Bielik-Minitron-7B-RAG | 79,4% | 83,3% | 74,1% | 70,5% |
| Qwen3.5-9B | 77,7% | 80,2% | 75,0% | 70,5% |
| Bielik-11B-v3.1-Instruct | 73,4% | 76,8% | 68,5% | 65,6% |
| Gemma 4 E4B | 68,8% | 70,6% | 65,7% | 65,6% |
| Bielik-Minitron-7B-v3.0-Instruct (base) | 67,1% | 70,0% | 62,0% | 62,3% |

Prueba de McNemar sobre respuestas emparejadas (preguntas a favor de este modelo : a favor del otro):

| Frente a | Resultado | p |
|---|---|---|
| gpt-4.1-mini | 18 : 25 | 0,36 |
| Qwen3.5-9B | 31 : 23 | 0,34 |
| Bielik-11B-v3.1-Instruct | 38 : 10 | < 0,001 |
| Gemma 4 E4B | 60 : 11 | < 0,001 |
| Modelo base (169 preguntas de los conjuntos nuevo y de control) | 24 : 6 | 0,001 |

Por dominio en los conjuntos nuevo y de control: actas legales 47/56 (gpt-4.1-mini 47/56), informes del banco central 29/35 (29/35), anuarios estadísticos 47/78 (50/78).

En la versión GGUF, sobre las mismas 462 preguntas, el archivo de 4 bits obtiene 366 respuestas correctas y el de 8 bits 367, frente a 367 del modelo en bf16. La versión fusionada se comprobó por separado sobre las 293 preguntas del conjunto principal: 244 correctas frente a 243 del adaptador, con 246 de 293 respuestas idénticas carácter a carácter.

## Requisitos de hardware

- VRAM estimada: unos 14 GB en bf16 para los pesos, más el espacio de contexto y la caché KV; aproximadamente 4,5 GB en GGUF de 4 bits y en torno a 8 GB en GGUF de 8 bits.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para bf16 sin problemas; RTX 4080, 4070 Ti Super o cualquier GPU de 16 GB para la versión de 4 bits.
- Cabe en GPU de consumo: sí. El autor confirma que toda la pila (este modelo, el embedder PolDense-400M y el OCR Xiaomi-OCR-0) se ejecutó en una única GPU de consumo de 16 GB con los archivos GGUF.
- Opciones de despliegue: vLLM (con el adaptador LoRA cargado junto al modelo base mediante `--lora-modules`, o con los pesos fusionados), llama.cpp con los archivos GGUF, y text-generation-inference según los tags del repositorio. Compatible con endpoints.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acierto RAG (462) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-Minitron-7B-RAG | 7,5B | no disponible | 79,4% | Apache 2.0 | Hugging Face, pesos abiertos y GGUF |
| Bielik-Minitron-7B-v3.0-Instruct | 7,5B | no disponible | 67,1% | no disponible | Hugging Face |
| Bielik-11B-v3.1-Instruct | 11B | no disponible | 73,4% | no disponible | Hugging Face |
| Qwen3.5-9B | 9B | no disponible | 77,7% | no disponible | Hugging Face |
| gpt-4.1-mini | no disponible | no disponible | 81,0% | propietaria | solo API |

La comparación relevante es frente al modelo base: el ajuste aporta 12,3 puntos porcentuales en el conjunto total y la mejora es estadísticamente significativa (p = 0,001). Frente a gpt-4.1-mini y Qwen3.5-9B las diferencias no son significativas, mientras que frente a Bielik-11B-v3.1-Instruct y Gemma 4 E4B la ventaja sí lo es.

## Limitaciones y advertencias

- Dependencia estricta del formato de prompt: el modelo espera un mensaje de sistema con el conocimiento y las reglas seguido de la pregunta del usuario, todo en polaco. Con otra disposición se comporta como el modelo base o peor, por lo que es imprescindible respetar el formato exacto documentado en la model card y el ejemplo `examples/wd_prompt_example.json`.
- Idioma: solo está validado para polaco. No hay datos sobre su comportamiento en castellano u otros idiomas.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de un modelo entrenado principalmente con corpus polacos, hereda los sesgos de ese material.
- Riesgo de alucinación: aunque el modelo está entrenado para rechazar cuando la respuesta no está en los documentos, la evaluación se hizo con un juez automático y una sola ejecución por modelo, sin validación humana.
- Evaluación limitada: una única ejecución por modelo, juez basado en un modelo de lenguaje, y Qwen3.5-9B y Gemma 4 E4B evaluados sin modo de razonamiento. El conjunto principal se usó para seleccionar versiones del adaptador, por lo que es el menos imparcial de los tres.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base conserva sus propios términos, que conviene verificar antes de un despliegue en producción.
- Es un ajuste comunitario independiente, no respaldado por SpeakLeash; no debe presentarse como versión oficial de la familia Bielik.
- El tamaño del repositorio (15,1 GB) incluye pesos fusionados y adaptador; conviene descargar solo lo necesario según el modo de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiklif/Bielik-Minitron-7B-RAG
- Versión GGUF: https://huggingface.co/wiklif/Bielik-Minitron-7B-RAG-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/wiklif/wawelsky-dragon-rag-pl
- Modelo base: https://huggingface.co/speakleash/Bielik-Minitron-7B-v3.0-Instruct
- Sistema RAG Wawelsky Dragon: https://github.com/lrozewicz/wawelsky-dragon
- Modelo de embeddings del recuperador: https://huggingface.co/OPI-PIB/PolDense-400M
