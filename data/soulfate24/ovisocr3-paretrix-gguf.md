# Soulfate24/OvisOCR3-Paretrix-GGUF

## Resumen

OvisOCR3-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo multimodal ATH-MaaS/OvisOCR3, un modelo de visión-lenguaje especializado en OCR, parsing de documentos e image-text-to-text. Lo publica el usuario Soulfate24 bajo licencia Apache 2.0, aplicando su suite de cuantización empírica denominada Paretrix, que planifica cada nivel de compresión midiendo la respuesta del propio modelo a cada movimiento de cuantización en lugar de aplicar una familia de bitwidth uniforme a toda la red.

El modelo base cuenta con 752.393.024 parámetros (aproximadamente 0,75 mil millones), lo que lo sitúa en la gama de modelos pequeños capaces de ejecutarse en hardware de consumo. La colección incluye trece variantes que van desde Q8_0 stock (774 MiB) hasta Femto-21pc (323 MiB), cada una con métricas de perplejidad, divergencia KL y RMS de probabilidad publicadas en la model card, lo que permite elegir el punto de la frontera de Pareto más adecuado para cada despliegue.

La relevancia de esta publicación reside en su enfoque metodológico: el autor documenta explícitamente el compromiso entre tamaño y fidelidad de cada cuantización, con datos medidos frente a los logits en BF16. Para desarrolladores que necesitan desplegar OCR y parsing de documentos en entornos con VRAM limitada, esta colección ofrece opciones intermedias (Quality-36pc, Compact-33pc, Mini-30pc) que no existen en las cuantizaciones estándar de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; tag qwen3_5 en la model card) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el régimen de veredicto de la suite se midió a 4096 tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y variantes Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 12,3 GB en total; la variante mayor Q8_0 ocupa 774 MiB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base ATH-MaaS/OvisOCR3. La model card lo etiqueta como multimodal image-text-to-text y menciona el tag qwen3_5, lo que sugiere una base derivada de la familia Qwen, pero no se confirma ni la arquitectura exacta, ni la composición del dataset de entrenamiento, ni si hubo fases de RLHF o DPO.

La innovación técnica documentada corresponde al proceso de cuantización, no al entrenamiento. La suite Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor individualmente a cada tipo de cuantización y mide el resultado contra los logits en BF16. Con esas celdas de medición, un problema de mochila exacto planifica cada nivel, y un duelo al régimen de veredicto (contexto 4096) decide si el plan reemplaza al campeón. El autor afirma 27 dominaciones estrictas de Pareto sobre las cuantizaciones stock, con llama.cpp build 12420 como motor de referencia.

## Capacidades

- OCR de documentos: extracción de texto a partir de imágenes, orientada a parsing estructurado.
- Parsing de documentos a Markdown: conversión de documentos con estructura (títulos, listas, secciones) a Markdown.
- Extracción de tablas: reconocimiento y reconstrucción de tablas dentro de documentos.
- Reconocimiento de fórmulas: transcripción de expresiones matemáticas presentes en imágenes.
- Extracción de información clave: identificación de campos y datos relevantes en documentos.
- Figure captioning: generación de descripciones para figuras e ilustraciones.
- Modalidad image-text-to-text conversacional: pipeline declarado como conversacional.
- Compatibilidad con vLLM y llama.cpp según los tags de la model card.
- Tool calling, agentes y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo extrae campos clave (importes, fechas, emisores) de imágenes de documentos, aprovechando sus capacidades de key-information-extraction para alimentar sistemas de contabilidad automatizados.
- Conversión de documentación técnica a Markdown: se puede procesar documentación escaneada y obtener Markdown estructurado, útil para migrar manuales a wikis o repositorios.
- Extracción de tablas de informes financieros: el modelo reconstruye tablas de PDFs e imágenes, un caso adecuado por su capacidad específica de reconocimiento de tablas.
- Transcripción de fórmulas en artículos científicos: para pipelines de investigación que necesitan convertir ecuaciones de PDFs a texto editable.
- Generación de descripciones de figuras para accesibilidad: el figure captioning permite etiquetar imágenes en repositorios documentales y mejorar la accesibilidad de publicaciones.
- Despliegue en entornos con VRAM limitada: las variantes Mini-30pc (447 MiB) o Nano-27pc (405 MiB) permiten ejecutar OCR en GPUs de consumo o en CPU mediante llama.cpp, con una degradación de perplejidad documentada y acotada.
- Procesamiento por lotes en servidores: la variante Q8_0 o Fidelity-48pc, con divergencia KL de 0,0016 y 0,0025 respectivamente, es adecuada cuando la fidelidad de extracción es prioritaria.

## Benchmarks y rendimiento

