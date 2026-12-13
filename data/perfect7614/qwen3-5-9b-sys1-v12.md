# perfect7614/qwen3.5-9b-sys1-v12

## Resumen

Qwen3.5-9b-sys1-v12 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B publicado por el usuario perfect7614 en Hugging Face. Se trata de una conversion a texto puro del modelo original: se ha eliminado el codificador de vision y la cabeza MTP (multi-token prediction), dejando un transformer causal de 8.953.803.264 parametros en BF16. El ajuste se realizo con LoRA y posteriormente se fusiono en los pesos base, por lo que el repositorio contiene un unico conjunto de pesos densos, no adaptadores.

El modelo esta orientado a una tarea muy concreta: la extraccion estructurada de informacion a partir de documentos y comunicaciones empresariales (hilos de correo de pedidos, transcripciones de llamadas telefonicas, facturas con GST, extractos bancarios y documentos generales). Segun la model card, el entrenamiento se genero de forma programatica con respuestas exactas calculadas, complementado con unas 180 muestras sinteticas etiquetadas por modelos mayores como Gemini 4 Neon.

Su relevancia practica es limitada pero clara: se publica como entrada a un reto de extraccion (System One Extraction Challenge), con licencia Apache 2.0, plantilla de chat que responde directamente sin modo de razonamiento y arquitectura compatible con vLLM sin necesidad de `trust_remote_code`. No obstante, el repositorio no registra descargas ni interacciones y no incluye datos de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer causal, decoder-only) |
| Parametros totales | 8.953.803.264 (BF16, sin cuantizar) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio; al ser BF16 es cuantizable a GGUF/AWQ por el usuario |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, del que conserva el cuerpo transformer causal bajo la clase `Qwen3_5ForCausalLM`. Respecto al modelo original se han eliminado dos componentes: el codificador de vision (la variante pasa a ser text-only) y la cabeza MTP de prediccion multi-token. El resultado es un modelo denso de unos 8,95 mil millones de parametros en BF16, cargable en vLLM estandar sin `trust_remote_code`.

El ajuste se realizo mediante LoRA y se fusiono despues en los pesos BF16, de modo que el repositorio no contiene adaptadores separados. Los datos de entrenamiento son sinteticos y generados de forma programatica: hilos de correo de pedidos, transcripciones de llamadas, facturas con GST, extractos bancarios y documentos generales, todos con respuestas exactas calculadas. A ello se suman aproximadamente 180 transcripciones y documentos sinteticos etiquetados por modelos mayores (Gemini 4 Neon y otros). La model card afirma explicitamente que no se usaron filas del Structured Output Benchmark ni del conjunto de practica de los organizadores. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia.
- Extraccion de informacion estructurada de documentos empresariales: pedidos, facturas, extractos y transcripciones.
- Respuesta directa sin modo de razonamiento: la plantilla de chat contesta de inmediato, sin etiquetas think.
- Decodificacion greedy por defecto segun `generation_config.json`, orientada a salidas deterministas.
- Compatibilidad con vLLM estandar para despliegue en produccion.
- Capacidades de vision: eliminadas en esta conversion (text-only).
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; los idiomas no estan declarados en el repositorio.

## Casos de uso

- Extraccion de datos de facturas: el modelo convierte facturas con GST en campos estructurados (importes, bases imponibles, numeros de factura), aprovechando que fue entrenado con documentos de este tipo y respuestas exactas calculadas.
- Procesamiento de correos de pedido: a partir de hilos de correo, extrae lineas de pedido, cantidades y referencias de cliente para alimentar un ERP o un sistema de gestion de pedidos.
- Transcripcion de llamadas a datos estructurados: transforma transcripciones telefonicas sinteticas en registros con campos definidos (motivo, resultado, datos del cliente), adecuado por el entrenamiento especifico en este dominio.
- Conciliacion de extractos bancarios: extrae movimientos, fechas e importes de extractos para tareas de contabilidad automatizada o verificacion de pagos.
- Pipelines de document processing en produccion: al cargar en vLLM sin `trust_remote_code` y con decodificacion greedy, encaja en servicios de extraccion por lotes donde se prioriza la reproducibilidad sobre la creatividad.
- Prototipado de sistemas de extraccion con salida determinista: util para evaluar enfoques de extraccion estructurada en entornos de investigacion, dado que el modelo responde directamente sin cadena de pensamiento.
- Conversion de documentos generales a JSON: cualquier documento textual puede procesarse con instrucciones de esquema, aunque la calidad fuera del dominio de entrenamiento no esta validada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni del Structured Output Benchmark, y el repositorio no registra evaluaciones publicas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 9-10 GB de pesos, viable en GPUs de 16 GB.
- Cuantizacion a 4 bits (GGUF/AWQ, no incluida en el repositorio): alrededor de 5-6 GB de pesos, viable en GPUs consumer de 8-12 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en BF16 con concurrencia; RTX 4090 (24 GB) para BF16 en una sola GPU; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU consumer: si, en RTX 4090 en BF16 y en GPUs de 8-12 GB con cuantizacion a 4 bits.
- Opciones de despliegue: vLLM (soporte nativo, sin `trust_remote_code`), llama.cpp/Ollama y TGI previa conversion a los formatos correspondientes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| perfect7614/qwen3.5-9b-sys1-v12 | 8,95 B | no disponible | Extraccion estructurada (fine-tune) | Apache 2.0 | Hugging Face, sin descargas registradas |
| Qwen/Qwen3.5-9B | ~9 B (con vision y MTP) | no disponible | Modelo base multimodal | no disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de extraccion de ~9 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con su modelo base Qwen/Qwen3.5-9B, del que este fine-tune elimina vision y MTP y especializa en extraccion. No se dispone de datos de rendimiento para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo especializado: el ajuste se limita a extraccion de documentos empresariales; su rendimiento en tareas generales de razonamiento o codigo no esta documentado y probablemente sea inferior al del modelo base.
- Datos de entrenamiento sinteticos: la mayor parte del corpus es generada programaticamente y unas 180 muestras estan etiquetadas por modelos mayores, lo que puede introducir sesgos y errores de esos modelos.
- Riesgo de alucinacion: en documentos fuera de la distribucion de entrenamiento (formatos, idiomas o dominios no vistos) puede inventar campos o valores.
- Idiomas no declarados: no hay garantia de comportamiento multilingue; el entrenamiento parece centrado en documentos en ingles (GST, order emails).
- Sin benchmarks publicados: no es posible validar su calidad frente a alternativas con datos objetivos.
- Contexto no especificado: se desconoce la ventana maxima, lo que limita el diseno de pipelines con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio no registra descargas ni validacion de la comunidad.
- Sin modo de razonamiento: la plantilla responde directamente, lo que puede reducir la precision en extracciones complejas que requieran pasos intermedios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/perfect7614/qwen3.5-9b-sys1-v12
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
