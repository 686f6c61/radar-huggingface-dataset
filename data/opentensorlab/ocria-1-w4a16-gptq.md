# OpenTensorLab/OCRia-1-W4A16-GPTQ

## Resumen

OCRia-1-W4A16-GPTQ es una versión cuantizada a 4 bits (W4A16) del modelo multimodal OCRia-1 de LlamaIndex, publicada por OpenTensorLab. El modelo base es un ajuste fino de Qwen3.5-4B orientado a la conversión de documentos visuales (páginas PDF, tablas, gráficos, fórmulas) en Markdown y HTML estructurado. Esta variante reduce el peso de los pesos a 4 bits mediante Intel AutoRound con exportación al esquema AutoGPTQ, manteniendo las activaciones en 16 bits, lo que permite servir el modelo en GPUs de consumo con vLLM y kernels GPTQ/Marlin.

El modelo conserva la arquitectura híbrida de Qwen3.5: capas de atención lineal GatedDeltaNet combinadas con atención completa, más un codificador visual de tipo Vision Transformer. La cuantización es selectiva: el codificador visual, el merger de parches, las proyecciones de atención lineal, los embeddings y la cabeza de salida permanecen en BF16 para preservar la fidelidad en texto pequeño, tablas densas y etiquetas de gráficos. Solo las proyecciones de autoatención estándar y las capas MLP del decodificador están cuantizadas.

Con 2.616 millones de parámetros y un repositorio de 6,7 GB, esta ficha es relevante para equipos que necesitan un pipeline de parsing documental autoalojado, con contexto largo (la receta de servicio sugiere hasta 42k tokens) y compatibilidad directa con vLLM, TGI y AutoGPTQ. La licencia es propia (ocria-1-license), no estándar, y debe revisarse antes de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal: GatedDeltaNet (atención lineal) + autoatención completa + Vision Transformer (Qwen3.5) |
| Parámetros totales | 2.616.439.296 (~2,6 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 42k tokens en la receta de servicio vLLM; longitud nativa del modelo base no disponible |
| Tipos de cuantización | W4A16 (4 bits pesos, 16 bits activaciones), simétrica, group_size=32; módulos selectivos en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | ocria-1-license (licencia propia, no estándar) |
| Formato de pesos | safetensors con esquema AutoGPTQ (auto-gptq); repo de 6,7 GB |

## Arquitectura y entrenamiento

El modelo base OCRia-1 se construye sobre Qwen3.5-4B, un transformer híbrido que intercala capas de atención lineal recurrente GatedDeltaNet con capas de autoatención completa, e incorpora un codificador visual con 24 bloques y un patch merger. Esta variante cuantizada aplica Intel AutoRound con `SignRoundConfig` (1000 iteraciones, acumulación de gradiente de 4 pasos, batch efectivo de 8) sobre 512 muestras de calibración de `NeelNanda/pile-10k` a longitud de secuencia 4096. La cuantización es selectiva: se excluyen el codificador visual completo (`model.visual.*`, con `quant_nontext_module=False`), todas las proyecciones de atención lineal (`linear_attn.*`: `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), los embeddings (`embed_tokens`) y la cabeza de salida (`lm_head`), que permanecen en bfloat16. Solo se cuantizan `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del decodificador.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). La model card menciona componentes auxiliares empaquetados (`prompt.txt`, `ocria_grounding/`, `fast_layout_models/`, `parse_rl_utils/`, `examples/`), lo que sugiere un pipeline de grounding de layout y utilidades de parseo con RL, pero no se aportan cifras. La innovación técnica destacable de esta release es la preservación selectiva de capas para mantener la fidelidad OCR tras la cuantización, junto con la disponibilidad del mismo conjunto de pesos en tres serializaciones (AutoGPTQ, AutoRound, Compressed-Tensors) para distintos runtimes.

## Capacidades

- Conversión de imágenes de páginas de documento a Markdown y HTML estructurado.
- Parsing de tablas densas preservando la estructura de celdas y filas.
- Extracción de fórmulas y texto pequeño con alta fidelidad (codificador visual sin cuantizar).
- Interpretación de gráficos y etiquetas de gráficos.
- Grounding de layout: localización de regiones en la página mediante los módulos auxiliares empaquetados.
- Procesamiento multimodal imagen-texto en una sola pasada por página (una imagen por petición en la receta recomendada).
- Soporte de contexto largo para páginas complejas (hasta 42k tokens en la configuración de servicio sugerida).
- Compatibilidad con API OpenAI a través de vLLM, incluyendo prefix caching y chunked prefill.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.
- Capacidad multilingüe limitada al inglés según el campo `language`.

## Casos de uso

- Digitalización de archivos PDF escaneados: renderizar cada página a 300 DPI, redimensionar a ~4,1 megapíxeles y enviar al modelo para obtener Markdown con estructura de encabezados, listas y tablas, listo para indexar en un sistema de recuperación.
- Extracción de tablas financieras: el modelo convierte tablas densas de informes anuales en HTML/Markdown preservando la alineación de columnas, gracias a que el codificador visual y el merger permanecen en BF16 y no degradan la estructura.
- Procesamiento de documentación técnica con fórmulas: artículos científicos y manuales con expresiones matemáticas se convierten a Markdown con fórmulas preservadas, aprovechando la preservación de las capas de atención lineal para estabilidad numérica en páginas largas.
- Construcción de pipelines RAG sobre corpus documentales: servir el modelo con vLLM y `--enable-prefix-caching` para procesar lotes de páginas con el mismo prompt de sistema, reduciendo el coste de prefill repetido.
- Análisis de gráficos en informes: extracción de etiquetas y series de gráficos de barras o líneas para su posterior tabulación, gracias a la interpretación visual del codificador.
- Servicio autoalojado en GPU de consumo: desplegar la variante W4A16 en una RTX 4090 o similar para procesar documentos sin depender de APIs externas, con kernels Marlin/GPTQ en vLLM.
- Ingesta de contratos y formularios: conversión a Markdown estructurado para extracción posterior de campos mediante reglas o modelos menores, manteniendo el layout de secciones y tablas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 6,7 GB; con pesos W4A16 y caché KV en fp8, se estima un consumo en torno a 8-12 GB para contexto moderado, aunque no se aportan cifras oficiales.
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabe en GPUs de consumo con al menos 12-16 GB de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB); en GPUs de 8 GB requeriría reducir contexto y caché KV.
- Opciones de despliegue: vLLM >= 0.30 (kernels GPTQ/Marlin), TGI, AutoGPTQ, Transformers. La model card incluye comando `vllm serve` con `--max-model-len 42k`, `--kv-cache-dtype fp8`, `--gpu-memory-utilization 0.90`, `--enable-prefix-caching` y `--enable-chunked-prefill`.
- Requisito adicional: el toolkit CUDA (`nvcc`) debe estar disponible en el entorno porque las capas híbridas de Qwen3.5 compilan kernels Triton/CUDA al arrancar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-1-W4A16-GPTQ (esta ficha) | ~2,6B | hasta 42k en servicio | W4A16 GPTQ | ocria-1-license | Hugging Face |
| llamaindex/OCRia-1 (base) | ~2,6B | no disponible | BF16 | ocria-1-license | Hugging Face |
| OpenTensorLab/OCRia-1-W4A16-AutoRound | ~2,6B | hasta 42k en servicio | W4A16 AutoRound | ocria-1-license | Hugging Face |
| OpenTensorLab/OCRia-1-W4A16-LLM-Compressor | ~2,6B | hasta 42k en servicio | W4A16 Compressed-Tensors | ocria-1-license | Hugging Face |

