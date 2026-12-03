# Vishva007/OCRia-1-W4A16-LLM-Compressor

## Resumen

OCRia-1-W4A16-LLM-Compressor es una versión cuantizada a 4 bits de pesos y 16 bits de activaciones (W4A16) del modelo multimodal OCRia-1, desarrollado por LlamaIndex y afinado a partir de Qwen3.5-4B. El modelo original está especializado en el parseo de documentos: convierte imágenes de páginas (PDF renderizado, capturas) en Markdown y HTML estructurado, preservando tablas densas, gráficos y fórmulas. Esta variante concreta la publica el usuario Vishva007 y aplica la receta de cuantización de Intel AutoRound con exportación al formato Compressed-Tensors de llm-compressor, pensado para servirse con vLLM.

La relevancia de esta ficha radica en que reduce los requisitos de memoria de un modelo de 3.016 millones de parámetros manteniendo en BF16 los módulos críticos para la fidelidad OCR: el codificador visual completo (24 bloques y el patch merger), las proyecciones de atención lineal del bloque GatedDeltaNet, los embeddings y la cabeza de salida. Solo se cuantizan las proyecciones de autoatención estándar y las capas MLP del decodificador de lenguaje.

Arquitectura híbrida: combina GatedDeltaNet (atención lineal recurrente) con autoatención completa y un Vision Transformer, todo bajo la familia Qwen3.5. El contexto operativo recomendado es de 42k tokens y el modelo está pensado para una imagen por petición, con decodificación greedy y el modo de razonamiento desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: GatedDeltaNet (atención lineal) + autoatención completa + Vision Transformer |
| Parametros totales | 3.016.209.152 (~3,02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 42k tokens (configuración de servicio recomendada; longitud nativa no disponible) |
| Tipos de cuantizacion | W4A16, simétrica, group_size=32; módulos visuales, atención lineal, embeddings y lm_head en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | ocria-1-license (license: other) |
| Formato de pesos | safetensors con esquema Compressed-Tensors (llm-compressor); también existen variantes GPTQ y AutoRound |
| Algoritmo de cuantización | Intel AutoRound (SignRoundConfig, iters=1000, gradient_accumulate_steps=4, batch efectivo 8) |
| Calibración | 512 muestras, longitud 4096, dataset NeelNanda/pile-10k |
| Tamaño del repo | 6,7 GB |
| Pipeline | image-text-to-text |
| Runtime recomendado | vLLM >= 0.30 con kernels Compressed-Tensors / Marlin |

## Arquitectura y entrenamiento

El modelo base OCRia-1 parte de Qwen3.5-4B y añade un codificador visual con 24 bloques más un patch merger que proyecta los parches de imagen al espacio del decodificador. La parte lingüística usa una arquitectura híbrida: capas con atención lineal recurrente GatedDeltaNet (proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`) intercaladas con capas de autoatención completa estándar (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y MLPs (`gate_proj`, `up_proj`, `down_proj`). Esta mezcla busca eficiencia en secuencias largas (páginas de documento con miles de tokens visuales) sin renunciar a la calidad de atención global.

El proceso de cuantización de esta variante es selectivo: se cuantizan a 4 bits únicamente las proyecciones de autoatención y las MLP del decodificador, mientras que el codificador visual completo, el merger, las proyecciones de atención lineal, los embeddings y la cabeza de salida permanecen en bfloat16. La calibración se hizo con 512 muestras de 4096 tokens del dataset pile-10k, con `sym=True` y `group_size=32` para compatibilidad con los kernels Marlin de vLLM. No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO en la fase original de OCRia-1.

## Capacidades

- Parseo de documentos: convierte imágenes de páginas en Markdown y HTML estructurado, incluyendo encabezados, listas y bloques de código.
- Extracción de tablas densas preservando la estructura de filas y columnas.
- Interpretación de gráficos y etiquetas de ejes.
- Reconocimiento de fórmulas y texto en tamaños pequeños, gracias a mantener el codificador visual sin cuantizar.
- Grounding de layout: el repositorio incluye `ocria_grounding/` y `fast_layout_models/` para tareas de localización de elementos en la página.
- Salida multimodal image-text-to-text con una imagen por petición.
- Plantilla de prompt incluida (`prompt.txt`) que debe usarse como mensaje de sistema.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agéntico.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Digitalización masiva de PDFs a Markdown: renderizar cada página a 300 DPI, redimensionar a ~4,1 megapíxeles y enviar una imagen por petición a vLLM con `temperature=0.0` para obtener Markdown reproducible. Adecuado por su ventana de 42k tokens y su salida estructurada.
- Extracción de tablas financieras o científicas: el modelo mantiene la estructura de filas y columnas en HTML, lo que permite posteriores pipelines de parsing tabular sin postprocesado manual intensivo.
- Ingesta de documentación técnica para RAG: convertir manuales con fórmulas y diagramas a Markdown limpio antes de trocear y vectorizar, usando el grounding de layout para conservar el orden de lectura.
- Procesamiento de informes con gráficos: interpretar etiquetas de ejes y leyendas para enriquecer metadatos, aprovechando que el codificador visual permanece en BF16.
- Archivado y búsqueda documental: indexar escaneos históricos en inglés convirtiéndolos a texto estructurado con un servidor vLLM OpenAI-compatible.
- Validación de extracción en producción: desplegar la variante Compressed-Tensors junto a las variantes GPTQ y AutoRound (mismos pesos calibrados) para comparar kernels y elegir el de menor latencia en el hardware objetivo.
- Automatización de facturación y albaranes en inglés: extraer campos tabulares de documentos comerciales con un coste de memoria reducido frente al modelo en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona el conjunto ParseBench como etiqueta y referencia el paper arXiv:2611.00092, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas de parseo para esta variante cuantizada.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 6,7 GB en disco; en inferencia con W4A16 y group_size=32 se puede estimar en torno a 3-4 GB para pesos más overhead de activaciones, caché KV y buffers de vLLM. Con `--kv-cache-dtype fp8` y `--gpu-memory-utilization 0.90` se recomienda reservar al menos 8-12 GB para contexto largo (42k).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción con contexto completo. En consumer, RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes; tarjetas de 12-16 GB pueden servir con contextos más cortos.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090, RTX 4080 y similares con 12 GB o más, ajustando `--max-model-len`.
- Opciones de despliegue: vLLM >= 0.30 (recomendado, kernels Compressed-Tensors / Marlin), TGI y AutoGPTQ para la variante GPTQ, AutoRound para su variante, y Transformers con `trust_remote_code=True`. Se requiere `nvcc` disponible porque las capas híbridas de Qwen3.5 compilan kernels Triton/CUDA al arrancar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-1-W4A16-LLM-Compressor (esta ficha) | ~3,02B | 42k (servicio) | W4A16 Compressed-Tensors | ocria-1-license | Hugging Face |
| OCRia-1-W4A16-GPTQ | ~3,02B | 42k (servicio) | W4A16 AutoGPTQ | ocria-1-license | Hugging Face |
| OCRia-1-W4A16-AutoRound | ~3,02B | 42k (servicio) | W4A16 AutoRound | ocria-1-license | Hugging Face |
| llamaindex/OCRia-1 (base) | ~3,02B | no disponible | BF16 | ocria-1-license | Hugging Face |

Las tres variantes cuantizadas comparten exactamente los mismos pesos calibrados con SignRound y solo difieren en el esquema de serialización; la comparativa con modelos de otras familias (por ejemplo, parsers OCR multimodales de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; el resto de idiomas no está cubierto oficialmente.
- El modo de razonamiento (etiquetas think) está activado por defecto en la plantilla de chat de Qwen3.5 y rompe el formato Markdown/HTML de OCRia-1: es obligatorio pasar `enable_thinking: False`.
- Se recomienda decodificación greedy (`temperature=0.0`); otros parámetros de muestreo degradan la estructura de salida.
- Una imagen por petición (`--limit-mm-per-prompt '{"image": 1}'`); no está pensado para múltiples páginas en un mismo prompt.
- Riesgo de alucinación en tablas muy densas, fórmulas complejas o texto de muy baja resolución; el preprocesado a ~4,1 megapíxeles es parte del perfil de evaluación y no debe ignorarse.
- La licencia `ocria-1-license` no es una licencia open source estándar: es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- La cuantización W4A16 puede introducir degradación sutil en comparación con el modelo BF16, aunque se preservan en BF16 los módulos visuales y de atención lineal precisamente para mitigarlo.
- Requiere `trust_remote_code=True` y compilación de kernels al arrancar, lo que añade tiempo de inicialización y dependencia del toolkit CUDA.
- El número de descargas (62) y la ausencia de likes indican poca validación comunitaria de esta variante concreta.

## Enlaces

- Repositorio de esta variante: https://huggingface.co/Vishva007/OCRia-1-W4A16-LLM-Compressor
- Variante GPTQ: https://huggingface.co/Vishva007/OCRia-1-W4A16-GPTQ
- Variante AutoRound: https://huggingface.co/Vishva007/OCRia-1-W4A16-AutoRound
- Modelo base OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- Modelo de partida Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Intel AutoRound: https://github.com/intel/auto-round
- Paper referenciado: arXiv:2611.00092
- Dataset de calibración: https://huggingface.co/datasets/NeelNanda/pile-10k
