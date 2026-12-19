# ukisai/Swift-Qwen3.8-27B-NVFP4

## Resumen

Swift-Qwen3.8-27B-NVFP4 es una cuantización de precisión mixta NVFP4/FP8 del modelo Swift-Qwen3.8-27B, un derivado de Qwen3.8-27B desarrollado por UkisAI orientado a razonamiento con eficiencia de tokens ("efficient-thinking"). Este checkpoint cuantizado se ha generado directamente desde los pesos BF16 originales mediante NVIDIA Model Optimizer, siguiendo el mapeo de precisión verificado del modelo Qwen3.8-27B-NVFP4 de NVIDIA.

El modelo conserva la arquitectura original, los componentes de visión, el tokenizador y los pesos MTP (multi-token prediction) en BF16. La cuantización reduce el tamaño del checkpoint a aproximadamente 21,945 GB, dejando más memoria disponible para la caché KV, cuya precisión no se ha modificado. Está pensado para despliegue en GPUs Hopper con vLLM y soporta entradas de imagen y texto (pipeline image-text-to-text).

La relevancia de este checkpoint radica en que permite ejecutar un modelo de 27B con capacidades de visión y razonamiento eficiente en hardware Hopper con un uso de memoria de pesos notablemente reducido, manteniendo los componentes sensibles a precisión (embeddings, normas, visión, MTP) en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 48 capas Gated DeltaNet + 64 proyecciones de atención completa; incluye componentes de visión y MTP |
| Parámetros totales | 27B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (bloque de 16) para proyecciones MLP y `lm_head`; FP8 E4M3 para proyecciones DeltaNet y de atención completa; BF16 para embeddings, normas, convoluciones, visión y MTP |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiquetada como "other"; acceso restringido, gated) |
| Formato de pesos | safetensors (NVIDIA ModelOpt mixed precision), librería vllm |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida que combina 48 capas Gated DeltaNet (un mecanismo de atención lineal/SSM) con 64 proyecciones de atención completa, además de componentes de visión y pesos MTP (multi-token prediction). El checkpoint cuantizado preserva la arquitectura, el tokenizador y los componentes de visión del modelo original.

La cuantización se realizó con NVIDIA Model Optimizer (commit `022767c7ab3d7d36211affd85e5c496770cde768`, versión instalada `0.47.0rc0`) a partir de `ukisai/Swift-Qwen3.8-27b` en la revisión `1b30aaaf753fe5c1cb51ada2ea0367a53445359c`. La calibración empleó 2.048 ejemplos de la colección Nemotron post-training v3 de NVIDIA (siete fuentes), con un máximo de 4.096 tokens, semilla 42 y 6.459.330 tokens reales. Se completaron ambas pasadas de calibración y los 193 módulos NVFP4 tuvieron cobertura Local-Hessian. Los 798 tensores BF16 retenidos, incluidos los 15 tensores MTP, se verificaron byte a byte contra la fuente original. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento con modo "efficient-thinking" orientado a reducir el consumo de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con componentes de visión preservados en BF16.
- Razonamiento multi-paso y resolución de problemas de código (la demo de la model card usa un prompt de LiveCodeBench v6).
- Decodificación con multi-token prediction (MTP), con los 15 tensores MTP conservados en BF16.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de pensamiento explícito: la model card menciona "efficient-thinking" y "token-efficient", pero no se detallan etiquetas think ni su formato.

## Casos de uso

- Razonamiento eficiente en producción: el modelo está optimizado para reducir tokens de razonamiento, lo que abarata el coste por consulta en tareas de razonamiento multi-paso donde el presupuesto de tokens es crítico.
- Asistentes con entrada de imagen: al conservar los componentes de visión en BF16, puede usarse en flujos image-text-to-text como análisis de capturas, documentos escaneados o descripción de imágenes.
- Generación y revisión de código: la demo con LiveCodeBench v6 sugiere uso en tareas de programación; puede integrarse en pipelines de revisión de código o generación asistida.
- Despliegue en GPUs Hopper con vLLM: el formato NVFP4/FP8 y la librería vllm permiten servirlo en H100 con menor huella de pesos y más memoria para caché KV en cargas de contexto largo.
- Investigación en cuantización: el inventario de precisión (`quantization/precision-inventory.csv`) y la calibración documentada lo hacen útil como referencia reproducible para estudiar cuantización NVFP4/FP8 en arquitecturas híbridas.
- Evaluación de derivados "efficient-thinking": útil para comparar el coste en tokens y la calidad frente al modelo BF16 original en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una tabla de benchmarks con columnas de puntuación, tokens y mediana, pero su contenido no está presente en la información proporcionada.

## Requisitos de hardware

- Tamaño del checkpoint: aproximadamente 21,945 GB según la model card (el tamaño del repo en Hugging Face es de 74,2 GB, que incluye otros artefactos).
- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint está diseñado para GPUs Hopper (H100) con vLLM.
- GPU recomendadas: NVIDIA Hopper (H100), según las etiquetas `hopper` y `nvfp4`.
- Compatibilidad con GPU de consumo: no disponible; NVFP4 requiere soporte de hardware Hopper o posterior.
- Opciones de despliegue: vLLM (librería declarada); existe una versión GGUF del modelo base en `ukisai/Swift-Qwen3.8-27B-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen3.8-27B-NVFP4 | 27B (sin verificar) | no disponible | no disponible | swift-open-license-1.0 (gated) | Hugging Face, vLLM |
| Swift-Qwen3.8-27B (BF16) | 27B (sin verificar) | no disponible | no disponible | swift-open-license-1.0 | Hugging Face |
| Qwen3.8-27B-NVFP4 (NVIDIA) | 27B | no disponible | no disponible | no disponible | Hugging Face |
| Swift-Qwen3.8-27B-GGUF | 27B (sin verificar) | no disponible | no disponible | swift-open-license-1.0 | Hugging Face |

## Limitaciones y advertencias

- Licencia `swift-open-license-1.0` etiquetada como "other" y modelo con acceso restringido (gated): es necesario revisar los términos antes de cualquier uso comercial o empresarial.
- La cuantización NVFP4/FP8 puede introducir degradación de calidad frente al modelo BF16 original; no se han publicado benchmarks en la información disponible para cuantificarla.
- La caché KV no está cuantizada, por lo que el ahorro de memoria se limita a los pesos.
- El modelo está orientado a hardware Hopper; no es desplegable en GPUs sin soporte NVFP4.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El tamaño del repo (74,2 GB) es mayor que el checkpoint (21,945 GB), probablemente por artefactos adicionales; hay que tenerlo en cuenta al planificar el almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-Qwen3.8-27B-NVFP4
- Modelo base BF16: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Versión GGUF: https://huggingface.co/ukisai/Swift-Qwen3.8-27B-GGUF
- Modelo NVFP4 de NVIDIA de referencia: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Web de UkisAI: https://ukisai.com
- Página de producto Swift: https://ukisai.com/products/swift
