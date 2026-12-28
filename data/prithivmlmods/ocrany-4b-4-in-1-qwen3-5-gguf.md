# prithivMLmods/OCRany-4B-4-in-1-Qwen3.5-GGUF

## Resumen

OCRany-4B-4-in-1-Qwen3.5-GGUF es la distribucion en formato GGUF de OCRany-4B-4-in-1-Qwen3.5, un modelo vision-lenguaje de 4B parametros orientado a OCR y comprension de documentos, publicado por prithivMLmods. Se construye mediante un merge tipo DARE-TIES de cuatro modelos de la familia Qwen3.5-4B especializados en documentos, tomando como base Qwen/Qwen3.5-4B: OCRia-1 (40%), LightOnOCR-3-4B (30%), chandra-ocr-2 (20%) y NuExtract3 (10%).

El modelo resuelve tareas de transcripcion pagina a Markdown, parseo de tablas y layout, lectura de graficos y formularios, y extraccion estructurada de informacion, todo en un unico checkpoint de ~4,33 mil millones de parametros con torre de vision. La relevancia actual reside en que integra cuatro especialistas de OCR en un solo modelo de 4B que cabe en GPU de consumo, y en que la variante GGUF incorpora cabezales de Multi-Token Prediction (MTP) para decodificacion especulativa local sin modelo draft separado.

