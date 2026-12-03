# Vishva007/OCRia-1-W4A16-AutoRound

## Resumen

OCRia-1-W4A16-AutoRound es la variante cuantizada a 4 bits (pesos) y 16 bits (activaciones) del modelo multimodal OCRia-1, desarrollado por LlamaIndex y afinado a partir de Qwen3.5-4B. La cuantización la firma Vishva007 mediante Intel AutoRound con la configuración SignRoundConfig, y está pensada para servir el modelo en vLLM y Transformers con kernels GPTQ/Marlin sin sacrificar la fidelidad de extracción de documentos. El modelo resuelve el problema del parseo estructurado de PDFs, tablas densas y gráficos a Markdown/HTML, una tarea donde los modelos generalistas pierden estructura y donde la cuantización agresiva suele degradar el reconocimiento de texto pequeño.

La arquitectura subyacente es híbrida: combina capas de atención lineal GatedDeltaNet propias de Qwen3.5 con atención completa clásica y un codificador visual tipo Vision Transformer. El modelo tiene 2.616.439.296 parámetros totales y un repositorio de 6,7 GB en safetensors. Esta variante concreta se serializa en formato AutoRound y se distribuye junto a otras dos gemelas (GPTQ y LLM-Compressor) que comparten exactamente los mismos pesos calibrados y solo difieren en el esquema de serialización.

Su relevancia ahora radica en que permite desplegar un parser de documentos de alta fidelidad en hardware modesto: al mantener el codificador visual, las proyecciones de atención lineal, los embeddings y la cabeza de salida en BF16, y cuantizar solo las proyecciones de atención completa y las capas MLP del decodificador, conserva la precisión estructural que exige la tarea. Está orientado a inglés y su licencia es específica (ocria-1-license), no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (GatedDeltaNet de atención lineal + atención completa) con Vision Transformer |
| Parametros totales | 2.616.439.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 42k tokens en el ejemplo de servicio vLLM; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), simétrica, group_size=32; módulos seleccionados en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | ocria-1-license (license: other) |
| Formato de pesos | safetensors (serialización AutoRound); repo de 6,7 GB |

## Arquitectura y entrenamiento

El modelo base OCRia-1 se afina a partir de Qwen3.5-4B, un transformer híbrido que intercala capas de atención lineal recurrente GatedDeltaNet (proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) con capas de atención completa estándar. Sobre esa columna vertebral se acopla un codificador visual de 24 bloques más un patch merger que convierte la imagen de página en tokens visuales alineados con el decodificador de texto. El pipeline es image-text-to-text y el modelo está especializado en producir Markdown y HTML estructurados a partir de imágenes de páginas de PDF.

