# yanpeng051821/qwen3.5-0.8b-document-ocr-lora-3200-long

## Resumen

Qwen3.5-0.8B Document OCR LoRA es un adaptador LoRA (PEFT) publicado por el usuario yanpeng051821 sobre el modelo base Qwen/Qwen3.5-0.8B. Su proposito es la transcripcion de imagenes de documentos a Markdown en orden de lectura, incluyendo tablas en HTML y formulas en LaTeX. No es un checkpoint fusionado: requiere el modelo base fijado y su procesador para funcionar.

El adaptador procede de un estudio empirico sobre el efecto del tamano del conjunto de entrenamiento, la composicion por tipo de pagina y la exposicion de entrenamiento en OCR de documentos con modelos pequenos. Se exporta a partir de la ejecucion larga de 3.200 paginas (semilla 42, 16,16 pasadas medias, 3.232 actualizaciones del optimizador) y se compara con otras 24 ejecuciones que comparten base, configuracion LoRA (rango 4, alpha 8) y un objetivo de 8.882.690 tokens supervisados.

Es relevante porque documenta de forma cuantitativa un fenomeno contraintuitivo: bajo un presupuesto fijo de tokens, conjuntos de entrenamiento mas pequenos (400 paginas) obtienen menor CER que conjuntos mayores, mientras que a igualdad de paginas una mayor exposicion (16,16 pasadas frente a 2) reduce el CER en 14,58 puntos porcentuales. El modelo base tiene 0,8B parametros, lo que lo situa en el rango de despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.5-0.8B |
| Parametros totales | no disponible (adaptador LoRA con rango 4, alpha 8; base de 0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo usa BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre el modelo base Qwen/Qwen3.5-0.8B (commit fijado 2fc06364715b967f1860aea9cf38778875588b17), un transformer multimodal de 0,8B parametros orientado a image-text-to-text. La configuracion LoRA usa rango 4 y alpha 8. El entrenamiento se realizo en un entorno PyTorch con CUDA y BF16, con Transformers 5.3.0, PEFT 0.19.1, Accelerate, safetensors y Pillow, e incluye un flujo DDP documentado en la guia de reproduccion.

Los datos proceden del snapshot fijado del dataset SlowGuess/ICLR_2025_OCR (commit 673e65b951bb685c825e3083cca7c6baf3323b1c), que usa PDFs y anotaciones automaticas de bloques. El estudio compara 24 ejecuciones con el mismo objetivo de 8.882.690 tokens supervisados. En las ejecuciones de composicion, un tipo de pagina representa el 55% de 1.600 paginas de entrenamiento y cada uno de los otros tipos el 15%. La validacion se realiza sobre 400 paginas (100 por tipo) con referencias plateadas (silver-reference), sin conjunto de test sellado. No se documenta uso de RLHF ni DPO; el entrenamiento es supervisado sobre transcripciones.

## Capacidades

- Transcripcion de una imagen de documento a Markdown en orden de lectura.
- Conversion de tablas a HTML dentro del Markdown de salida.
- Renderizado de formulas matematicas en LaTeX.
- Procesamiento de paginas con cuerpo de texto, tablas y formulas combinados.
- Generacion con decodificacion greedy sin modo thinking en el ejemplo proporcionado.
- Deteccion de fin de secuencia (EOS) y limite de tokens configurable (por defecto 12.288; el ejemplo usa 4.096).
- Presupuesto de imagen de 262.144 pixeles en el script de ejemplo.
- No se documentan tool calling, function calling, capacidades de agente ni soporte multilingue explicito.

## Casos de uso

- Digitalizacion de articulos cientificos: el adaptador transcribe paginas con cuerpo, tablas y formulas a Markdown, lo que permite alimentar pipelines de extraccion de conocimiento o busqueda semantica sobre literatura tecnica.
- Conversion de documentacion financiera con tablas: la salida en HTML dentro de Markdown preserva la estructura tabular, util para ingestar informes en sistemas de analisis de datos.
- Construccion de corpus para RAG: la transcripcion en orden de lectura facilita trocear y indexar documentos escaneados manteniendo la coherencia del texto.
- Procesamiento por lotes en GPU de consumo: con 0,8B parametros y BF16, el modelo cabe en tarjetas consumer, lo que permite ejecutar la transcripcion en estaciones de trabajo sin infraestructura dedicada.
- Investigacion sobre entrenamiento de OCR en modelos pequenos: el paquete incluye metricas agregadas y guia de reproduccion para estudiar el efecto del tamano del dataset y la exposicion.
- Extraccion de formulas para entornos tecnicos: la salida LaTeX permite reutilizar ecuaciones en documentacion o cuadernos de calculo.
- Preprocesado de PDFs academicos en pipelines de CI: el script ocr_page.py puede integrarse en flujos automatizados de conversion de documentos a Markdown.

## Benchmarks y rendimiento

Los resultados son CER macro-promediado por pagina (menor es mejor) sobre 400 paginas de validacion con referencias plateadas. La base sin adaptar (B0) obtiene 0,8882.

| Configuracion de entrenamiento | Semilla 42 | Semilla 43 | Semilla 44 | Media | Desv. tip. |
|---|---:|---:|---:|---:|---:|
| Balanceado 400 paginas | 0,5231 | 0,5200 | 0,5283 | 0,5238 | 0,0042 |
| Balanceado 800 paginas | 0,5504 | 0,5676 | 0,5485 | 0,5555 | 0,0105 |
| Balanceado 1.600 paginas | 0,5708 | 0,5774 | 0,5987 | 0,5823 | 0,0146 |
| Balanceado 3.200 paginas | 0,6064 | 0,5802 | 0,5965 | 0,5944 | 0,0132 |
| Solo cuerpo 55% | 0,5435 | 0,5645 | 0,5449 | 0,5510 | 0,0118 |
| Cuerpo + tabla 55% | 0,5715 | 0,5598 | 0,5819 | 0,5711 | 0,0110 |
| Cuerpo + formula 55% | 0,5856 | 0,5812 | 0,5752 | 0,5806 | 0,0052 |
| Mixto 55% | 0,5611 | 0,5646 | 0,5881 | 0,5713 | 0,0147 |

Suplemento de exposicion emparejada (semilla 42):

| Metrica | 400 paginas, 16,16 pasadas | 3.200 paginas, 2 pasadas | 3.200 paginas, 16,16 pasadas |
|---|---:|---:|---:|
| CER completo 400 paginas | 0,5231 | 0,6064 | 0,4606 |
| EOS / repeticion / limite caracteres / limite tokens (400 paginas) | 333 / 49 / 16 / 2 | 210 / 159 / 31 / 0 | 328 / 60 / 12 / 0 |
| CER subconjunto fijo de 16 paginas | 0,6013 | 0,6327 | 0,4826 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con base de 0,8B en BF16 el peso del modelo es de aproximadamente 1,6 GB, mas overhead de activaciones y procesador de vision.
- GPU recomendadas: cualquier GPU CUDA compatible con BF16; el ejemplo apunta a un entorno PyTorch con CUDA y BF16.
- Cabe en GPU de consumo: si, por el tamano del modelo base (0,8B), aunque no se especifican modelos concretos.
- Opciones de despliegue: el ejemplo usa Transformers 5.3.0 + PEFT 0.19.1 + Accelerate; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B Document OCR LoRA | 0,8B (base) + LoRA r4 | no disponible | OCR de documentos a Markdown | no disponible | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Multimodal image-text-to-text | no disponible | Hugging Face |
| Alternativas OCR especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos OCR en la informacion proporcionada, por lo que la comparativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- El adaptador no es un checkpoint fusionado: requiere el modelo base fijado y su procesador; no funciona de forma autonoma.
- La validacion usa referencias plateadas y no un conjunto de test sellado; los CER reportados no equivalen a una evaluacion ciega.
- El protocolo del script de ejemplo no reproduce el protocolo CER reportado; los numeros de la tabla no son directamente comparables con la inferencia rapida.
- El modelo puede omitir contenido, repetir fragmentos y leer mal tablas o formulas; EOS no garantiza una transcripcion completa o correcta.
- La ejecucion larga se probo con una sola semilla y la exposicion de entrenamiento cambio junto con el total de tokens supervisados y el schedule de learning rate, por lo que no se aisla la causa.
- El subconjunto fijo de 16 paginas se extrajo de la misma evaluacion completa y no constituye evidencia independiente.
- No se documentan sesgos conocidos, idiomas soportados ni licencia; la ausencia de licencia explicita es un riesgo para uso comercial.
- Los terminos de las fuentes (papers y anotaciones del dataset) pueden ser distintos de los del paquete.
- El paquete no incluye PDFs, imagenes de paginas, referencias, listas de pertenencia, predicciones crudas ni checkpoints de reanudacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanpeng051821/qwen3.5-0.8b-document-ocr-lora-3200-long
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Dataset: https://huggingface.co/datasets/SlowGuess/ICLR_2025_OCR/tree/673e65b951bb685c825e3083cca7c6baf3323b1c
- Informe de investigacion (ingles): RESEARCH_REPORT.en.md (en el repositorio del modelo)
- Informe de investigacion (chino): RESEARCH_REPORT.zh-CN.md (en el repositorio del modelo)
- Metricas agregadas: evaluation_summary.json (en el repositorio del modelo)
- Guia de reproduccion: reproduce/README.md (en el repositorio del modelo)
- Script de inferencia: ocr_page.py (en el repositorio del modelo)
