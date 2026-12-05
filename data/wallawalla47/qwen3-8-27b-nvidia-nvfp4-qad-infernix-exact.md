# wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact

## Resumen
Qwen3.8-27B NVIDIA NVFP4-QAD-Infernix-Exact es un empaquetado comunitario (autor: wallawalla47) del checkpoint de NVIDIA Qwen3.8-27B-NVFP4-QAD, una destilación consciente de la cuantización (QAD, quantization-aware distillation) del modelo Qwen3.8-27B, preparado para ejecutarse con el motor Infernix, un runtime en C++/CUDA. El objetivo del artefacto es permitir ejecutar el modelo completo en una única RTX 5090 de 32 GB, con decodificación especulativa (MTP y DFlash2), un cabezal de propuesta indexado y soporte de visión.

La relevancia de esta ficha radica en que se trata de una conversión bit-exacta: conserva los códigos NVFP4, los escalados por bloque y los escalados FP32 de NVIDIA exactamente como están en el checkpoint original, sin redondearlos a otros formatos. Esto garantiza que la calidad numérica sea idéntica a la que NVIDIA sirve con su propio runtime, algo poco habitual en conversiones comunitarias. El artefacto incluye además un borrador DSpine de Tencent como opción para sesiones largas de agentes y programación.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Gated Delta-Net (atención lineal) + atención completa, multimodal (texto + visión), con MTP y DFlash2 para decodificación especulativa |
| Parámetros totales | 27B (no disponible el desglose exacto) |
| Parámetros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | 262 144 tokens (nativa) |
| Tipos de cuantización | NVFP4 (W4A4) en proyecciones MLP y GDN, FP8 E4M3 (W8A8) en atención completa, BF16/FP32 en embedding, normas, convoluciones y torre de visión |
| Idiomas soportados | no disponibles |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | Artefacto Infernix (.infernix), no safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo base es una destilación consciente de la cuantización de Qwen3.8-27B realizada por NVIDIA. La arquitectura combina 48 capas Gated Delta-Net (atención lineal) con 16 capas de atención completa, sumando 64 capas en total, con dimensión oculta de 5120 y un vocabulario de 248 320 tokens. En este empaquetado, 38 de las 48 capas GDN almacenan sus proyecciones en NVFP4 (W4A4, grupos de 16), mientras que las proyecciones MLP están en NVFP4 y las q/k/v/o de las 16 capas de atención completa están en FP8. El checkpoint original de NVIDIA (revisión 8158ac56) es la fuente de todos los códigos y escalados.

El entrenamiento del modelo base no está documentado en esta ficha (no se indica el número de tokens ni la composición del dataset). La innovación principal de este artefacto está en la conversión: es bit-exacta respecto al checkpoint de NVIDIA, es decir, los códigos FP4 y E4M3, los escalados por bloque y los escalados FP32 por tensor se conservan sin redondeo. Infernix ejecuta las activaciones en el mismo régimen que NVIDIA sirve: 4 bits en las capas NVFP4 y 8 bits estáticos en las FP8 durante el prefill, y 16 bits en decode y verificación (con un camino rápido de residual de dos términos de 4 bits en el MLP tras varias rondas de peticiones). El artefacto incluye además un cabezal de propuesta indexado de 131 072 filas (agrupado en Q4 con tabla de tokens INT32), un borrador MTP y un borrador DFlash2.

## Capacidades
- Generación de texto conversacional multi-turno.
- Comprensión multimodal imagen-texto (pipeline image-text-to-text, torre de visión incluida en el artefacto).
- Decodificación especulativa mediante MTP (multi-token prediction) y DFlash2, con soporte de un cabezal de propuesta indexado (`--lm-head-draft`).
- Borrador DSpine opcional (carpeta `drafter`) optimizado para sesiones largas de agentes y programación.
- Ventana de contexto nativa de 262 144 tokens.
- Modo de precisión de activaciones configurable: por defecto W4A4/W8A8, `--a16-activations` (16 bits en todo) o `--a8-activations` (8 bits en todo).

