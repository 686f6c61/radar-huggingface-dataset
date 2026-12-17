# Soulfate24/OvisOCR3-Paretrix-GGUF

## Resumen

OvisOCR3-Paretrix-GGUF es una cuantizacion GGUF del modelo multimodal ATH-MaaS/OvisOCR3, especializado en OCR y parsing de documentos (markdown, tablas, formulas, extraccion de informacion clave y captioning de figuras). Lo publica el usuario Soulfate24 bajo la suite propia Paretrix Quantization Suite, que aplica una planificacion de cuantizacion hibrida guiada por activaciones y por mediciones empiricas de perplejidad y divergencia KL frente a los logits BF16.

El modelo base tiene 752.393.024 parametros (aproximadamente 752 M) y se distribuye en el pipeline `image-text-to-text`, con arquitectura de la familia Qwen3.5 segun las etiquetas del autor. El repo ocupa 12,3 GB e incluye multiples escalones de cuantizacion, desde Q8_0 (774 MiB) hasta Femto-21pc (323 MiB), cada uno con metricas de calidad medidas (PPL, KLD, RMS delta p y top-p).

Su relevancia actual radica en que ofrece variantes cuantizadas con calidad documentada y verificable para ejecucion local de OCR y parsing documental en `llama.cpp`, `vLLM` y entornos con VRAM limitada, algo poco habitual en modelos de vision-lenguaje orientados a documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-lenguaje de la familia Qwen3.5 (segun etiquetas del autor); detalles internos no disponibles |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los benchmarks de cuantizacion se miden a contexto 4096) |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y escalones Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo etiquetado tambien con transformers) |

## Arquitectura y entrenamiento

El modelo base ATH-MaaS/OvisOCR3 es un modelo multimodal de tipo vision-lenguaje orientado a image-text-to-text, con aproximadamente 752 M de parametros. Las etiquetas del autor lo asocian a la familia Qwen3.5, aunque no se detallan en la informacion disponible la composicion exacta del encoder visual, el numero de capas ni los datos de entrenamiento (tokens, mezcla del dataset, uso de RLHF o DPO).

La innovacion destacable de esta publicacion no esta en el modelo base sino en el proceso de cuantizacion: Paretrix es una suite de cuantizacion GGUF consciente de activaciones que, partiendo de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor individualmente a cada tipo de cuantizacion y mide el efecto frente a los logits BF16. Con esas mediciones resuelve un problema de mochila exacto para planificar cada escalon y decide mediante un duelo al regimen de veredicto (contexto 4096) si el plan sustituye al campeon. El resultado son escalones con tamaño y calidad medidos, no una cuantizacion uniforme por familia de bitwidth.

## Capacidades

- OCR y extraccion de texto de imagenes de documentos.
- Parsing de documentos a markdown estructurado.
- Reconocimiento y reconstruccion de tablas.
- Transcripcion de formulas matematicas.
- Extraccion de informacion clave (key-information extraction).
- Generacion de descripciones de figuras (figure captioning).
- Procesamiento multimodal imagen-texto con salida conversacional.
- Compatibilidad con endpoints y con `vLLM` y `llama.cpp` segun las etiquetas del repo.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de archivo administrativo: el modelo convierte escaneos de facturas, contratos y formularios en markdown estructurado, extrayendo tablas y campos clave; su tamano reducido permite ejecutarlo en servidores sin GPU de gama alta.
- Extraccion de datos de tablas financieras: las capacidades de parsing de tablas permiten convertir estados de cuentas y balances en CSV o markdown para su carga en bases de datos, usando la variante Compact-33pc o Quality-36pc para equilibrar precision y memoria.
- Procesamiento de articulos cientificos: la transcripcion de formulas y el captioning de figuras facilitan la conversion de PDFs academicos a markdown con LaTeX incrustado, tarea para la que el modelo esta explicitamente etiquetado.
- Pipeline de RAG documental: el modelo actua como etapa de ingestion que normaliza documentos heterogeneos a texto limpio antes de la indexacion vectorial, ejecutandose en local con `llama.cpp` para mantener los datos dentro de la organizacion.
- Digitalizacion en dispositivos con recursos limitados: los escalones Mini-30pc (447 MiB), Nano-27pc (405 MiB) y Pico-24pc (364 MiB) permiten desplegar OCR en equipos de borde o portatiles sin GPU dedicada, con metricas de degradacion conocidas (KLD de 0,0479 a 0,1464).
- Validacion de documentos en back office: integrado mediante `vLLM` con endpoints compatibles, el modelo puede verificar que los campos extraidos de un documento coinciden con los registrados en el sistema, usando la variante Fidelity-48pc cuando la precision es critica.
- Enriquecimiento de bases de conocimiento internas: el captioning de figuras y la extraccion de informacion clave permiten generar metadatos descriptivos para imagenes y diagramas almacenados en repositorios corporativos.

