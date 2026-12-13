# perfect7614/qwen3.5-9b-sys1-v12-fp8

## Resumen

Qwen3.5-9B-sys1-v12-fp8 es un ajuste fino de extraccion de datos construido sobre Qwen/Qwen3.5-9B, publicado por el usuario perfect7614 como entrada a la System One Extraction Challenge. El autor ha convertido el modelo original (que es multimodal) en un modelo exclusivamente de texto eliminando el codificador de vision y la cabeza MTP, y ha aplicado un LoRA sobre el que luego ha fusionado los pesos en BF16. El resultado es un modelo de 8.955.230.208 parametros con las capas lineales cuantizadas en FP8.

La especializacion del modelo es muy concreta: extraccion estructurada de informacion a partir de documentos y conversaciones. El entrenamiento se hizo con datos generados programaticamente (hilos de correo de pedidos, transcripciones de llamadas telefonicas, facturas GST, extractos bancarios y documentos generales) con respuestas calculadas de forma exacta, complementados con unas 180 muestras sinteticas etiquetadas por modelos mayores como Gemini 4 Neon.

Es relevante por dos motivos. Primero, demuestra un flujo de trabajo reproducible para especializar un modelo de 9B en una tarea de extraccion concreta manteniendo el formato de pesos compatible con vLLM estandar, sin necesidad de `trust_remote_code`. Segundo, la cuantizacion FP8 dinamica reduce el peso del repositorio a 11 GB, lo que abarata el despliegue en produccion respecto al BF16 completo. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer decoder-only, derivado de Qwen3.5-9B sin vision ni MTP) |
| Parametros totales | 8.955.230.208 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (`FP8_DYNAMIC` de llm-compressor) en capas lineales; embeddings, norms y cabeza de salida en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only de la familia Qwen3.5. El autor elimina el codificador de vision y la cabeza MTP (multi-token prediction) para dejar unicamente el tronco de texto, con la clase `Qwen3_5ForCausalLM`. Sobre esa base aplica un ajuste fino con LoRA y fusiona los adaptadores en pesos BF16. Posteriormente cuantiza las capas lineales a FP8 con la receta `FP8_DYNAMIC` de llm-compressor, manteniendo en BF16 las partes sensibles (embeddings, capas de normalizacion y cabeza de salida). El resultado carga en vLLM estandar sin `trust_remote_code`.

El entrenamiento se centro en extraccion estructurada: hilos de correo de pedidos, transcripciones de llamadas telefonicas, facturas GST, extractos bancarios y documentos generales, todos generados programaticamente con respuestas calculadas de forma exacta. Se anadieron alrededor de 180 transcripciones y documentos sinteticos etiquetados por modelos mayores (Gemini 4 Neon y otros). El autor declara que no se usaron filas del Structured Output Benchmark ni del conjunto de practica de los organizadores. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO. La plantilla de chat responde directamente sin modo de razonamiento, y `generation_config.json` fija decodificacion greedy por defecto.

## Capacidades

- Extraccion estructurada de informacion de documentos: pedidos en correos, facturas, extractos bancarios y transcripciones de llamadas.
- Generacion de texto y respuesta conversacional multi-turno mediante plantilla de chat.
- Respuesta directa sin etiquetas think por defecto (el modelo no activa modo de razonamiento en la configuracion por defecto).
- Razonamiento sobre contenido textual de documentos con calculos exactos (totales, importes, campos derivados).
- Procesamiento de documentos en formato texto; no soporta vision al haberse eliminado el codificador visual.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible (vision eliminada explicitamente).

## Casos de uso

- Extraccion de pedidos desde correos: el modelo recibe el hilo de correo de un pedido y devuelve los campos estructurados (referencias, cantidades, importes) calculados de forma exacta, tarea para la que fue entrenado con datos sinteticos de este tipo.
- Procesamiento de facturas GST: dado el texto de una factura, extrae lineas, bases imponibles, impuestos y totales; el entrenamiento incluyo facturas con respuestas calculadas programaticamente.
- Conciliacion de extractos bancarios: transforma el texto de un extracto en registros estructurados de movimientos para su carga en sistemas contables.
- Transcripcion de llamadas a datos estructurados: convierte transcripciones telefonicas en formularios o registros con los campos relevantes, aprovechando el entrenamiento especifico en este dominio.
- Enriquecimiento de documentos en pipelines ETL: el modelo se integra como paso de extraccion en un pipeline que convierte documentos no estructurados en JSON para bases de datos o almacenes analiticos.
- Despliegue en produccion con vLLM: al cargar sin `trust_remote_code` y con pesos FP8, puede servirse en infraestructura estandar con menor huella de memoria que el BF16 equivalente.
- Prototipado de asistentes de back-office: con licencia Apache 2.0 y plantilla de chat directa, sirve para construir asistentes internos de gestion documental sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 11 GB en FP8; en GPU se necesita ademas memoria para el contexto KV, por lo que conviene prever entre 16 y 24 GB para contextos moderados (estimacion, no dato del autor).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para despliegue comodo; una RTX 4090 de 24 GB deberia alojar el modelo FP8 con contexto limitado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4090, RTX 4080, A4000 de 16 GB), con contexto reducido.
- Opciones de despliegue: vLLM (soporte declarado sin `trust_remote_code`); llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-sys1-v12-fp8 | 8.955 M | no disponible | FP8 dinamico | Apache 2.0 | Especializado en extraccion; sin vision |
| Qwen/Qwen3.5-9B (base) | 9B aprox. | no disponible | BF16 | Apache 2.0 | Multimodal, proposito general |
| Alternativas de extraccion de 7-9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera de tareas de extraccion documental puede ser inferior al del Qwen3.5-9B original.
- Sin vision: el codificador visual fue eliminado, por lo que no procesa imagenes ni PDFs escaneados sin OCR previo.
- Riesgo de alucinacion en campos no presentes en el documento; el entrenamiento con respuestas exactas reduce pero no elimina este riesgo.
- El autor declara que no uso filas del Structured Output Benchmark ni del conjunto de practica de los organizadores; no hay validacion publica independiente.
- Sin resultados de benchmarks publicados, no es posible verificar la calidad frente a alternativas.
- Idiomas soportados no documentados; el entrenamiento parece centrado en documentos en ingles (GST, bank statements), lo que puede limitar el rendimiento en castellano.
- Contexto maximo no documentado; conviene validar la ventana real antes de usarlo con documentos largos.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-9B conviene revisar los terminos del modelo base.
- La cuantizacion FP8 puede introducir degradacion en tareas numericas sensibles; validar los calculos exactos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/perfect7614/qwen3.5-9b-sys1-v12-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- llm-compressor (herramienta de cuantizacion): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