## Casos de uso
- Ejecución local del modelo completo en una sola RTX 5090: el artefacto está empaquetado específicamente para caber en 32 GB de VRAM, lo que permite inferencia local sin servidores multi-GPU.
- Sesiones de programación largas: el borrador DSpine opcional está diseñado para acelerar la decodificación en sesiones de agente y código de larga duración, donde la generación es extensa y repetitiva.
- Agentes multi-paso con contexto largo: la ventana nativa de 262 144 tokens permite mantener conversaciones o rastros de agente muy extensos sin truncamiento.
- Análisis de imágenes: la torre de visión incluida permite tareas de descripción, preguntas sobre imágenes y razonamiento visual combinado con texto.
- Servir con máxima fidelidad numérica: al ser una conversión bit-exacta, es adecuado para evaluar la calidad real del checkpoint QAD de NVIDIA sin la degradación introducida por conversiones con redondeo de escalados.
- Experimentación con decodificación especulativa: incluye MTP, DFlash2 y un cabezal de propuesta indexado, útil para investigar el impacto de distintos borradores en el throughput.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona que este artefacto exacto obtuvo una perplexity menor y mayor velocidad de decodificación que la variante NInferV3 y una conversión anterior del mismo autor, ejecutados en Infernix, pero no se aportan cifras concretas.

## Requisitos de hardware
- Requiere una GPU NVIDIA Blackwell con soporte NVFP4 (el artefacto está dirigido a RTX 5090 de 32 GB).
- VRAM: el artefacto pesa unos 22,2 GB (más 1,65 GB el borrador DSpine opcional), por lo que cabe en una única RTX 5090 de 32 GB.
- Motor: Infernix compilado desde `main` en el commit `3ad591aa` o posterior, o una release de Windows posterior a `windows-2026.11.18`; builds anteriores no reconocen los pesos `nvfp4_mul`.
- No compatible con vLLM, llama.cpp, Ollama, TGI ni NInfer en esta forma exacta (existe una variante NInferV3 separada para ese runtime).
- Datos de latencia y throughput: no disponibles en cifras concretas.

## Comparativa con modelos similares
| Modelo | Cuantización | Runtime | VRAM objetivo | Licencia |
|---|---|---|---|---|
| wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact | NVFP4 (W4A4) + FP8, bit-exacta | Infernix | 32 GB (una RTX 5090) | nvidia-open-model-license |
| Wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3 | NVFP4 con escalados redondeados, cabeza Q8, embedding FP8 | NInfer / Infernix | no disponible | nvidia-open-model-license |
| nvidia/Qwen3.8-27B-NVFP4-QAD (base) | NVFP4 + FP8 (GDN en FP8 en su release NVFP4 estándar) | runtime de NVIDIA | no disponible | nvidia-open-model-license |

La diferencia técnica clave: en el checkpoint QAD, 38 capas GDN llevan sus proyecciones en NVFP4, mientras que la release NVFP4 estándar de NVIDIA las mantiene en FP8.

## Limitaciones y advertencias
- La model card del empaquetado advierte explícitamente que el artefacto, la receta de conversión y gran parte de la documentación fueron generados con IA como trabajo amateur, por lo que pueden ser incompletos o inexactos.
- Solo funciona con Infernix en versiones muy recientes; builds anteriores no cargan el formato `nvfp4_mul`.
- La licencia es nvidia-open-model-license: revisar sus términos antes de cualquier uso comercial, ya que impone condiciones específicas de NVIDIA.
- Idiomas soportados, datos de entrenamiento y benchmarks verificables: no disponibles; la evaluación de calidad debe hacerse por cuenta propia.
- Al ser un empaquetado comunitario con 117 descargas y 2 likes en el momento de la ficha, tiene poca trazabilidad comunitaria; la verificación bit-exacta descrita procede del propio autor.
- El modelo base es una destilación cuantizada: hereda los riesgos habituales de alucinación y sesgos de la familia Qwen, no documentados en esta ficha.

## Enlaces
- Ficha del artefacto: https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact
- Modelo base (NVIDIA): https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Variante NInferV3 del mismo autor: https://huggingface.co/Wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3
- Conversión NVFP4 anterior del autor: https://huggingface.co/Wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia NVIDIA open model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