La model card publica métricas de cuantización medidas frente a los logits en BF16, no benchmarks de tareas (MMLU, HumanEval, etc.), que no están disponibles.

| Variante | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 774 | 29,2728 | +0,1538 | 0,0016 | 0,93% | 97,9% |
| Fidelity-48pc | 704 | 29,3854 | +0,2664 | 0,0025 | 1,17% | 97,3% |
| Precision-42pc | 612 | 29,2914 | +0,1724 | 0,0050 | 1,66% | 95,9% |
| Q6_K-imx (stock) | 601 | 29,5483 | +0,4293 | 0,0060 | 1,73% | 95,6% |
| Q5_K_M-imx (stock) | 554 | 29,8970 | +0,7780 | 0,0122 | 2,57% | 94,0% |
| Quality-36pc | 529 | 29,8733 | +0,7543 | 0,0138 | 2,69% | 93,4% |
| Compact-33pc | 487 | 30,9775 | +1,8585 | 0,0275 | 3,87% | 90,7% |
| IQ4_XS-imx (stock) | 486 | 32,5747 | +3,4557 | 0,0509 | 5,29% | 88,4% |
| Mini-30pc | 447 | 31,1018 | +1,9828 | 0,0479 | 5,03% | 87,4% |
| IQ3_M-imx (stock) | 438 | 37,1052 | +7,9862 | 0,1647 | 10,57% | 80,4% |
| Nano-27pc | 405 | 32,8358 | +3,7167 | 0,0786 | 6,25% | 85,0% |
| Pico-24pc | 364 | 35,7626 | +6,6435 | 0,1464 | 8,84% | 80,2% |
| Femto-21pc | 323 | 42,4749 | +13,3558 | 0,2776 | 12,68% | 72,0% |

Los datos muestran que Mini-30pc domina a IQ4_XS-imx (mejor KLD, 0,0479 frente a 0,0509, con menor tamaño) y Nano-27pc domina a IQ3_M-imx (KLD 0,0786 frente a 0,1647, con menor tamaño). El régimen de veredicto se midió a contexto 4096 con llama.cpp build 12420.

## Requisitos de hardware

- VRAM estimada: entre 323 MiB (Femto-21pc) y 774 MiB (Q8_0) solo para los pesos, más el overhead del runtime y del codificador visual del modelo base, no cuantificado en estos ficheros.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva para las variantes pequeñas; las variantes Q8_0 y Fidelity-48pc caben en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 sin problema de capacidad.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs de consumo modernas; las variantes Mini, Nano, Pico y Femto podrían ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp (build 12420 como referencia), vLLM según los tags, y cualquier runtime compatible con GGUF; la librería declarada es transformers.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OvisOCR3-Paretrix-GGUF | 752 M | no disponible | GGUF | Apache 2.0 | Cuantizaciones empíricas con métricas de fidelidad publicadas |
| ATH-MaaS/OvisOCR3 (base) | 752 M | no disponible | safetensors | Apache 2.0 | Modelo original sin cuantizar |
| Cuantizaciones stock de llama.cpp | 752 M | no disponible | GGUF | Apache 2.0 | Familias uniformes (Q8_0, Q6_K, IQ4_XS, IQ3_M) sin planificación por clase de tensor |

No se dispone de información sobre otros modelos OCR comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Las métricas de fidelidad publicadas son de perplejidad y divergencia KL frente a los logits en BF16, no miden directamente la calidad de OCR o de parsing de tablas; un KLD bajo no garantiza ausencia de errores en tareas específicas.
- Las variantes de menor tamaño (Pico-24pc, Femto-21pc) presentan degradaciones notables: ΔPPL de +6,6 y +13,4 respectivamente, y top-p del 80,2% y 72,0%, por lo que no son recomendables para producción con requisitos de precisión.
- El régimen de veredicto se midió a contexto 4096; el comportamiento con contextos más largos no está documentado.
- No se dispone de información sobre sesgos del modelo base ni sobre su rendimiento multilingüe.
- Riesgo de alucinación: no disponible en la información proporcionada, aunque es un riesgo inherente a los modelos generativos de image-text-to-text.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base ATH-MaaS/OvisOCR3, ya que la model card no detalla restricciones adicionales.
- El repo tiene 0 likes y fue creado en octubre de 2026; la madurez y el soporte de la comunidad son limitados.

## Enlaces

- [Soulfate24/OvisOCR3-Paretrix-GGUF en Hugging Face](https://huggingface.co/Soulfate24/OvisOCR3-Paretrix-GGUF)
- [Modelo base ATH-MaaS/OvisOCR3](https://huggingface.co/ATH-MaaS/OvisOCR3)
- [Paretrix Quantization Suite](https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite)
- [Repositorio de llama.cpp](https://github.com/ggml-org/llama.cpp)
