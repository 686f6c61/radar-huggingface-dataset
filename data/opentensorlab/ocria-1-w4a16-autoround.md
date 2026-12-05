# OpenTensorLab/OCRia-1-W4A16-AutoRound

## Resumen

OCRia-1-W4A16-AutoRound es la versión cuantizada en W4A16 (pesos a 4 bits, activaciones a 16 bits) de OCRia-1, un modelo de parseo de documentos desarrollado por LlamaIndex y cuantizado por OpenTensorLab con Intel AutoRound. El modelo base, llamaindex/OCRia-1, es un fine-tuning de Qwen3.5-4B (arquitectura híbrida con atención lineal GatedDeltaNet, autoatención completa y Vision Transformer) orientado a tareas de OCR, extracción de tablas, gráficos y conversión de páginas a Markdown. Esta variante en concreto usa el formato de serialización AutoRound y es compatible de forma directa con vLLM (kernels GPTQ/Marlin) y Hugging Face Transformers.

La cuantización se ha diseñado específicamente para preservar la fidelidad del OCR: el encoder de visión, las capas de atención lineal, los embeddings y la cabeza de salida se mantienen en bfloat16, cuantizando solo las proyecciones de autoatención y los MLP del decodificador. El resultado es un modelo de unos 2.616 millones de parámetros que reduce los requisitos de VRAM a la vez que mantiene el rendimiento en documentos densos. Es relevante ahora porque permite desplegar un parseador de documentos de calidad en hardware modesto, con soporte de contexto largo y salida estructurada en Markdown.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: GatedDeltaNet (atención lineal recurrente) + autoatención completa + Vision Transformer (24 bloques visuales) |
| Parametros totales | 2.616.439.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 42k (según ejemplo de despliegue con vLLM; máximo nativo no disponible) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), simétrica, group_size 32; partes visuales, atención lineal, embeddings y lm_head en BF16 |
| Idiomas soportados | Inglés (según metadatos de la model card) |
| Licencia | ocria-1-license (licencia "other"; consultar LICENSE para condiciones) |
| Formato de pesos | safetensors (schema AutoRound, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base OCRia-1 es un fine-tuning de Qwen3.5-4B, una arquitectura híbrida que combina capas de atención lineal recurrente GatedDeltaNet con capas de autoatención completa y un Vision Transformer de 24 bloques como encoder visual con patch merger. Esta combinación permite procesar páginas de documentos de alta resolución manteniendo estabilidad numérica en secuencias largas. La model card no detalla el número de tokens ni la composición del dataset de entrenamiento del modelo base.

La cuantización W4A16 se realizó con Intel AutoRound (SignRoundConfig, 1000 iteraciones, gradient_accumulate_steps 4, batch efectivo 8), calibrando con 512 muestras de longitud 4096 del dataset NeelNanda/pile-10k. Para no degradar el OCR se aplicó una preservación selectiva de capas: el encoder visual y el merger completos (model.visual.*), todas las proyecciones de GatedDeltaNet (in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj), embed_tokens y lm_head permanecen en bfloat16. Solo se cuantizan q_proj, k_proj, v_proj, o_proj y los MLP (gate_proj, up_proj, down_proj) de las capas de lenguaje. No hay información sobre RLHF o DPO en la model card.

## Capacidades

- Parseo de documentos a Markdown estructurado (el prompt incluido devuelve bloques de código Markdown).
- OCR de texto en páginas renderizadas como imagen (entrada una página por petición).
- Extracción de tablas densas con estructura preservada.
- Interpretación de gráficos (charts) y extracción de su contenido.
- Reconocimiento de fórmulas y etiquetas de pequeño tamaño, protegido por el encoder visual sin cuantizar.
- Grounding de layout mediante los módulos auxiliares incluidos (ocria_grounding/, fast_layout_models/).
- Modo de razonamiento (thinking) heredado de Qwen3.5, aunque debe desactivarse para este caso de uso.
- Entrada imagen-texto a texto (pipeline image-text-to-text), con límite de 1 imagen por prompt en el ejemplo de vLLM.

## Casos de uso

- Digitalización de archivos PDF: renderizar páginas a 300 DPI con pymupdf y convertirlas a Markdown manteniendo tablas y estructura, ideal para archivar documentación histórica.
- Indexación para RAG empresarial: convertir contratos, informes y manuales en Markdown limpio para alimentar pipelines de recuperación con chunking respetando la estructura del documento.
- Extracción de tablas financieras: parsear informes anuales o facturas escaneadas donde la estructura tabular densa es crítica, gracias a la cuantización selectiva que preserva la fidelidad de las tablas.
- Procesamiento de formularios escaneados: transcribir formularios con campos pequeños y etiquetas, aprovechando el encoder visual en BF16 que evita degradación en texto pequeño.
- Automatización de ingesta documental en producción: servir el modelo con vLLM tras una API compatible con OpenAI, integrándolo en pipelines batch de conversión masiva de documentos.
- Sistemas de búsqueda documental: generar descripciones y metadatos estructurados a partir de gráficos y diagramas para hacerlos buscables.
- Despliegue en hardware limitado: la versión W4A16 reduce la huella de memoria respecto al modelo BF16, permitiendo servirlo en GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag "parsebench" y "eval-results", pero no incluye cifras concretas de evaluación.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 6,7 GB; con pesos W4A16 y activaciones BF16, una inferencia debería caber holgamente en una GPU de 12-16 GB (estimación, dato oficial no disponible).
- GPU recomendadas: cualquier GPU moderna con soporte de kernels Marlin/GPTQ en vLLM (por ejemplo RTX 4090, A100, L4); dato oficial no disponible.
- Encaja en GPUs de consumo: sí, por tamaño de repositorio (6,7 GB) debería funcionar en una RTX 4090 o similar; estimación, no confirmado.
- Despliegue: vLLM (>= 0.30) con kernels GPTQ/Marlin es el runtime objetivo; también compatible con Hugging Face Transformers y AutoRound. Se recomienda --kv-cache-dtype fp8, prefix caching y chunked prefill.
- Requisitos adicionales: toolkit CUDA con nvcc disponible, ya que las capas híbridas de Qwen3.5 compilan kernels Triton/CUDA al arrancar.
- Latencia y throughput: no disponible.
- Configuración recomendada: temperature 0.0 (decodificación greedy), enable_thinking desactivado, máximo 24576 tokens de salida, 1 imagen por prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato serializacion | Runtimes objetivo | Licencia |
|---|---|---|---|---|---|
| OpenTensorLab/OCRia-1-W4A16-AutoRound | 2.616 M | W4A16, group_size 32 | AutoRound | vLLM (GPTQ/Marlin), Transformers, AutoRound | ocria-1-license |
| OpenTensorLab/OCRia-1-W4A16-GPTQ | 2.616 M (mismos pesos) | W4A16, group_size 32 | AutoGPTQ | vLLM (GPTQ/Marlin), TGI, AutoGPTQ | ocria-1-license |
| OpenTensorLab/OCRia-1-W4A16-LLM-Compressor | 2.616 M (mismos pesos) | W4A16, group_size 32 | Compressed-Tensors | vLLM (Compressed-Tensors/Marlin), Neural Magic | ocria-1-license |
| llamaindex/OCRia-1 (base) | no disponible | BF16 (sin cuantizar) | safetensors | Transformers, vLLM | ocria-1-license |

Las tres variantes cuantizadas comparten exactamente los mismos pesos calibrados con SignRound y difieren solo en el esquema de serialización, de modo que la elección depende del runtime preferido.

## Limitaciones y advertencias

- El modo thinking de Qwen3.5 está activado por defecto en la plantilla de chat y rompe el formato estructurado Markdown/HTML del modelo; debe desactivarse explícitamente (enable_thinking: False).
- Se recomienda decodificación greedy (temperature 0.0); el uso de muestreo con temperatura puede degradar la fidelidad del OCR.
- El ejemplo de despliegue limita a 1 imagen por prompt, lo que restringe el procesamiento multi-página por petición.
- Los metadatos indican solo inglés como idioma; el rendimiento en documentos en castellano no está documentado.
- La licencia es "other" (ocria-1-license); hay que revisar el archivo LICENSE antes de cualquier uso comercial, ya que las condiciones no se detallan en la model card.
- La cuantización W4A16 puede introducir una pequeña degradación frente al modelo BF16 original; la mitigación aplicada (capas visuales y de atención lineal sin cuantizar) reduce pero no elimina este riesgo.
- Las capas híbridas requieren compilación de kernels Triton/CUDA en el arranque de vLLM, lo que alarga el tiempo de puesta en marcha.
- Como en todo modelo de OCR, existe riesgo residual de alucinación en zonas ilegibles o dañadas del documento; se recomienda validación en flujos críticos.
- Datos de benchmarks no disponibles: no hay cifras publicadas para comparar objetivamente su rendimiento frente a otros parseadores.

## Enlaces

- Repositorio del modelo cuantizado: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-AutoRound
- Modelo base: https://huggingface.co/llamaindex/OCRia-1
- Modelo origen de la arquitectura: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante GPTQ: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-GPTQ
- Variante LLM-Compressor: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-LLM-Compressor
- Intel AutoRound: https://github.com/intel/auto-round
- Artículo arXiv referenciado en metadatos: arxiv:2611.00092
