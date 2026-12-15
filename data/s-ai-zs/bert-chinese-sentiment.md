# s-ai-zs/bert-chinese-sentiment

## Resumen

`s-ai-zs/bert-chinese-sentiment` es un modelo de clasificacion de texto en chino para analisis de sentimiento, obtenido al afinar `google-bert/bert-base-chinese` sobre el dataset ChnSentiCorp de resenas hoteleras. Lo publica el usuario `s-ai-zs` bajo licencia Apache 2.0 y esta pensado para inferencia ligera en navegador mediante transformers.js, ya que distribuye una version ONNX cuantizada en int8 de 103 MB.

El modelo resuelve un problema acotado y bien definido: clasificar texto en chino como positivo o negativo. Su relevancia practica no esta en el rendimiento bruto, sino en la combinacion de tamano reducido, formato ONNX y soporte directo de transformers.js, lo que permite ejecutar analisis de sentimiento en cliente sin backend ni GPU. El autor reporta un 92,79% de exactitud y un F1 de 94,69% en el conjunto de prueba.

Al tratarse de un modelo derivado de BERT base con 110 millones de parametros, su ventana de contexto y su alcance linguistico estan limitados por el modelo base: chino, con contexto de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) |
| Parametros totales | 110 millones (heredados de bert-base-chinese; no disponible en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (estandar de BERT base; no disponible en la model card) |
| Tipos de cuantizacion | int8 dinamica (ONNX cuantizado, 103 MB) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX cuantizado (`onnx/model_quantized.onnx`), config.json y tokenizer JSON; el repo pesa 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-chinese`, un transformer encoder-only de 12 capas y 110 millones de parametros preentrenado por Google en chino. Sobre esa base se realizo un ajuste supervisado de clasificacion binaria durante 3 epocas usando el dataset `dirtycomputer/ChnSentiCorp_htl_all`, compuesto por 7765 resenas de hoteles etiquetadas como positivas o negativas.

No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales, lo cual es coherente con un fine-tuning clasico de clasificacion. La innovacion practica del repositorio es la exportacion a ONNX con cuantizacion dinamica int8, que reduce el peso a 103 MB y habilita la ejecucion en navegador con transformers.js usando `dtype: "q8"`.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en texto en chino.
- Inferencia en navegador mediante transformers.js con el modelo ONNX cuantizado.
- Ejecucion en CPU sin GPU, gracias al formato ONNX int8.
- Integracion directa con el pipeline `text-classification` de transformers.js.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidad multilingue limitada al chino; no se reporta soporte para otros idiomas.

## Casos de uso

- Analisis de resenas hoteleras en chino: el modelo fue afinado especificamente sobre ChnSentiCorp, por lo que clasifica resenas de hoteles con alta precision (95,59% reportado) en un escenario identico al de entrenamiento.
- Moderacion de comentarios en plataformas chinas: permite filtrar opiniones negativas en tiempo real ejecutando el modelo en el navegador del usuario o en un servicio ligero sin GPU.
- Analisis de sentimiento en encuestas y formularios: con 512 tokens de contexto, procesa respuestas abiertas de clientes en chino y agrega polaridad a nivel de documento.
- Clasificacion en el cliente con transformers.js: al distribuir un ONNX int8 de 103 MB, se puede integrar en una web para analizar texto localmente sin enviar datos a un servidor, util por privacidad.
- Monitorizacion de reputacion de marca: procesa lotes de menciones o resenas en chino y agrega sentimiento para paneles de seguimiento.
- Preetiquetado en pipelines de anotacion: sirve como clasificador inicial para etiquetar grandes volumenes de texto en chino antes de revision humana, reduciendo el coste de anotacion.
- Filtrado de feedback en soporte al cliente: clasifica tickets o mensajes en chino para priorizar los negativos en colas de atencion.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (conjunto de prueba de ChnSentiCorp):

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 92,79% |
| Precision | 95,59% |
| Recall | 93,80% |
| F1 | 94,69% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: practicamente nula en la version ONNX int8 (103 MB de pesos); en FP32 el modelo base BERT ocupa aproximadamente 440 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo RTX 3060 o superior) acelera la inferencia, pero no es necesaria.
- Cabe en cualquier GPU consumer y tambien en navegador mediante transformers.js con `dtype: "q8"`.
- Opciones de despliegue: transformers.js (documentado por el autor), ONNX Runtime, y en general cualquier runtime compatible con ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| s-ai-zs/bert-chinese-sentiment | 110 M (BERT base) | 512 tokens | Apache 2.0 | ONNX int8 | Fine-tune en ChnSentiCorp, F1 94,69% |
| google-bert/bert-base-chinese | 110 M | 512 tokens | Apache 2.0 | safetensors/PyTorch | Modelo base sin afinado de sentimiento |
| Modelos de sentimiento chino basados en RoBERTa-wwm | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Dominio restringido: el fine-tuning se hizo solo sobre resenas de hoteles; el rendimiento en otros dominios (redes sociales, productos, noticias) puede degradarse y no esta medido.
- Riesgo de alucinacion no aplica como tal (es un clasificador, no genera texto), pero si puede producir falsos positivos y falsos negativos en textos ambiguos, ironicos o con negaciones.
- Contexto limitado a 512 tokens: textos mas largos se truncan y pueden perder informacion relevante para la polaridad.
- Solo chino: no se reporta soporte para otros idiomas; el tokenizador y el preentrenamiento son especificos de chino.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribucion correspondientes.
- El repo tiene 0 descargas y 1 like en el momento de la consulta; es un modelo reciente y poco validado por la comunidad, por lo que se recomienda evaluarlo en el dominio propio antes de produccion.
- La cuantizacion int8 puede introducir una ligera perdida de precision frente al modelo en FP32; no se reporta la diferencia exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ai-zs/bert-chinese-sentiment
- Demo en Space: https://huggingface.co/spaces/s-ai-zs/chinese-sentiment-bert
- Modelo base: https://huggingface.co/google-bert/bert-base-chinese
- Dataset: https://huggingface.co/datasets/dirtycomputer/ChnSentiCorp_htl_all
- Libreria transformers.js: https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2
