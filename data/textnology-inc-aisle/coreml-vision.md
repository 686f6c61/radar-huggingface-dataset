# textnology-inc-aisle/coreml-vision

## Resumen

`textnology-inc-aisle/coreml-vision` es un repositorio de modelos de visión por computador convertidos para inferencia en dispositivo (on-device) en iOS y Android. Contiene dos familias de modelos: un detector de productos de estantería minorista basado en **RF-DETR Nano** (fine-tuneado por Textnology sobre el checkpoint `Roboflow/rf-detr-nano`) y el codificador de imágenes **SigLIP2-B/32-256** de Google. Los artefactos se distribuyen en formato **Core ML** (`.mlpackage.zip`, para iOS 18+ con ML Program spec 9) y **LiteRT** (`.tflite`, para Android con delegado GPU o XNNPACK en CPU).

El problema que resuelve es llevar detección de objetos y extracción de características visuales a terminales móviles sin depender de la nube, con cuantización INT8 para reducir huella de memoria y latencia. El detector está especializado en una única clase, `"product"`, pensada para el caso de uso de inventario y análisis de estanterías en retail. El repositorio ocupa 0,9 GB e incluye metadatos legibles por máquina en `manifest.json`, con hashes SHA-256 por artefacto.

La relevancia actual radica en la combinación de un detector DETR moderno (con backbone DINOv2) y un encoder SigLIP2, ambos compilados para los dos principales runtimes móviles, lo que permite pipelines de visión completos (detección + embedding) íntegramente en el dispositivo. El repositorio tiene 95 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector RF-DETR Nano (transformer DETR con backbone DINOv2) y encoder de visión SigLIP2-B/32-256 (ViT patch 32, resolución 256) |
| Parametros totales | No disponible (no se declara el recuento de parámetros; el tamaño del repo es de 0,9 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de visión; entrada de imagen 576x576, 384x384 o 256x256 según artefacto) |
| Tipos de cuantizacion | INT8 per-channel asimétrica (Core ML, spec 9); dynamic-range INT8 con sampling de atención deformable en FP32 (LiteRT detector); mixed INT8 per-channel con `position_embedding` y `patch_embedding` en FP16 (Core ML SigLIP2); weight-only INT8 con patch/position embedding y pooling probe en FP32 (LiteRT SigLIP2) |
| Idiomas soportados | No disponible (modelos de visión; no hay capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML ML Program (`.mlpackage.zip`, spec 9, iOS 18+) y LiteRT/TFLite (`.tflite`) |

## Arquitectura y entrenamiento

El detector parte de **RF-DETR Nano** de Roboflow, un modelo de la familia DETR (transformer de detección end-to-end) con backbone **DINOv2** de Meta. Textnology lo ha fine-tuneado para detección de una sola clase (`"product"`) en imágenes de estanterías minoristas, con dos checkpoints: `2026-11-25-576-gptclean-v3-cos` (usado en los modelos de 576 píxeles Core ML y LiteRT) y `2026-11-25-384-gptclean-v3-cos` (usado en el modelo Core ML de 384 píxeles). La entrada es NCHW `float32` con normalización ImageNet tras un resize por estiramiento; la salida son `pred_boxes` de forma `[1, 300, 4]` en `cxcywh` normalizado y `pred_logits` de forma `[1, 300, 2]`, donde la clase 0 es `"product"` con puntuación `sigmoid(pred_logits[:, :, 0])` y la columna 1 debe ignorarse.

El encoder **SigLIP2-B/32-256** de Google produce embeddings L2-normalizados de dimensión 768 a partir de imágenes de 256x256 en RGB `[0..255]` con normalización dentro del grafo. Las conversiones Core ML usan cuantización INT8 per-channel asimétrica con `position_embedding` y `patch_embedding` en FP16; las de LiteRT usan weight-only INT8 con esos mismos módulos y el pooling probe en FP32. En LiteRT, las operaciones de muestreo de atención deformable (`EMBEDDING_LOOKUP`, `MSDeformAttn`) se mantienen en FP32, por lo que el delegado GPU recomienda cómputo FP32. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (no aplica a modelos de visión).

## Capacidades

- Detección de objetos de una sola clase (`"product"`) en imágenes de estanterías, con hasta 300 detecciones por imagen y cajas en `cxcywh` normalizado.
- Extracción de características de imagen mediante embeddings SigLIP2 de 768 dimensiones, L2-normalizados, útiles para búsqueda por similitud, recuperación y clasificación zero-shot.
- Inferencia on-device en iOS (Core ML, `.cpuAndGPU` para el detector y `.cpuAndNeuralEngine` para SigLIP2) y en Android (LiteRT con delegado GPU o CPU XNNPACK).
- Procesamiento por lotes en SigLIP2: lotes de 8 en Core ML y de 4 en LiteRT; lotes de 1 en la variante Core ML `b1`.
- Dos resoluciones de entrada para el detector (576x576 y 384x384 en Core ML; 576x576 en LiteRT), lo que permite ajustar precisión frente a coste computacional.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe, al no ser un modelo de lenguaje.

## Casos de uso

- **Auditoría de inventario en tienda física:** el detector RF-DETR Nano localiza productos en fotos de estantería tomadas con el móvil del operario; al ejecutarse on-device con Core ML o LiteRT no requiere conexión y permite contar y localizar huecos en tiempo real.
- **Búsqueda visual de productos en aplicación móvil:** el encoder SigLIP2 genera embeddings de 768 dimensiones de la foto del usuario y se comparan por similitud coseno contra un índice de productos, habilitando búsqueda por imagen sin subir la foto a un servidor.
- **Control de planogramas y cumplimiento de exposición:** combinando detección (posición y número de productos) y embeddings (identidad del producto), la app puede verificar que una estantería cumple el planograma definido y marcar desviaciones.
- **Etiquetado y moderación de catálogo en el dispositivo:** el encoder SigLIP2 permite clasificación zero-shot o agrupamiento de imágenes de producto en el propio terminal, útil para preetiquetar catálogos antes de subirlos.
- **Asistente de reposición para personal de tienda:** la app detecta productos agotados en la estantería y sugiere reposición; la inferencia local evita latencia de red y problemas de cobertura en almacén.
- **Pipelines de visión en dispositivos de bajo consumo:** al estar cuantizados a INT8 y compilados para Neural Engine (iOS) o GPU/XNNPACK (Android), son adecuados para terminales de gama media y dispositivos de borde sin GPU dedicada.
- **Deduplicación y clustering de imágenes de producto:** los embeddings L2-normalizados de SigLIP2 permiten agrupar imágenes casi idénticas o detectar duplicados en catálogos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada:** el detector Core ML ocupa unos 25 MB por artefacto (25.176.441 bytes para 576 y 25.020.596 bytes para 384); el detector LiteRT ocupa 32.881.392 bytes. El encoder SigLIP2 Core ML ocupa unos 86,6 MB por artefacto (lote 8 y lote 1) y el LiteRT 102.834.592 bytes (lote 4). La memoria en ejecución será mayor que el tamaño del fichero, pero no se proporcionan cifras de pico de memoria.
- **GPU recomendadas:** no aplica en el sentido de GPU de servidor; están pensados para GPU integrada de móvil (delegado GPU de LiteRT) y Neural Engine de Apple (`.cpuAndNeuralEngine` para SigLIP2) o CPU+GPU (`.cpuAndGPU` para el detector en Core ML).
- **Compatibilidad con GPU de consumo:** no se declara soporte para GPUs de escritorio (A100, H100, RTX 4090); los formatos son específicos de móvil (Core ML y LiteRT).
- **Opciones de despliegue:** Core ML en iOS 18+ (ML Program spec 9) y LiteRT en Android (delegado GPU o XNNPACK en CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos formatos.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `textnology-inc-aisle/coreml-vision` (RF-DETR Nano + SigLIP2) | Detección + encoder de imagen, on-device | No disponible | Imagen 576/384/256 | Apache-2.0 | Core ML (iOS) y LiteRT (Android) |
| `Roboflow/rf-detr-nano` | Detector DETR con backbone DINOv2 | No disponible en la información | Imagen (resolución configurable) | Apache-2.0 | Pesos originales (no convertidos a móvil) |
| `google/siglip2-base-patch32-256` | Encoder de imagen/texto SigLIP2 | No disponible en la información | Imagen 256x256, patch 32 | Apache-2.0 | Pesos originales (no convertidos a móvil) |

La ventaja diferencial de este repositorio frente a los modelos base es la conversión y cuantización para los dos runtimes móviles principales, además del fine-tune del detector para la clase `"product"`. No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El detector está fine-tuneado para una única clase (`"product"`) en el dominio de estanterías minoristas; no es un detector genérico y su rendimiento fuera de ese dominio no está documentado.
- La salida `pred_logits` tiene dos columnas; la columna 1 debe ignorarse y la puntuación de la clase `"product"` se obtiene con `sigmoid(pred_logits[:, :, 0])`. Un uso incorrecto de la columna 1 produce resultados erróneos.
- Los artefactos Core ML requieren iOS 18+ (ML Program spec 9); versiones anteriores de iOS no son compatibles.
- En LiteRT, las operaciones de atención deformable se mantienen en FP32, por lo que el delegado GPU no aprovecha aceleración INT8 completa en esa parte del grafo.
- El repositorio eliminó de `main` los archivos Core ML de OWLv2 y CLIP ViT-B/32; solo están disponibles en revisiones antiguas como `210e152`, lo que puede romper clientes que no fijen revisión.
- No se declaran sesgos, tasas de alucinación ni evaluaciones de robustez; al ser modelos de visión, el riesgo principal es de falsos positivos/negativos en detección y de deriva en dominios distintos al de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio incluye un `NOTICE` con atribuciones a Google, Roboflow y Meta y declara no afiliación con esas entidades; conviene revisar dicho `NOTICE` antes de redistribuir.
- No se proporcionan datos de latencia, throughput ni consumo energético en dispositivo, parámetros críticos para decidir su uso en producción móvil.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/textnology-inc-aisle/coreml-vision
- Modelo base del detector: https://huggingface.co/Roboflow/rf-detr-nano
- Modelo base del encoder: https://huggingface.co/google/siglip2-base-patch32-256
- Revisión con artefactos antiguos (OWLv2 y CLIP): https://huggingface.co/textnology-inc-aisle/coreml-vision/tree/210e15275893f04bfa0b3edcc53afb462e503f22
- Referencias arXiv citadas en las etiquetas: arxiv:2511.09554, arxiv:2304.07193, arxiv:2502.14786 (no se incluyen URLs completas en la información disponible)