Las tres variantes cuantizadas comparten exactamente los mismos pesos calibrados con SignRound y solo difieren en el esquema de serialización. No se dispone de datos de rendimiento comparado con otros modelos OCR en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado principalmente en inglés, puede degradarse en documentos en otros idiomas.
- Riesgo de alucinación: como todo modelo generativo, puede inventar celdas, filas o texto no presentes en la imagen; se recomienda decodificación greedy (`temperature=0.0`) y validación posterior.
- El modo thinking debe permanecer desactivado (`enable_thinking: False`); la plantilla de chat de Qwen3.5 lo activa por defecto y rompe el formato de salida Markdown/HTML estructurado.
- Una imagen por petición en la configuración recomendada (`--limit-mm-per-prompt '{"image": 1}'`); el procesamiento multipágina requiere orquestación externa.
- La licencia `ocria-1-license` es propia y no estándar; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- El modelo está etiquetado solo para inglés (`en`), lo que limita su uso en corpus en castellano u otros idiomas.
- La cuantización selectiva preserva calidad, pero introduce una dependencia fuerte de los kernels GPTQ/Marlin de vLLM; otros runtimes pueden no soportar la combinación de módulos cuantizados y BF16.
- Requiere `--trust-remote-code` en vLLM y compilación de kernels al arrancar, lo que añade tiempo de inicio y dependencia del toolkit CUDA.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su uso en pipelines agénticos sin validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-GPTQ
- Modelo base: https://huggingface.co/llamaindex/OCRia-1
- Modelo origen de la arquitectura: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante AutoRound: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-AutoRound
- Variante LLM-Compressor: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-LLM-Compressor
- Intel AutoRound: https://github.com/intel/auto-round
- Paper de referencia: arxiv:2611.00092 (según tags del repositorio)
