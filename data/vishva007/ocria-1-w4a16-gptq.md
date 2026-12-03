# Vishva007/OCRia-1-W4A16-GPTQ

## Resumen

OCRia-1-W4A16-GPTQ es una versión cuantizada a 4 bits (W4A16) del modelo multimodal OCRia-1, desarrollado originalmente por LlamaIndex y afinado a partir de Qwen/Qwen3.5-4B. Esta variante concreta ha sido producida por el usuario Vishva007 mediante Intel AutoRound (configuración SignRound) y serializada en formato AutoGPTQ para su uso directo con vLLM, TGI y AutoGPTQ. El modelo resuelve el problema de la conversión de documentos visuales (PDF, imágenes de páginas) a Markdown estructurado, incluyendo tablas densas, gráficos y fórmulas, con preservación de la estructura de layout.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue eficiente: al reducir los pesos a 4 bits con activaciones en 16 bits, disminuye los requisitos de VRAM manteniendo módulos críticos (encoder visual, capas de atención lineal GatedDeltaNet, embeddings y cabeza de salida) en BF16 para no degradar la fidelidad del OCR. El modelo base cuenta con 2.616.439.296 parámetros y una arquitectura híbrida que combina atención lineal, atención completa y Vision Transformer.

Esta es una de tres serializaciones equivalentes publicadas por el mismo autor (GPTQ, AutoRound y LLM-Compressor), que comparten exactamente los mismos pesos calibrados y solo difieren en el esquema de serialización. Está pensada para pipelines de parsing documental en producción donde el rendimiento por página y la estabilidad numérica en documentos largos son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal (Qwen3.5: GatedDeltaNet linear attention + self-attention completa + Vision Transformer) |
| Parametros totales | 2.616.439.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 42k tokens (configuración de servicio recomendada con `--max-model-len 42k`) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), simétrica, group_size=32; módulos selectos preservados en BF16 |
| Idiomas soportados | en |
| Licencia | ocria-1-license (other) |
| Formato de pesos | safetensors con serialización AutoGPTQ (`auto-gptq`); repo de 6.7 GB |
| Modelo base | llamaindex/OCRia-1 (fine-tune de Qwen/Qwen3.5-4B) |
| Algoritmo de cuantización | Intel AutoRound (SignRoundConfig, iters=1000, gradient_accumulate_steps=4, batch efectivo 8) |
| Calibración | 512 muestras a longitud 4096 (NeelNanda/pile-10k) |
| Módulos no cuantizados | Vision encoder y merger (`model.visual.*`), capas de atención lineal (`linear_attn.*`), `embed_tokens`, `lm_head` (todos en BF16) |
| Módulos cuantizados | Proyecciones de self-attention (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y MLP (`gate_proj`, `up_proj`, `down_proj`) |
| Runtimes compatibles | vLLM >= 0.30 (kernels GPTQ/Marlin), TGI, AutoGPTQ |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base OCRia-1 se construye sobre la arquitectura Qwen3.5, que combina capas de atención lineal recurrente GatedDeltaNet con capas de self-attention completa y un Vision Transformer de 24 bloques más un patch merger. Esta hibridación busca mantener estabilidad numérica y eficiencia en contextos largos, algo especialmente relevante para páginas de documento con mucho contenido visual y textual. El modelo está afinado específicamente para la tarea de parsing documental a Markdown/HTML estructurado, con soporte para grounding de layout.

La cuantización aplicada en esta variante es selectiva: se cuantizan a 4 bits las proyecciones estándar de self-attention y las capas MLP del decodificador de lenguaje, mientras que se preservan en BF16 el encoder visual completo, el merger de parches, todas las proyecciones de atención lineal GatedDeltaNet (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), los embeddings y la cabeza de salida. Esta decisión de diseño busca evitar la degradación en texto pequeño, fórmulas y etiquetas de gráficos, así como mantener la estabilidad numérica en páginas largas. La calibración se realizó con 512 muestras del dataset pile-10k a longitud de secuencia 4096, con grupo simétrico de tamaño 32 compatible con los kernels Marlin/GPTQ de vLLM. No se dispone de información sobre el número de tokens de entrenamiento ni sobre si hubo RLHF/DPO en el modelo base.

## Capacidades

- Conversión de imágenes de páginas de documento (PDF renderizado) a Markdown estructurado, incluyendo tablas densas y gráficos.
- Parsing de documentos con preservación de layout mediante grounding visual (el repo incluye `ocria_grounding/` y `fast_layout_models/`).
- Procesamiento de tablas complejas y estructuras tabulares anidadas.
- Reconocimiento de fórmulas y texto pequeño dentro de figuras y gráficos.
- Salida en formato Markdown y HTML estructurado.
- Soporte de prompt de sistema específico (`prompt.txt`) que define el formato de salida esperado.
- Modo thinking desactivable mediante `enable_thinking: False` en el chat template (etiquetas think del template de Qwen3.5).
- Capacidad multimodal image-text-to-text (una imagen por petición recomendada).
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo convierte páginas escaneadas en Markdown con tablas de líneas de detalle, aprovechando la preservación en BF16 del encoder visual para no perder importes y códigos en texto pequeño.
- Extracción de tablas financieras de informes anuales: gracias al contexto de 42k tokens y a la atención lineal GatedDeltaNet preservada, puede procesar páginas densas con múltiples tablas sin degradación numérica.
- Parsing de artículos científicos: reconoce fórmulas y gráficos con etiquetas, útil para pipelines de indexación de papers en bases de conocimiento RAG.
- Construcción de corpus RAG a partir de PDFs corporativos: el modelo genera Markdown limpio y estructurado que se puede trocear y embeber directamente en un pipeline de recuperación.
- Procesamiento de documentación técnica con diagramas: la salida estructurada permite capturar el contenido de gráficos y figuras junto con su texto asociado.
- Servicio de OCR como API interna: despliegue con vLLM y API compatible con OpenAI, con `--limit-mm-per-prompt '{"image": 1}'` para servir una página por petición y decodificación greedy (`temperature=0.0`) para reproducibilidad.
- Extracción de datos de formularios y documentos administrativos: el grounding de layout permite localizar campos y valores en la página antes de serializarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de ParseBench ni comparativas numéricas con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 6.7 GB; con pesos W4A16 y módulos selectos en BF16, se estima un consumo en torno a 8-12 GB para el modelo en sí, más la caché KV (configurable en fp8) y el overhead de vLLM.
- GPU recomendadas: A100, H100, L40S para producción con throughput alto; RTX 4090 (24 GB) es viable para servir el modelo con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 16 GB si se limita el contexto y se usa `--kv-cache-dtype fp8`.
- Opciones de despliegue: vLLM >= 0.30 (recomendado, kernels GPTQ/Marlin), TGI, AutoGPTQ. El arranque requiere `nvcc` disponible para compilar kernels Triton/CUDA de las capas híbridas de Qwen3.5 (incluido en imágenes `vllm/vllm-openai`).
- Configuración de servicio sugerida: `--max-model-len 42k`, `--kv-cache-dtype fp8`, `--gpu-memory-utilization 0.90`, `--enable-prefix-caching`, `--enable-chunked-prefill`, `--dtype bfloat16`, `--trust-remote-code`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Preprocesado de entrada: renderizar a 300 DPI y reescalar a ~4.1 megapíxeles (~210 DPI en US Letter) para coincidir con el perfil de evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vishva007/OCRia-1-W4A16-GPTQ | 2.616 M | 42k (servicio) | AutoGPTQ safetensors | ocria-1-license | Hugging Face |
| Vishva007/OCRia-1-W4A16-AutoRound | 2.616 M | 42k (servicio) | AutoRound | ocria-1-license | Hugging Face |
| Vishva007/OCRia-1-W4A16-LLM-Compressor | 2.616 M | 42k (servicio) | Compressed-Tensors | ocria-1-license | Hugging Face |
| llamaindex/OCRia-1 (base) | 2.616 M | no disponible | safetensors BF16 | ocria-1-license | Hugging Face |

Las tres variantes cuantizadas comparten exactamente los mismos pesos calibrados y solo difieren en el esquema de serialización; la elección depende del runtime objetivo (vLLM con kernels GPTQ/Marlin para las tres, TGI y AutoGPTQ para la variante GPTQ, Transformers y AutoRound para la variante AutoRound, y Compressed-Tensors/Neural Magic para la de LLM-Compressor). No se dispone de datos de benchmarks para comparar el rendimiento frente al modelo base sin cuantizar.

## Limitaciones y advertencias

- Licencia `ocria-1-license` (other): es necesario revisar el archivo LICENSE del repo para confirmar las condiciones de uso comercial antes de desplegar en producción.
- Modelo entrenado y evaluado únicamente en inglés; el rendimiento en otros idiomas no está garantizado.
- El modo thinking de Qwen3.5 está activado por defecto en el chat template y rompe el formato de salida Markdown/HTML de OCRia-1; es obligatorio pasar `enable_thinking: False`.
- Se recomienda decodificación greedy (`temperature=0.0`) para reproducibilidad; otros parámetros de muestreo pueden degradar la estructura de salida.
- Una imagen por petición (`--limit-mm-per-prompt '{"image": 1}'`): el modelo no está diseñado para múltiples páginas simultáneas en una sola llamada.
- Riesgo de alucinación en tablas muy densas o texto de baja resolución; el preprocesado a ~4.1 MP es importante para mantener la fidelidad.
- La cuantización selectiva preserva módulos críticos, pero no se han publicado métricas que cuantifiquen la pérdida de calidad frente al modelo base en BF16.
- Requiere `--trust-remote-code` y compilación de kernels Triton/CUDA al arrancar, lo que añade complejidad al despliegue.
- El contexto de 42k tokens es una configuración de servicio recomendada, no necesariamente la longitud máxima nativa del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/OCRia-1-W4A16-GPTQ
- Variante AutoRound: https://huggingface.co/Vishva007/OCRia-1-W4A16-AutoRound
- Variante LLM-Compressor: https://huggingface.co/Vishva007/OCRia-1-W4A16-LLM-Compressor
- Modelo base OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Intel AutoRound: https://github.com/intel/auto-round
- Paper de referencia (arXiv): arxiv:2611.00092