## Benchmarks y rendimiento

La model card publica metricas de calidad de cuantizacion frente a los logits BF16 (PPL, delta PPL, KLD, RMS delta p y top-p) para cada escalon:

| Variante | Tamano (MiB) | PPL | Delta PPL | KLD | RMS delta p | Top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 774 | 29,2728 | +0,1538 | 0,0016 | 0,93% | 97,9% |
| Fidelity-48pc | 704 | 29,3854 | +0,2664 | 0,0025 | 1,17% | 97,3% |
| Precision-42pc | 612 | 29,2914 | +0,1724 | 0,0050 | 1,66% | 95,9% |
| Q6_K-imx (stock) | 601 | 29,5483 | +0,4293 | 0,0060 | 1,73% | 95,6% |
| Q5_K_M-imx (stock) | 554 | 29,8970 | +0,7780 | 0,0122 | 2,57% | 94,0% |
| Quality-36pc | 529 | 29,8733 | +0,7543 | 0,0138 | 2,69% | 93,4% |
| Compact-33pc (recomendada) | 487 | 30,9775 | +1,8585 | 0,0275 | 3,87% | 90,7% |
| IQ4_XS-imx (stock) | 486 | 32,5747 | +3,4557 | 0,0509 | 5,29% | 88,4% |
| Mini-30pc | 447 | 31,1018 | +1,9828 | 0,0479 | 5,03% | 87,4% |
| IQ3_M-imx (stock) | 438 | 37,1052 | +7,9862 | 0,1647 | 10,57% | 80,4% |
| Nano-27pc | 405 | 32,8358 | +3,7167 | 0,0786 | 6,25% | 85,0% |
| Pico-24pc | 364 | 35,7626 | +6,6435 | 0,1464 | 8,84% | 80,2% |
| Femto-21pc | 323 | 42,4749 | +13,3558 | 0,2776 | 12,68% | 72,0% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 0,4 GB (Femto-21pc, 323 MiB) y 0,8 GB (Q8_0, 774 MiB) solo para los pesos; el pico real depende del contexto y de las imagenes procesadas, no disponible.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente para los escalones pequenos; para Q8_0 y contexto amplio se recomienda una GPU de 8 GB o superior.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con memoria unificada para los escalones Mini/Nano/Pico.
- Opciones de despliegue: `llama.cpp`, `vLLM` y endpoints compatibles segun las etiquetas del repo; Ollama y TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (OCR multimodal de ~750 M) con parametros, contexto y benchmarks verificables. La unica comparativa interna disponible es entre los propios escalones de cuantizacion de esta publicacion, reflejada en la tabla de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado para este modelo; en tareas de OCR conviene validar los campos extraidos criticos contra el documento original.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; la longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base ATH-MaaS/OvisOCR3 antes de produccion.
- Los escalones por debajo de Compact-33pc muestran degradaciones notables (KLD de 0,0479 en Mini-30pc hasta 0,2776 en Femto-21pc); Femto-21pc pierde mas de 13 puntos de PPL y debe evitarse en tareas sensibles.
- La cuantizacion Paretrix es una metodologia del autor del repo, no del autor del modelo base; los resultados de calidad son mediciones del publicador y no han sido verificados de forma independiente en la informacion disponible.
- El repo no incluye informacion sobre el tokenizador, la plantilla de prompt ni el procesador de imagenes; habra que consultar el modelo base para esos detalles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/OvisOCR3-Paretrix-GGUF
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Regla de seleccion recomendada: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-the-mod-3-ladder
- Benchmarks de la suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Resumen de dominaciones Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
- llama.cpp: https://github.com/ggml-org/llama.cpp
