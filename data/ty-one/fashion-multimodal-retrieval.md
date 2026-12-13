# Ty-one/fashion-multimodal-retrieval

## Resumen

Fashion Multimodal Retrieval es un sistema de recuperación multimodal de productos de moda desarrollado por el usuario Ty-one (con repositorio de código en GitHub bajo el handle hoangtrieusp). Resuelve el problema de la búsqueda de prendas de vestir combinando consultas en texto vietnamita, imágenes de producto y fotografías reales tomadas con móvil, además de permitir búsqueda por silueta independiente del color y modificación de color sobre una imagen existente (CIR, *Composed Image Retrieval*).

La arquitectura no es un único modelo generativo, sino un pipeline de *dual-head* y recuperación híbrida empaquetado en ONNX Runtime FP32 para ejecución exclusiva en CPU. Combina un backbone SigLIP2 (mezcla WiSE-FT al 50/50 entre `google/siglip2-base-patch16-384` y `srpone/zooclaw-fashionsiglip2`), un adaptador residual propio para separar color y silueta, una rama auxiliar de visión procedente de `HopitAI/moda-fashion-distilled` y un recuperador léxico BM25F con normalización de vietnamita.

Su relevancia práctica radica en el despliegue de bajo coste: corre en 2 vCPU y 16 GB de RAM (Hugging Face Spaces Free) y sincroniza vectores de 768 dimensiones en PostgreSQL con pgvector. El repositorio de Hugging Face ocupa 1,9 GB y aloja los artefactos ONNX, aunque los pesos también se publican como release en GitHub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dual-head de recuperación (SigLIP2 base patch16-384 con mezcla WiSE-FT + adaptador residual + rama visión auxiliar + BM25F) |
| Parámetros totales | no disponible (pesos ONNX: 355,7 MB visión + 1.077,1 MB texto + 354,5 MB rama visión + 0,39 MB adaptador) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantización | FP32 (único formato publicado); no se documentan INT8 ni FP16 |
| Idiomas soportados | Vietnamita (consultas de texto); el backbone SigLIP2 soporta multilingüe pero no se detalla |
| Licencia | no disponible |
| Formato de pesos | ONNX (FP32), tokenizer SigLIP2, embeddings de catálogo en Parquet |

## Arquitectura y entrenamiento

El sistema se estructura en cuatro componentes ONNX. El backbone principal (`wise_ft_a50`) aplica WiSE-FT, una técnica de interpolación de pesos que mezcla al 50 % el modelo base `google/siglip2-base-patch16-384` con el modelo afinado `srpone/zooclaw-fashionsiglip2`, buscando preservar robustez fuera de dominio sin perder especialización en moda. Se separa en dos grafos: visión (355,7 MB) y texto (1.077,1 MB). El preprocesado de imagen aplica un relleno con fondo gris de estudio RGB(232, 231, 230) hasta formato 1:1 (`studio_pad`) para conservar la relación 3:4, y en la indexación del catálogo promedia el vector de la imagen original con el de su versión volteada horizontalmente (Offline HFlip).

Sobre el backbone se añade `silhouette_adapter.onnx` (0,39 MB), un *ResidualBottleneckAdapter* de 768→64→768 entrenado específicamente para desacoplar color y forma, usado en búsqueda por silueta, CIR y filtrado OOD. La rama auxiliar `moda_vision_fp32.onnx` (354,5 MB) procesa imágenes a 224×224 y aporta un 20 % del score cuando la consulta es una foto de móvil o captura de pantalla. El recuperador léxico normaliza vietnamita sin diacríticos y errores tipográficos, invierte negaciones (por ejemplo, «không họa tiết» se convierte en «trơn») y combina la puntuación texto-imagen (50 %), BM25F (30 %) y atributos suaves. Los adaptadores se validaron con validación cruzada de 5 pliegues por `product_id` sobre productos no vistos.

## Capacidades

- Búsqueda texto-a-imagen en vietnamita con normalización de diacríticos y errores de tecleo.
- Búsqueda imagen-a-imagen con fotografías reales de móvil o capturas de pantalla (360 imágenes evaluadas).
- Búsqueda por silueta independiente del color (433 imágenes evaluadas).
- Modificación de color sobre imagen existente (CIR) con texto modificador, por ejemplo «màu trắng» (400 pares evaluados).
- Detección y filtrado de imágenes fuera de dominio (OOD) con AUROC de imagen de 0,9974 sobre 120 muestras.
- Generación de embeddings para productos nuevos sin reentrenamiento (`encode_new_product_im`).
- Recuperación híbrida densa + léxica (BM25F) con puntuación combinada.
- No es un modelo generativo: no produce texto, no razona, no ejecuta tool calling ni soporta agentes multi-paso.

## Casos de uso

