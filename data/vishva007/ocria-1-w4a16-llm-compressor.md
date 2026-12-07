# Vishva007/OCRia-1-W4A16-LLM-Compressor

## Resumen

OCRia-1-W4A16-LLM-Compressor es una versión cuantizada a 4 bits en pesos y 16 bits en activaciones (W4A16) del modelo multimodal OCRia-1, desarrollado originalmente por LlamaIndex. El modelo base parte de Qwen/Qwen3.5-4B y está especializado en la conversión de imágenes de documentos (páginas PDF, tablas, gráficos y fórmulas) a Markdown y HTML estructurado. Esta variante concreta ha sido cuantizada por el usuario Vishva007 utilizando Intel AutoRound con el esquema Compressed-Tensors de llm-compressor, lo que permite servir el modelo con vLLM aprovechando los kernels Marlin.

El modelo conserva la arquitectura híbrida de Qwen3.5, que combina capas de atención lineal GatedDeltaNet con atención completa y un codificador visual Vision Transformer de 24 bloques. La cuantización se ha aplicado de forma selectiva: solo las proyecciones de self-attention y las capas MLP del decodificador de lenguaje se han comprimido a 4 bits, mientras que el codificador visual, las capas de atención lineal, los embeddings y la cabeza de salida permanecen en BF16 para preservar la fidelidad en la extracción de texto pequeño, tablas densas y etiquetas de gráficos.

Con 3.016 millones de parámetros totales y un repositorio de 6,7 GB, esta variante está pensada para despliegues de parsing documental en producción donde el ahorro de VRAM y el throughput importan. Es relevante ahora porque reduce los requisitos de memoria de un modelo multimodal de 4B especializado en OCR, manteniendo la compatibilidad con vLLM y con la API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (GatedDeltaNet linear attention + full self-attention + Vision Transformer) |
| Parametros totales | 3.016.209.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 42k tokens en el ejemplo de despliegue vLLM (max-model-len 42k) |
| Tipos de cuantizacion | W4A16, simétrica, group_size=32; módulos selectivos en BF16 |
| Idiomas soportados | en |
| Licencia | ocria-1-license (license: other) |
| Formato de pesos | safetensors (Compressed-Tensors / llm-compressor), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base OCRia-1 se construye sobre Qwen3.5-4B, un transformer híbrido que intercala capas de atención lineal recurrente GatedDeltaNet con capas de atención completa, e incorpora un codificador visual de 24 bloques con un patch merger. Esta combinación permite procesar páginas de documento de alta resolución manteniendo estabilidad numérica en secuencias largas, algo crítico cuando se renderizan páginas a 300 DPI y se reducen a aproximadamente 4,1 megapíxeles.

