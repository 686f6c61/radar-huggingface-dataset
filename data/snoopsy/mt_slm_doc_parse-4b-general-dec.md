# snoopsy/mt_slm_doc_parse-4b-general-dec

## Resumen

`mt_slm_doc_parse-4b-general-dec` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B publicado por el usuario snoopsy en Hugging Face. Segun la model card, se trata de un especialista para la tarea `doc_parse-4b-general` de la plataforma Microtensor, orientado al analisis y extraccion estructurada de documentos.

El modelo conserva la arquitectura del Qwen3.5-4B original, con 4.659.865.088 parametros en pesos (aproximadamente 4,66 mil millones) almacenados en formato safetensors y un tamano de repositorio de 9,3 GB. Su licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas, y esta etiquetado con los tags `microtensor`, `doc-parse` y `qwen3.5`.

La relevancia de esta ficha es limitada: el modelo tiene 4 descargas y 0 likes en el momento de la consulta, y la informacion publicada por el autor es minima (practicamente solo metadatos y una linea descriptiva). No obstante, se documenta su existencia y caracteristicas conocidas para evaluacion por parte de desarrolladores e investigadores interesados en modelos especializados en parsing de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); detalles especificos no disponibles |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 segun la model card) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,66 mil millones de parametros. La model card indica que el ajuste se realizo sobre el modelo en BF16 y que el resultado es un especialista para la tarea `doc_parse-4b-general` de Microtensor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas concretas del ajuste. Tampoco se detalla si se aplicaron tecnicas como decodificacion especulativa, atencion lineal o cambios en la ventana de contexto respecto al modelo base.

## Capacidades

- Parsing y extraccion estructurada de documentos (segun el tag `doc-parse` y la descripcion de la model card).
- Generacion de texto y razonamiento heredados del modelo base Qwen3.5-4B (capacidades no verificadas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Extraccion de datos estructurados de facturas y recibos: el modelo puede procesar documentos financieros y devolver campos como importes, fechas y emisores en formato estructurado, aprovechando su especializacion en `doc_parse`.
- Digitalizacion de formularios administrativos: adecuado para convertir formularios escaneados o en PDF en representaciones JSON o tabulares, reduciendo el trabajo manual en procesos de back office.
- Procesamiento de contratos y documentos legales: permite extraer clausulas, partes y fechas de vigencia de contratos, aunque la ausencia de datos sobre contexto maximo limita el tamano de documento asumible.
- Pipeline de ingestion documental en RAG: el modelo puede actuar como etapa de parsing previa a la indexacion vectorial, convirtiendo documentos heterogeneos en texto limpio y estructurado.
- Clasificacion y enrutamiento de documentos: al estar especializado en parsing, puede etiquetar el tipo de documento y dirigirlo al flujo de procesamiento correspondiente.
- Extraccion de entidades en informes tecnicos: util para obtener nombres de proyectos, referencias y metricas de informes largos antes de su analisis posterior.
- Automatizacion de revision de documentacion en entornos de desarrollo: integrable en pipelines para extraer metadatos de especificaciones o RFCs y validar su estructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K, F1 de extraccion, etc.) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa de 12-16 GB en funcion de la longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 5-6 GB; en 4 bits: aproximadamente 3-4 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16; en RTX 3090/4080 (16-24 GB) con cuantizacion; en GPUs de 8-12 GB solo con cuantizacion agresiva (4 bits).
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se generan pesos GGUF), Ollama (previa conversion), Transformers con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snoopsy/mt_slm_doc_parse-4b-general-dec | 4,66 B | No disponible | No disponible | Apache 2.0 | Hugging Face (4 descargas) |
| Qwen/Qwen3.5-4B (modelo base) | ~4 B | No disponible en esta ficha | No disponible | Apache 2.0 (segun modelo base) | Hugging Face |
| Alternativas especializadas en doc-parse de ~4 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. El unico punto de referencia claro es el modelo base Qwen/Qwen3.5-4B, del que este ajuste hereda arquitectura, tamano y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-4B, puede heredar los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de extraccion estructurada es un riesgo relevante que deberia validarse con datos propios.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion proporcionada.
- Caveats para produccion: la model card es minima (una linea descriptiva), no hay benchmarks, el modelo tiene 4 descargas y 0 likes, y no se documenta el procedimiento de entrenamiento ni el dataset. Se recomienda evaluacion exhaustiva antes de cualquier uso en produccion.
- El tag `dec` en el nombre del modelo sugiere una variante de decodificacion, pero no se detalla su significado.

## Enlaces

- Hugging Face: https://huggingface.co/snoopsy/mt_slm_doc_parse-4b-general-dec
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