- Buscador de catálogo en e-commerce de moda: el motor recibe una consulta en vietnamita y devuelve los productos más similares combinando embeddings densos y BM25F, con una latencia p50 de aproximadamente 135 ms en 2 vCPU.
- Búsqueda visual desde la app móvil: el usuario fotografía una prenda y el sistema la localiza en el catálogo; la rama auxiliar de 224×224 y el filtro OOD permiten descartar imágenes irrelevantes antes de la recuperación.
- Filtrado de imágenes no válidas en la ingesta de catálogo: el AUROC de 0,9974 permite rechazar automáticamente fotos que no corresponden a prendas antes de indexarlas.
- Recomendación por variante de color: la búsqueda CIR con texto modificador («màu trắng») localiza la misma prenda en otro color, con R@5 de 0,9775 y 0 % de *CopyTrap*.
- Búsqueda por silueta en catálogos con muchas variantes cromáticas: el adaptador residual permite encontrar prendas de forma similar ignorando el color, con R@1 de 0,7367 y latencia inferior a 1 ms sobre el catálogo.
- Indexación incremental de nuevos productos: `encode_new_product_im` genera vectores de 768 dimensiones sin reentrenar, que se sincronizan como `halfvec(768)` en PostgreSQL con pgvector; con 733 imágenes el índice ocupa unos 3,4 MB y las consultas por producto escalar tardan menos de 2 ms.
- Despliegue de bajo coste en entornos sin GPU: el pipeline corre íntegramente en ONNX Runtime sobre CPU, lo que permite alojarlo en instancias gratuitas o de gama baja.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto congelado `eval_data/eval_manifest_v1.json`:

| Tarea | Métrica | Latencia p50 (2 vCPU) |
|---|---|---|
| Búsqueda por foto o captura (360 imágenes) | Var R@1 = 0,9056 (T3_hard = 0,7667) | ~1,67 s |
| Búsqueda por texto vietnamita (200 consultas) | nDCG@10 = 0,8322; MRR@10 = 0,9183 | ~135 ms |
| Búsqueda por silueta (433 imágenes) | R@1 = 0,7367 | < 1 ms (catálogo) |
| CIR, cambio de color (400 pares) | Var R@1 = 0,8375; R@5 = 0,9775; CopyTrap = 0 % | < 1 ms (catálogo) |
| Filtro OOD (120 muestras) | Image AUROC = 0,9974 | incluido en el paso de imagen |

No se han publicado comparaciones con otros modelos de recuperación de moda en la información disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: no requiere GPU ni PyTorch en despliegue.
- RAM estimada: el pipeline completo en FP32 ocupa aproximadamente 1,79 GB de pesos ONNX más overhead de ONNX Runtime; 16 GB de RAM son suficientes para el escenario documentado.
- Configuración de referencia: 2 vCPU y 16 GB de RAM (Hugging Face Spaces Free) con `num_threads=2`.
- No cabe en GPUs de consumo por diseño, ya que no se usa GPU; en cualquier caso, los pesos FP32 de 1,79 GB cabrían en GPUs con 4 GB o más de VRAM si se migrara el pipeline.
- Opciones de despliegue: ONNX Runtime (CPU), FastAPI como capa HTTP, PostgreSQL con pgvector y Supabase para el índice vectorial.
- Latencia documentada: ~135 ms p50 para consulta de texto, ~1,67 s p50 para consulta por imagen, < 1 ms para consultas sobre el índice de catálogo.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / dimensión | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fashion Multimodal Retrieval (Ty-one) | Pipeline de recuperación multimodal | Embeddings de 768 dim; sin contexto generativo | no disponible | ONNX en HF (1,9 GB) y release en GitHub |
| SigLIP2 base patch16-384 (`google/siglip2-base-patch16-384`) | Modelo de visión-lenguaje contrastivo | Embeddings de 768 dim | Apache 2.0 (según el modelo original) | Hugging Face |
| `srpone/zooclaw-fashionsiglip2` | SigLIP2 afinado en moda | Embeddings de 768 dim | no disponible | Hugging Face |
| `HopitAI/moda-fashion-distilled` | Modelo de visión para moda | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en vietnamita; no se documenta soporte de otros idiomas para las consultas de texto.
- El catálogo de referencia es pequeño (300 productos, 733 imágenes); el comportamiento a mayor escala no está validado.
- La licencia no está declarada, lo que impide confirmar el uso comercial sin consultar al autor.
- No es un modelo generativo: no puede responder preguntas ni mantener conversaciones.
- El rendimiento en búsqueda por imagen cae en casos difíciles (T3_hard = 0,7667 frente a 0,9056 global).
- La búsqueda por silueta es la tarea con menor rendimiento (R@1 = 0,7367).
- La dependencia de BM25F y del parser vietnamita implica que consultas en otros idiomas o con estructuras no contempladas pueden degradar la recuperación.
- El despliegue en CPU limita el throughput; para volúmenes altos sería necesario replicar instancias o migrar a GPU.
- El filtro OOD se ha validado con 120 muestras; su robustez ante dominios muy distintos no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Ty-one/fashion-multimodal-retrieval
- Repositorio GitHub: https://github.com/hoangtrieusp/fashion-multimodal-retrieval
- Release v1.0.0 con pesos ONNX: https://github.com/hoangtrieusp/fashion-multimodal-retrieval/releases/tag/v1.0.0
- Modelo base SigLIP2: https://huggingface.co/google/siglip2-base-patch16-384
- Modelo afinado en moda: https://huggingface.co/srpone/zooclaw-fashionsiglip2
- Rama auxiliar de visión: https://huggingface.co/HopitAI/moda-fashion-distilled
