# Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix

## Resumen

Gemma-4-E2B-it-Tenstorrent-Tensix es una redistribución cuantizada del modelo multimodal google/gemma-4-E2B-it, preparada por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo ni de un fine-tuning: los pesos de Google se han convertido a formatos de coma flotante en bloque (block floating point, BFP) propios del hardware Tensix, de modo que puedan cargarse directamente en las matrices de cómputo de la NPU mediante las pilas tt-metal, ttnn y tt-forge.

El repositorio empaqueta dos variantes de cuantización en carpetas separadas. La primera, bfp4-mlp, mantiene la atención en bfloat8_b y baja las capas MLP a bfloat4_b, con un tamaño empaquetado de 6,796 GB. La segunda, bfp8, deja atención y MLP en bfloat8_b y ocupa 7,556 GB. En ambos casos el LM head, los embeddings, las normas, los tensores de audio y visión y el resto de parámetros permanecen en bf16.

Su relevancia es doble: por un lado demuestra una vía práctica de cuantización BFP con impacto medido en fidelidad respecto a bf16 (KL y top-1 sobre texto en inglés y coreano), y por otro ofrece pesos listos para el ecosistema Tenstorrent, una alternativa de aceleración fuera del circuito NVIDIA/AMD. El modelo base es any-to-any (texto, imagen y audio) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (hereda la arquitectura del modelo base google/gemma-4-E2B-it; no se detalla en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4-MLP (MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16); BFP8 (atencion y MLP en bfloat8_b, resto en bf16); tambien se referencia Q4_K_M de llama.cpp como referencia comparativa |
| Idiomas soportados | no disponible (la evaluacion de fidelidad cubre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos JSON de cuantizacion por capa: quant4.json, model.safetensors.index.json); compatible con transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal any-to-any (procesa y genera texto, imagen y audio), segun el pipeline_tag y la clase de carga AutoModelForImageTextToText empleada en el ejemplo de la model card. Xylolabs no aporta entrenamiento propio: su trabajo consiste en una cuantizacion post-entrenamiento de los pesos de google/gemma-4-E2B-it a formatos de coma flotante en bloque soportados por las NPU Tensix. La herramienta utilizada es tensix-bfp-gptq (commit 5c52065), que aplica GPTQ para decidir los parametros de cuantizacion y empaqueta las matrices en layouts tiled de tt-metal.

La innovacion tecnica central es el uso de bfloat4_b y bfloat8_b, formatos BFP nativos del hardware Tensix que comparten exponente por bloque y reducen el ancho efectivo de mantisa. La model card documenta el impacto: la variante bfp4-mlp presenta una KL media de 0,12669 frente a bf16 y un top-1 del 86,22 %, mientras que bfp8 baja la KL a 0,00239 y eleva el top-1 al 98,29 %. Como referencia, un Q4_K_M generado con llama.cpp v0.9.0 sobre el mismo checkpoint alcanza una KL de 0,29329 y un top-1 del 80,25 %. Las mediciones cubren 7.968 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano) aplicando la plantilla de chat. El repositorio incluye scripts pack_tensix.py y verify_grid.py para empaquetar y verificar la ida y vuelta de los pesos en dispositivo.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat, tal como muestra el ejemplo con apply_chat_template.
- Procesamiento multimodal any-to-any: el pipeline declarado incluye imagen y audio, y la cuantizacion preserva los tensores de vision y audio en bf16.
- Razonamiento y respuesta a preguntas generales (el ejemplo de la model card es una pregunta factual sobre la capital de Francia).
- Ejecucion en transformers con dtype bfloat16 y device_map auto, lo que permite validar los pesos en GPU antes de portarlos a Tensix.
- Despliegue en NPU Tenstorrent Tensix mediante ttnn (ttnn.as_tensor, layouts TILE_LAYOUT, memoria DRAM_MEMORY_CONFIG) y las pilas tt-metal y tt-forge.
- Compatibilidad declarada con endpoints (tag endpoints_compatible) y disponibilidad de endpoints de inferencia de terceros (FriendliAI) para las variantes BFP4-MLP y BFP8.
- Soporte de tool calling, modo thinking o agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Validacion de fidelidad de cuantizacion: cargar las carpetas bfp4-mlp y bfp8 en transformers y comparar salidas contra el checkpoint bf16 de Google usando las metricas KL y top-1 documentadas, para decidir que formato cumple el umbral de calidad exigido antes de invertir en hardware Tensix.
- Despliegue en aceleradores Tenstorrent: empaquetar las matrices con pack_tensix.py y cargarlas en la NPU mediante ttnn, lo que permite servir el modelo en infraestructura no NVIDIA con los formatos nativos del silicio.
- Prototipado de asistentes multimodales en entornos con restricciones de memoria: la variante bfp4-mlp ocupa 6,796 GB empaquetados frente a 9,29 GB en bf16, lo que facilita alojar el modelo en nodos con DRAM limitada del acelerador.
- Investigacion en formatos de coma flotante en bloque: el repositorio sirve como banco de pruebas reproducible para estudiar el compromiso entre ancho de mantisa, KL y top-1 en un modelo any-to-any real, con scripts de verificacion incluidos.
- Integracion en pipelines de transformers existentes: al conservar la clase AutoModelForImageTextToText y el tokenizador, se puede sustituir el checkpoint original por la carpeta cuantizada sin reescribir el codigo de inferencia, usando device_map auto.
- Evaluacion comparativa de metodos de cuantizacion: contrastar BFP4-MLP y BFP8 de Xylolabs con el Q4_K_M de llama.cpp referenciado en la model card para seleccionar el formato segun la relacion tamano/calidad requerida.
- Servicio gestionado mediante endpoints: las variantes BFP4-MLP y BFP8 estan publicadas en FriendliAI, lo que permite probar el modelo sin disponer de hardware Tensix propio.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento son las metricas de fidelidad de cuantizacion frente a bf16, medidas sobre 7.968 posiciones de ingles y coreano:

