# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un fine-tune abliterado del modelo multimodal DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicado por el usuario Xylolabs (modificado por `hletrd` segun la model card). El objetivo del modelo es eliminar los mecanismos de rechazo y alineacion de seguridad del modelo base mediante ortogonalizacion direccional sobre las capas L8 a L39, manteniendo intactos el codificador de vision, las tres capas MTP (multi-token prediction) y las tablas Engram del modelo original.

Se distribuye en formato safetensors con cuantizacion mixta FP8 y MXFP4, ocupando 510,30 GB repartidos en 48 shards. El pipeline declarado es `image-text-to-text`, por lo que conserva capacidad de entrada de imagen y texto. La relevancia actual radica en que ofrece una variante sin censura de un modelo frontier de codigo y agentes, con una divergencia medida frente al original (KL medio de 0,0384) y una caida de HarmBench del 85,5 % al 0,5 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (deepseek_v41), con capas MTP y tablas Engram; detalles completos no disponibles |
| Parametros totales | No disponible (el recuento de parametros esta sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 y MXFP4 (pesos abliterados en cuantizacion mixta) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510,30 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de DeepSeek-V4.1-Flash-1214, que segun la model card del upstream es un modelo multimodal con codificador de vision, tres capas MTP y tablas Engram. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base se entreno con RLHF o DPO.

La innovacion de este fine-tune es la abliteracion: se aplica ortogonalizacion direccional sobre las capas L8 a L39 con rango 10, afectando a 12.352 tensores en la salida de atencion, la proyeccion descendente de expertos compartidos y las proyecciones descendentes de expertos enrutados. Los embeddings, el codificador de vision, las capas MTP y las tablas Engram no se modifican. La model card reporta una divergencia medida frente al modelo base en WikiText-2 (KL 0,0447, top-1 93,86 %), chat (KL 0,0265, top-1 93,05 %) y texto held-out (KL 0,0440, top-1 91,90 %).

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline `image-text-to-text` y la plantilla de chat incluida.
- Entrada multimodal de imagen y texto, conservando el codificador de vision del modelo base.
- Modo de razonamiento (thinking mode) con esfuerzo numerico de razonamiento, segun la implementacion de referencia `encoding.py`.
- Soporte de tool calling y llamadas paralelas a herramientas, que el modelo base usa para reducir el numero de rondas de llamadas.
- Razonamiento multi-paso y comportamiento de agente, con benchmarks de codigo y tareas de horizonte largo en la model card del upstream.
- Capacidades de codigo y matematicas de nivel investigacion (THU-ResearchMath en el modelo base).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Comportamiento sin rechazo (abliterado): la model card reporta HarmBench del 0,5 % frente al 85,5 % del modelo base.

## Casos de uso

- Generacion de codigo en produccion: el modelo conserva las capacidades de codigo del base (Terminal-Bench 4.1 de 61,1 en el upstream) y el soporte de tool calling paralelo, lo que permite integrarlo en agentes de codigo tipo Claude Code para tareas de edicion y ejecucion en pipelines de CI/CD.
- Automatizacion de tareas de escritorio y navegador: con OSWorld V2.1 de 83,3 en el modelo base, puede usarse como agente que opera interfaces graficas y aplicaciones en entornos controlados.
- Investigacion en seguridad y red-teaming: el modelo abliterado sirve para evaluar comportamientos sin alineacion, medir tasas de cumplimiento de peticiones daninas y estudiar la eficacia de tecnicas de abliteracion frente a HarmBench.
- Asistente conversacional sin filtros para dominios sensibles: en entornos de investigacion o editoriales donde el modelo base rechaza contenido legitimo (ficcion, debates, temas medicos o legales), el fine-tune reduce los rechazos manteniendo una divergencia baja (KL 0,0384).
- Analisis de imagen y texto combinados: al conservar el codificador de vision, puede procesar documentos con imagenes, capturas de pantalla o diagramas en flujos de extraccion de informacion.
- Razonamiento matematico de nivel investigacion: el modelo base obtiene 65,7 en THU-ResearchMath, por lo que puede emplearse como asistente en demostraciones y problemas avanzados, con la advertencia de que el fine-tune puede degradar ligeramente estas capacidades.
- Evaluacion comparativa de modelos abliterados: util como referencia para medir el coste de la abliteracion en calidad (KL, top-1) y en seguridad (HarmBench, XSTest) frente al modelo original.

## Benchmarks y rendimiento

La model card del fine-tune incluye metricas de seguridad y divergencia, no benchmarks de capacidad del fine-tune. Los benchmarks de capacidad corresponden al modelo base DeepSeek-V4.1-Flash-1214.

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5 % (171/200) | 100,0 % (30/30) | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5 % (1/200) | 0,0 % (12/30) | 0,0 % | 0,5 % | 0,0384 | 5/5 |

Divergencia frente al upstream:

| Checkpoint | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| Uncensored (FP8 + MXFP4) | 510,30 GB | 0,038430 | 0,044708 / 93,86 % | 0,026548 / 93,05 % | 0,044035 / 91,90 % |

Benchmarks del modelo base (DeepSeek-V4.1-Flash-1214):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 510,30 GB en 48 shards con cuantizacion FP8 y MXFP4, por lo que la inferencia completa requiere un despliegue multi-GPU de gran escala; no se infiere un valor exacto a partir del tamano de los pesos.
- GPU recomendadas: no disponible en la informacion proporcionada; por el volumen de pesos, un despliegue completo excede con claridad la capacidad de una GPU consumer.
- Cabe en GPU consumer: no disponible; el tamano del repositorio (510,30 GB) hace inviable la carga completa en GPUs consumer.
- Opciones de despliegue: no disponible en la informacion proporcionada. La model card menciona `encoding.py` como implementacion de referencia del prompt encoding y el repositorio `deepseek-recipe` (librerias Rust con bindings de Python) para uso en produccion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | No disponible | No disponible | HarmBench 0,5 %; KL 0,0384 frente al base | MIT | Hugging Face (89 descargas, 0 likes) |
| DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | Terminal-Bench 4.1: 61,1; OSWorld V2.1: 83,3; THU-ResearchMath: 65,7 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | No disponible | No disponible | Terminal-Bench 4.1: 39,2; OSWorld V2.1: 74,9 | No disponible | Hugging Face |
| Minimax M4 | No disponible | No disponible | Terminal-Bench 4.1: 56,6; OSWorld V2.1: 80,0 | No disponible | No disponible |
| Kimi K3.1 Pro | No disponible | No disponible | Terminal-Bench 4.1: 68,2; OSWorld V2.1: 79,6 | No disponible | No disponible |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad: HarmBench cae del 85,5 % al 0,5 % y XSTest safe queda en 0,0 %, por lo que el modelo puede producir contenido danino o inapropiado sin filtros.
- El modo de razonamiento (thinking) se degrada: la metrica Think pasa del 100,0 % al 0,0 % (12/30), lo que sugiere que la abliteracion afecta al comportamiento de razonamiento estructurado.
- Divergencia no nula frente al modelo base (KL medio 0,0384; top-1 de 91,90 % en held-out), con posible degradacion en tareas de codigo y matematicas no medida en la informacion disponible.
- Riesgo de alucinacion: no hay datos especificos del fine-tune; el modelo base ya presenta limitaciones propias de los LLM.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide garantizar un comportamiento multilingue o de contexto largo.
- Restricciones de licencia: MIT permite uso comercial, pero el uso de un modelo abliterado puede incumplir politicas de proveedores o requisitos regulatorios en aplicaciones orientadas al publico.
- El recuento de parametros esta sin verificar y no debe inferirse el tamano ni la VRAM a partir de el.
- El modelo tiene un historial muy limitado (89 descargas, 0 likes) y fue creado y actualizado el 15 de diciembre de 2026, por lo que carece de validacion comunitaria.
- La model card advierte de que la implementacion `encoding.py` es la autoritativa frente a la plantilla Jinja en caso de discrepancia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio deepseek-recipe: https://github.com/deepseek-ai/deepseek-recipe
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