Es un modelo experimental, con licencia "other" heredada de los modelos fuente y soporte declarado unicamente de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (base Qwen3.5-4B) con torre de vision y cabezales MTP para prediccion multi-token |
| Parametros totales | 4.326.350.848 (~4,33B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, NVFP4, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K (la model card aparece truncada; existen mas variantes) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (hereda las licencias de los modelos fuente) |
| Formato de pesos | GGUF (repo de 92,9 GB con multiples ficheros); libreria transformers, compatible con llama.cpp y TGI |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y aplica un merge de deltas con receta DARE-TIES implementada con mergekit. Cada modelo fuente aporta un delta respecto a la base que se esparsa mediante mascara top-k por magnitud con densidad 0,53, se reescala con DAREx (q = 0,75), se multiplica por su peso de participacion (40/30/20/10) y se resuelve mediante eleccion de signo con seleccion de maxima magnitud antes de sumarse a la base. El merge cubre pesos del modelo de lenguaje y de la torre de vision, y conserva las capas MTP de la base.

La innovacion practica de esta version GGUF es la integracion de MTP (Multi-Token Prediction) directamente en los pesos: cabezales adicionales predicen varios tokens futuros en un unico forward pass, lo que permite decodificacion especulativa en llama.cpp sin cargar un modelo draft aparte. La model card recomienda inferencia con el modo thinking desactivado (`enable_thinking=False`). No se detallan volumen de tokens de entrenamiento ni composicion del dataset original.

## Capacidades

- Generacion de texto y transcripcion de paginas completas a Markdown.
- Comprension de documentos: parseo de tablas, layout y estructura de pagina.
- Lectura de graficos, diagramas y formularios.
- Extraccion estructurada de informacion (herencia de NuExtract3).
- Entrada imagen-texto a texto (pipeline image-text-to-text) con torre de vision.
- Decodificacion especulativa mediante MTP integrado en los GGUF.
- Conversacional (tag `conversational`).
- Modo thinking opcional en la base Qwen3.5 (recomendado desactivarlo para OCR).
- Soporte multilingue: no disponible; solo ingles declarado.
- Tool calling / function calling: no disponible en la informacion.
- Capacidades de agente multi-paso: no disponibles en la informacion.

## Casos de uso

- Digitalizacion de archivo a Markdown: convertir PDFs escaneados o imagenes de paginas en Markdown limpio con encabezados, listas y tablas, usando la cuantizacion IQ4_XS (~2,62 GB) en una GPU de 8 GB.
- Extraccion de datos de facturas y formularios: aprovechar la herencia de NuExtract3 para devolver campos estructurados (fechas, importes, emisor) en JSON a partir de imagenes de documentos.
- Parseo de tablas financieras y tecnicas: reconstruir tablas complejas de informes en formato Markdown o CSV para ingesta posterior en bases de datos.
- Lectura de graficos en informes: extraer series y etiquetas de graficos de barras o lineas en publicaciones, con salida textual estructurada.
- Pipeline de RAG documental: usar el modelo como etapa de OCR y normalizacion antes de un indexado vectorial, con inferencia local acelerada por MTP en llama.cpp.
- Procesamiento en el borde (edge) o en portatiles: las variantes IQ2/IQ3 (1,68-2,26 GB) permiten OCR en equipos con poca VRAM o RAM, asumiendo perdida de calidad.
- Servicio de extraccion en lote con TGI o vLLM: desplegar la variante BF16 (8,67 GB) en una GPU de 16-24 GB para alto throughput en digitalizacion masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~9-10 GB en BF16 (fichero de 8,67 GB mas overhead de contexto y vision); ~3-4 GB con IQ4_XS/IQ4_NL; ~2-3 GB con IQ2/IQ3.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para BF16; RTX 4060 Ti 16 GB o RTX 4070 12 GB para cuantizaciones 4-bit.
- GPU de consumo: si, cabe en RTX 3060 12 GB, RTX 4060 8 GB (IQ4) y en GPUs de 6-8 GB con IQ3/IQ2.
- NVFP4: pensado para NVIDIA Blackwell (RTX 50-series, RTX Pro 6000, B200, B300) con motor que lo soporte.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, text-generation-inference (TGI), transformers; vLLM no confirmado para GGUF multimodal.
- Latencia y throughput: no disponibles; el MTP integrado promete aceleracion de decodificacion especulativa local, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRany-4B-4-in-1-Qwen3.5-GGUF | ~4,33B | No disponible | OCR y documentos (merge 4 en 1) | other | GGUF en HF |
| llamaindex/OCRia-1 | No disponible | No disponible | OCR | No disponible | HF (modelo fuente, 40%) |
| lightonai/LightOnOCR-3-4B | ~4B | No disponible | OCR | No disponible | HF (modelo fuente, 30%) |
| datalab-to/chandra-ocr-2 | No disponible | No disponible | OCR de documentos | No disponible | HF (modelo fuente, 20%) |
| numind/NuExtract3 | No disponible | No disponible | Extraccion estructurada | No disponible | HF (modelo fuente, 10%) |

Los cuatro modelos fuente son especialistas individuales; OCRany combina sus capacidades en un unico checkpoint, a costa de ser un merge experimental sin benchmarks publicados.

## Limitaciones y advertencias

- Modelo experimental: la model card advierte explicitamente de que puede generar artefactos.
- Licencia "other": las condiciones comerciales dependen de las licencias de los cuatro modelos fuente y deben revisarse antes de uso en produccion.
- Solo ingles declarado; el rendimiento en otros idiomas no esta garantizado.
- Longitud de contexto no documentada, lo que limita planificar documentos muy largos.
- Riesgo de alucinacion en extraccion estructurada: los merges de OCR pueden inventar campos o texto ausente.
- Las cuantizaciones IQ2 e IQ3 bajas tienen perdida de calidad "notable" segun la propia model card.
- La model card del repo aparece truncada en la lista de ficheros; pueden existir cuantizaciones adicionales no listadas aqui.
- Recomendado desactivar el modo thinking (`enable_thinking=False`); con thinking activo el comportamiento para OCR no esta validado.
- 0 descargas y 1 like en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/prithivMLmods/OCRany-4B-4-in-1-Qwen3.5-GGUF
- Modelo base del merge: https://huggingface.co/prithivMLmods/OCRany-4B-4-in-1-Qwen3.5
- Base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- llamaindex/OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- lightonai/LightOnOCR-3-4B: https://huggingface.co/lightonai/LightOnOCR-3-4B
- datalab-to/chandra-ocr-2: https://huggingface.co/datalab-to/chandra-ocr-2
- numind/NuExtract3: https://huggingface.co/numind/NuExtract3
- mergekit: https://github.com/arcee-ai/mergekit