| Formato | Tamano empaquetado (GB) | KL media a BF16 | Top-1 (%) |
|---|---|---|---|
| bfp4-mlp | 6,796 | 0,12669 | 86,22 |
| bfp8 | 7,556 | 0,00239 | 98,29 |
| BF16 (base) | 9,29 | 0 | 100 |
| Q4_K_M (llama.cpp) | 3,428 | 0,29329 | 80,25 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible de forma explicita; como referencia de tamano, los pesos empaquetados son 6,796 GB (bfp4-mlp) y 7,556 GB (bfp8), y el checkpoint bf16 base ocupa 9,29 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, con las pilas tt-metal, ttnn y tt-forge; el repositorio incluye instrucciones especificas de empaquetado y verificacion en dispositivo.
- GPU recomendadas: no disponible. El ejemplo de la model card usa device_map auto con dtype bfloat16, por lo que cualquier GPU con memoria suficiente para los pesos en bf16 puede ejecutar la validacion en transformers.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano de pesos, las variantes cuantizadas empaquetadas (6,8-7,6 GB) quedan por debajo de los 8 GB, aunque el ejemplo de carga usa bf16 y puede requerir mas memoria.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), ttnn sobre Tensix, scripts pack_tensix.py y verify_grid.py del propio repositorio, y endpoints gestionados en FriendliAI para BFP4-MLP y BFP8.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix | no disponible (deriva de gemma-4-E2B-it) | no disponible | BFP4-MLP y BFP8 para NPU Tensix | Apache 2.0 | Hugging Face, FriendliAI |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | bf16, proposito general | Apache 2.0 | Hugging Face |
| Q4_K_M de llama.cpp (referencia en la model card) | mismo checkpoint base | no disponible | Cuantizacion entera de 4 bits para CPU/GPU | Apache 2.0 (hereda) | Generado localmente con llama.cpp v0.9.0 |
| Xylolabs/gemma-4-E2B-Tenstorrent-Tensix | no disponible | no disponible | Variante no instruct del mismo port a Tensix | no disponible | Hugging Face |

La comparativa con otros modelos de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4-MLP degrada la fidelidad de forma notable: top-1 del 86,22 % frente al 100 % de bf16 y KL media de 0,12669, lo que puede traducirse en errores en tareas sensibles a la precision.
- Las metricas de fidelidad solo cubren texto en ingles y coreano (WikiText-2 y Wikipedia en coreano); no hay evaluacion de calidad en vision, audio ni en otros idiomas.
- El modelo esta pensado para hardware Tensix; ejecutarlo en GPU mediante transformers es posible pero no aprovecha los formatos BFP y pierde la ventaja de compresion del port.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma del modelo base en la informacion disponible; deben consultarse en la model card de google/gemma-4-E2B-it.
- La licencia es Apache 2.0 segun la model card del modelo base, pero el repositorio original de Google no incluye fichero LICENSE; el repositorio de Xylolabs aporta el texto estandar y un NOTICE con los cambios.
- Los scripts pack_tensix.py y verify_grid.py son herramientas de tensix-bfp-gptq redistribuidas sin modificaciones; su mantenimiento depende del proyecto original.
- El repositorio se creo y actualizo el 29 de noviembre de 2026 y no registra descargas ni likes, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante no instruct en Tensix: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/5c52065fffec88021a0703a1bfe5266e4c674711
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Endpoint BFP4-MLP en FriendliAI: https://friendli.ai/models/Xylolabs/gemma-4-E2B-it-Tensix-BFP4-MLP
- Endpoint BFP8 en FriendliAI: https://friendli.ai/models/Xylolabs/gemma-4-E2B-it-Tensix-BFP8
- Informe tecnico de Gemma 4 (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