La cuantización se realizó con Intel AutoRound usando SignRoundConfig (`iters=1000`, `gradient_accumulate_steps=4`, batch efectivo 8), calibración con 512 muestras de NeelNanda/pile-10k a longitud de secuencia 4096, precisión W4A16 simétrica con group_size=32. La decisión técnica clave es selectiva: se mantienen sin cuantizar el codificador visual completo (`model.visual.*`, con `quant_nontext_module=False`), todas las proyecciones de atención lineal GatedDeltaNet, los embeddings (`embed_tokens`) y la cabeza de salida (`lm_head`) en bfloat16. Solo se cuantizan las proyecciones de atención completa (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y las capas MLP (`gate_proj`, `up_proj`, `down_proj`) del decodificador. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de afinado ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Extracción de texto de páginas de PDF a Markdown estructurado, preservando jerarquía de títulos, listas y párrafos.
- Parseo de tablas densas a formato estructurado (Markdown/HTML).
- Interpretación de gráficos y etiquetas de gráficos dentro de documentos.
- Reconocimiento de fórmulas y texto de pequeño tamaño gracias a la preservación en BF16 del codificador visual.
- Grounding de layout: el repositorio incluye `ocria_grounding/` y `fast_layout_models/` para localizar regiones en la página.
- Salida conversacional compatible con la API de chat de vLLM (endpoints_compatible).
- Soporte de plantilla de chat de Qwen3.5 con modo thinking, que debe desactivarse para esta tarea.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte de tool calling ni de razonamiento multi-paso orientado a agentes en la información disponible.

## Casos de uso

- Digitalización de archivos PDF corporativos: renderizar cada página a 300 DPI, redimensionar a ~4,1 megapíxeles y enviar una imagen por petición para obtener Markdown estructurado apto para indexación en un RAG.
- Extracción de tablas financieras: el modelo convierte tablas densas de informes anuales a Markdown/HTML conservando filas y columnas, adecuado para pipelines de análisis de datos.
- Ingesta de documentación técnica para bases de conocimiento: con contexto de hasta 42k tokens en vLLM y prefix caching, se procesan páginas con mucho contenido textual sin truncar.
- Procesamiento de artículos científicos: interpreta fórmulas, gráficos y pies de figura, útil para construir repositorios de literatura con estructura semántica.
- Enriquecimiento de pipelines documentales en producción: al servirse con vLLM y API compatible con OpenAI, se integra como microservicio en flujos existentes de extracción y ETL.
- Extracción con grounding de layout: usando `ocria_grounding/` se localizan regiones (tablas, figuras, bloques de texto) para recortes o verificaciones posteriores.
- Despliegue en hardware de gama media: la cuantización W4A16 reduce la huella de pesos y permite servir el modelo en una sola GPU consumer con suficiente VRAM, algo inviable con el modelo en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la etiqueta `parsebench` y `eval-results`, pero no incluye cifras numéricas de MMLU, HumanEval, GSM8K ni de ParseBench en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados W4A16 ocupan aproximadamente 1,3-1,5 GB (2,6B parámetros a 4 bits más los módulos en BF16); el repo completo pesa 6,7 GB porque incluye pesos en varios formatos y ficheros auxiliares. Con caché KV en fp8 y contexto de 42k, la VRAM total de servicio se sitúa típicamente entre 8 y 16 GB según longitud de contexto y lote.
- GPU recomendadas: A100, H100 o L40S para producción con contexto largo y concurrencia; RTX 4090 y RTX 3090 para desarrollo y despliegues de baja concurrencia.
- Cabe en GPU consumer: sí, en tarjetas con 12-16 GB o más (RTX 4070 Ti, RTX 4080, RTX 4090) usando vLLM con `--kv-cache-dtype fp8` y `--gpu-memory-utilization 0.90`.
- Opciones de despliegue: vLLM >= 0.30 (kernels GPTQ/Marlin, requiere `nvcc` disponible para compilar kernels Triton/CUDA de las capas híbridas), AutoRound y Transformers. Las variantes gemelas GPTQ y LLM-Compressor cubren TGI y Compressed-Tensors respectivamente.
- Latencia y throughput: no disponibles en la información proporcionada. El uso de prefix caching y chunked prefill en vLLM reduce la latencia en cargas con prompts de sistema repetidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-1-W4A16-AutoRound (este) | 2,6B | hasta 42k en servicio | W4A16 AutoRound | ocria-1-license | Hugging Face |
| OCRia-1 (base, BF16) | 2,6B | no disponible | ninguna | ocria-1-license | Hugging Face (llamaindex/OCRia-1) |
| OCRia-1-W4A16-GPTQ | 2,6B | hasta 42k en servicio | W4A16 GPTQ | ocria-1-license | Hugging Face |
| OCRia-1-W4A16-LLM-Compressor | 2,6B | hasta 42k en servicio | W4A16 Compressed-Tensors | ocria-1-license | Hugging Face |

Las tres variantes cuantizadas comparten los mismos pesos calibrados y solo cambian el formato de serialización; la comparación con modelos de OCR de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está documentado.
- El modo thinking de la plantilla de chat de Qwen3.5 está activado por defecto y rompe el formato de salida Markdown/HTML de OCRia-1; debe desactivarse explícitamente (`enable_thinking: False`) y decodificar con `temperature=0.0`.
- Procesa una imagen por petición (`--limit-mm-per-prompt '{"image": 1}'`); no está pensado para múltiples páginas en una sola llamada.
- Requiere preprocesar a 300 DPI y redimensionar a ~4,1 megapíxeles para coincidir con el perfil de evaluación; otras resoluciones pueden degradar la precisión.
- Riesgo de alucinación en tablas y cifras: como todo modelo generativo, puede inventar celdas o valores ausentes; conviene validación posterior en dominios críticos.
- La licencia ocria-1-license es no estándar; es imprescindible revisar sus términos antes de uso comercial.
- La cuantización selectiva deja módulos en BF16, por lo que el ahorro de memoria es menor que en una cuantización completa; aun así, la huella sigue siendo apta para GPU consumer.
- Sesgos específicos no documentados en la información disponible.
- El despliegue en vLLM exige compilar kernels de las capas híbridas al arrancar; entornos sin `nvcc` fallarán.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vishva007/OCRia-1-W4A16-AutoRound
- Modelo base: https://huggingface.co/llamaindex/OCRia-1
- Variante GPTQ: https://huggingface.co/Vishva007/OCRia-1-W4A16-GPTQ
- Variante LLM-Compressor: https://huggingface.co/Vishva007/OCRia-1-W4A16-LLM-Compressor
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Intel AutoRound: https://github.com/intel/auto-round
- Paper referenciado en tags: arxiv:2611.00092 (no verificado en la información disponible)
