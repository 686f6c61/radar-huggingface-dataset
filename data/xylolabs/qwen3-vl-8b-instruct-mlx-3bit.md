# Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo multimodal Qwen3-VL-8B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. La conversión y cuantización corre a cargo de Xylolabs, que publica una familia completa de versiones MLX (3, 4, 6 y 8 bits) orientadas a la inferencia en hardware Apple Silicon mediante el framework MLX.

El modelo base es un transformer denso de tipo vision-language que combina un codificador visual ViT con un modelo de lenguaje Qwen3, capaz de procesar entradas intercaladas de imagen, vídeo y texto. Qwen3-VL-8B-Instruct destaca por su contexto nativo de 256K tokens (ampliable a 1M), sus capacidades de agente visual (operación de interfaces gráficas), OCR en 32 idiomas y comprensión de vídeo de larga duración. La variante 3-bit de Xylolabs reduce el peso a 4,32 GB, lo que la hace viable en equipos con memoria unificada limitada.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 8B parámetros en Macs de gama media con una pérdida de calidad medible y documentada (KL de 0,086 frente a BF16 y un 88,31% de acuerdo top-1 en WikiText-2), un compromiso razonable para prototipado local y despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-language (ViT + LLM Qwen3), con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 8B (según denominación del modelo base; no verificado en esta ficha) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M (según model card del base) |
| Tipos de cuantizacion | 3 bits (esta versión); la familia incluye 4, 6 y 8 bits |
| Idiomas soportados | no disponible (OCR del base soporta 32 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer denso que fusiona un codificador visual con el LLM Qwen3. Incorpora tres innovaciones arquitectónicas declaradas por el autor: Interleaved-MRoPE, que asigna frecuencias posicionales completas sobre tiempo, anchura y altura para mejorar el razonamiento en vídeo de largo horizonte; DeepStack, que fusiona características de múltiples niveles del ViT para afinar la alineación imagen-texto; y Text-Timestamp Alignment, que sustituye a T-RoPE para localizar eventos con precisión temporal en vídeo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base en la documentación proporcionada. La versión de Xylolabs es una cuantización post-entrenamiento: no se ha reentrenado ni ajustado, solo convertida a MLX y cuantizada a 3 bits. La model card documenta la metodología de evaluación de la cuantización mediante divergencia KL frente a la referencia BF16 sobre WikiText-2, un conjunto de chat y un conjunto held-out, además de una prueba de respuesta cualitativa (6 de 7 correctas).

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes y vídeo.
- Comprensión visual avanzada: percepción espacial, posiciones de objetos, oclusiones y grounding 2D y 3D.
- Agente visual: reconoce elementos de interfaz, comprende su función e invoca herramientas para operar GUIs de PC y móvil.
- Codificación visual: genera Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- OCR en 32 idiomas, robusto ante poca luz, desenfoque, inclinación y caracteres raros o antiguos.
- Comprensión de vídeo de larga duración con indexación a nivel de segundo.
- Razonamiento STEM y matemático con análisis causal y respuestas basadas en evidencia.
- Reconocimiento visual amplio: celebridades, anime, productos, monumentos, flora y fauna.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades de agente multi-paso y razonamiento encadenado.
- Modo thinking disponible en la edición reasoning-enhanced del base (esta variante es la Instruct).

## Casos de uso

- Prototipado local en Mac: ejecutar un VLM de 8B en un MacBook con memoria unificada mediante `mlx_lm.generate`, sin GPU dedicada, gracias a los 4,32 GB de pesos.
- Automatización de interfaces gráficas: el modelo puede identificar botones, campos y menús en capturas de pantalla y emitir acciones para agentes de RPA sobre escritorio o móvil.
- Extracción de datos de documentos escaneados: OCR multilingüe con estructura de documento, útil para digitalizar facturas, formularios y archivos históricos en un pipeline local.
- Generación de maquetas web a partir de capturas: convertir una imagen de diseño en HTML/CSS/JS para prototipos rápidos en equipos de diseño.
- Análisis de vídeo de vigilancia o deportivo: indexación temporal de eventos y descripción de secuencias largas gracias al contexto de 256K.
- Asistente de accesibilidad: describir imágenes, leer texto en pantalla y responder preguntas sobre contenido visual en tiempo real en el dispositivo.
- Evaluación de calidad de cuantización: servir como referencia práctica para comparar 3 bits frente a 4, 6 y 8 bits en tareas multimodales antes de decidir el despliegue.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación:

| Cuantización | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta) | 4,32 GB | 0,085923 | 88,31% | 0,075547 | 88,67% | 0,065867 | 88,39% | 6/7 |
| MLX 4-bit | 4,72 GB | 0,024397 | 93,12% | 0,023631 | 93,02% | 0,019273 | 93,75% | no disponible |
| MLX 6-bit | 7,09 GB | 0,002354 | 97,72% | 0,002118 | 97,98% | 0,001506 | 98,06% | 7/7 |
| MLX 8-bit | 8,70 GB | 0,001815 | 98,00% | 0,001494 | 98,39% | 0,001720 | 98,16% | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 4,32 GB; con overhead de contexto y activaciones, se recomienda al menos 8 GB de memoria unificada para contextos moderados y 16 GB para contextos largos.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el framework MLX.
- No está pensado para GPU NVIDIA ni CUDA; el formato MLX no es compatible con vLLM, TGI ni llama.cpp directamente.
- Cabe en equipos consumer Apple: MacBook Air M1/M2 de 8 GB en contextos cortos; MacBook Pro y Mac Studio para contextos largos y vídeo.
- Despliegue: `mlx_lm.generate` y el ecosistema MLX (mlx-lm, mlx-vlm para tareas multimodales).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit | 8B (denso) | 256K (1M ampliable) | MLX safetensors 3-bit | apache-2.0 | Hugging Face, 54 descargas |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit | 8B (denso) | 256K (1M ampliable) | MLX safetensors 4-bit | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit | 8B (denso) | 256K (1M ampliable) | MLX safetensors 8-bit | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B (denso) | 256K (1M ampliable) | safetensors BF16 | apache-2.0 | Hugging Face |

La comparativa directa con otros VLM de 8B (Llama 3.2 Vision, InternVL, etc.) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada la calidad de forma notable: el acuerdo top-1 cae al 88,31% frente al 98,00% de 8 bits, y la KL es unas 47 veces mayor que en 8 bits. No recomendable para producción sensible a precisión.
- El autor la describe explícitamente como opción para entornos con memoria limitada, no como sustituto del modelo completo.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA ni a otros runtimes sin reconversión.
- Riesgo de alucinación inherente al modelo base, agravado por la pérdida de fidelidad de la cuantización.
- No se documentan sesgos específicos del modelo base ni de la cuantización en la información disponible.
- Idiomas soportados no declarados en esta ficha; el OCR del base cubre 32 idiomas, pero el rendimiento multilingüe de la versión 3-bit no está medido.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y citar adecuadamente a Qwen y Xylolabs.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él; los datos de tamaño de archivo son los publicados por el autor.
- Fecha de publicación reciente (diciembre de 2026) y solo 54 descargas: ecosistema y validación comunitaria todavía escasos.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Versión 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Versión 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Versión 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwenlm.ai/
- Paper Qwen3-VL (referencia arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (referencia arXiv 2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (referencia arXiv 2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (referencia arXiv 2308.12966): https://arxiv.org/abs/2308.12966
- Documentación de MLX: https://ml-explore.github.io/mlx/