La cuantización se realizó con Intel AutoRound (SignRoundConfig, iters=1000, gradient_accumulate_steps=4, batch efectivo de 8) sobre 512 muestras de calibración de NeelNanda/pile-10k con longitud de secuencia 4096. Se aplicó preservación selectiva de capas: el codificador visual completo (model.visual.*), las proyecciones de atención lineal (in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj), los embeddings y el lm_head se mantienen en bfloat16. Solo las proyecciones q_proj, k_proj, v_proj, o_proj y las capas MLP (gate_proj, up_proj, down_proj) del decodificador se cuantizan a 4 bits. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre el pipeline de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Parsing de documentos: convierte páginas de PDF e imágenes en Markdown y HTML estructurado, incluyendo tablas, listas y jerarquía de encabezados.
- Reconocimiento de tablas densas: preserva la estructura de tablas complejas gracias a la conservación del codificador visual en BF16.
- Extracción de fórmulas y gráficos: mantiene la fidelidad en etiquetas de gráficos y fórmulas matemáticas.
- Layout grounding: incluye utilidades de grounding de layout (ocria_grounding/, fast_layout_models/) empaquetadas en el repositorio.
- Procesamiento multimodal imagen-texto: pipeline image-text-to-text con una imagen por petición en la configuración recomendada.
- Integración con tooling de producción: compatible con vLLM, Transformers, AutoGPTQ, AutoRound y TGI según el formato de serialización elegido.
- API compatible con OpenAI a través del servidor vLLM.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Digitalización masiva de PDFs a Markdown: el modelo convierte páginas renderizadas a 300 DPI en Markdown estructurado, adecuado para pipelines de ingesta documental donde se necesita preservar tablas y jerarquía de secciones. La ventana de 42k tokens permite procesar páginas con mucho contenido textual.
- Extracción de tablas financieras: gracias a que el codificador visual y el merger permanecen en BF16, el modelo mantiene la estructura de tablas densas, lo que lo hace útil para informes trimestrales y balances que deben convertirse a formatos tabulares procesables.
- Procesamiento de artículos científicos: la preservación de fórmulas y etiquetas de gráficos permite convertir papers en Markdown con ecuaciones y referencias a figuras, alimentando bases de conocimiento técnicas.
- Servicio de OCR como API interna: desplegado con vLLM y la API compatible con OpenAI, se puede exponer como endpoint de parsing documental para aplicaciones internas, con decodificación greedy (temperature=0.0) para salidas deterministas.
- Indexación para RAG documental: la salida Markdown estructurada se puede trocear y vectorizar directamente, mejorando la calidad de recuperación frente a OCR plano, en pipelines de retrieval-augmented generation sobre corpus de PDFs.
- Automatización de facturas y albaranes: el modelo extrae campos y tablas de documentos comerciales escaneados, integrándose en flujos de contabilidad o ERP mediante el endpoint HTTP de vLLM.
- Procesamiento de documentación técnica con gráficos: la conservación de las capas de atención lineal en BF16 aporta estabilidad numérica en páginas largas, útil para manuales técnicos con diagramas y tablas de especificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta parsebench pero no incluye cifras concretas de evaluación para esta variante cuantizada ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 6,7 GB; con cuantización W4A16 y caché KV en fp8, un despliegue con max-model-len de 42k requiere previsiblemente una GPU con al menos 16-24 GB de VRAM, aunque no se proporcionan cifras exactas en la información disponible.
- GPU recomendadas: el ejemplo oficial usa vLLM con gpu-memory-utilization 0.90 y requiere toolkit CUDA con nvcc para compilar kernels Triton/CUDA de las capas híbridas al arrancar. GPU de clase profesional (A100, H100, L40S) son adecuadas; una RTX 4090 de 24 GB podría alojar el modelo, pero no se confirma en la documentación.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB con contexto reducido, aunque no está verificado en la información disponible.
- Opciones de despliegue: vLLM >= 0.30 (formato Compressed-Tensors/Marlin), Transformers, AutoGPTQ y TGI según la variante de serialización (GPTQ, AutoRound o LLM-Compressor). Se recomienda habilitar prefix caching y chunked prefill.
- Latencia y throughput: no disponibles. La configuración recomendada limita a una imagen por prompt y usa decodificación greedy con max_tokens=24576.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-1-W4A16-LLM-Compressor | 3.016 M | hasta 42k (config vLLM) | W4A16 selectiva | ocria-1-license | Hugging Face (Vishva007) |
| OCRia-1 (base, LlamaIndex) | no disponible | no disponible | BF16 | ocria-1-license | Hugging Face (llamaindex) |
| OCRia-1-W4A16-GPTQ (OpenTensorLab) | 3.016 M | hasta 42k | W4A16, formato AutoGPTQ | ocria-1-license | Hugging Face |
| OCRia-1-W4A16-AutoRound (OpenTensorLab) | 3.016 M | hasta 42k | W4A16, formato AutoRound | ocria-1-license | Hugging Face |

Las tres variantes cuantizadas comparten los mismos pesos de calibración SignRound y solo difieren en el esquema de serialización, por lo que su rendimiento debería ser equivalente; la elección depende del runtime objetivo (vLLM con kernels Marlin, Transformers o AutoGPTQ).

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para inglés (en); el rendimiento en otros idiomas, incluido el castellano, no está documentado.
- Modo thinking: el template de chat de Qwen3.5 activa el razonamiento por defecto, lo que rompe el formato de salida Markdown/HTML de OCRia-1. Es obligatorio desactivarlo (enable_thinking: False) en producción.
- Decodificación: se recomienda temperatura 0.0 (greedy) para salidas deterministas; otros parámetros de muestreo pueden degradar la estructura de la salida.
- Una imagen por petición: la configuración de referencia limita a una imagen por prompt, lo que condiciona el procesamiento de documentos multipágina.
- Riesgo de alucinación: como todo modelo generativo, puede inventar contenido en zonas de baja calidad de imagen o en tablas muy densas; no se documentan tasas de error específicas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia: ocria-1-license (license: other); es necesario revisar el archivo LICENSE del repositorio antes de uso comercial, ya que no es una licencia estándar tipo Apache o MIT.
- Dependencia de kernels: el arranque con vLLM requiere compilar kernels Triton/CUDA de las capas híbridas, lo que exige nvcc disponible en el entorno.
- Cuantización selectiva: aunque se preservan los módulos sensibles en BF16, la cuantización W4A16 puede introducir degradaciones menores en comparación con el modelo base en BF16; no se aportan métricas comparativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/OCRia-1-W4A16-LLM-Compressor
- Modelo base: https://huggingface.co/llamaindex/OCRia-1
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante GPTQ: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-GPTQ
- Variante AutoRound: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-AutoRound
- Intel AutoRound: https://github.com/intel/auto-round
- Paper de referencia (arXiv): arxiv:2611.00092
