# usyless/embeddinggemma-2-mt6993-npu

## Resumen

EmbeddingGemma 2 — MediaTek MT6993 NPU es una compilación no oficial del modelo `google/embeddinggemma-2` de Google, empaquetada por el usuario `usyless` para ejecutarse en la NPU del SoC MediaTek MT6993 (Dimensity 9500). A diferencia de las distribuciones habituales en formato PyTorch o GGUF, esta build emplea la librería LiteRT-LM (v2.5.0) junto con el Neuropilot SDK de MediaTek (v9.0.3), lo que permite la inferencia on-device en dispositivos Android equipados con dicho chip.

La tarea declarada en el pipeline es `feature-extraction`, es decir, generación de embeddings a partir de texto e imagen. La build incluida mantiene las torres de texto y visión en FP16, y excluye la torre de audio respecto al modelo base. El repositorio ocupa 1,6 GB y distribuye pesos verificados con un hash SHA-256 concreto.

El interés de esta ficha radica en que documenta un caso real de portado de un modelo de embeddings de Google a NPU móvil con restricciones de contexto (1024 tokens para texto, 140 para visión) y un parque de hardware muy concreto (Dimensity 9500). Es relevante para desarrolladores que integran búsqueda semántica o recuperación multimodal en aplicaciones Android sin salir del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/embeddinggemma-2`, compilado con LiteRT-LM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Texto: 1024 max; Visión: 140 max |
| Tipos de cuantizacion | FP16 (torre de texto y torre de visión, ambas en NPU) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), compilados para NPU MediaTek MT6993 |
| Runtime | LiteRT-LM v2.5.0 / Neuropilot SDK v9.0.3 |
| Modalidades | texto + visión (audio excluido en esta build) |
| SoC objetivo | MediaTek MT6993 (Dimensity 9500) |
| Dispositivo probado | Oppo Find X9 Pro con ColorOS 17 |
| SHA-256 | `f3c2136b6518ecaee5d1e7ec66bca56f6d130b6ffbbcc78b47b1ef14287b73df` |
| Tamaño del repo | 1,6 GB |

## Arquitectura y entrenamiento

No hay información pública en el repositorio sobre la arquitectura interna del modelo base `google/embeddinggemma-2` (número de capas, dimensión de embedding, mecanismo de atención o datos de entrenamiento). La model card solo especifica la etapa de compilación: la build se ha generado aplicando un cuaderno de Google Colab publicado en el repositorio `usyless/usysnap`, cuyo propósito es adaptar el pipeline de visión para que sea seguro en FP16 y empaquetar las torres de texto y visión para la NPU del MT6993 mediante LiteRT-LM y Neuropilot.

Como decisión de empaquetado destacable, la torre de audio se ha omitido en esta versión, de modo que el modelo resultante cubre únicamente embeddings texto-imagen. No se documentan procesos de alineamiento (RLHF, DPO) ni datos de entrenamiento adicionales propios de esta build; la cuantización a FP16 es la única transformación numérica declarada.

## Capacidades

- Extracción de características (embeddings) para texto, con contexto máximo de 1024 tokens.
- Extracción de características para imagen, con un máximo de 140 tokens de contexto visual.
- Ejecución on-device en la NPU del MediaTek MT6993 vía LiteRT-LM.
- Integración con el runtime `usysnap`, cliente que consume esta build.
- No soporta tool calling, agentes ni multi-step reasoning: es un modelo de embeddings, no un modelo generativo conversacional.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Audio no soportado en esta build (torre omitida).

## Casos de uso

- Búsqueda semántica local en apps Android: se generan embeddings de documentos del usuario con la torre de texto (hasta 1024 tokens) y se indexan en el dispositivo, evitando enviar contenido sensible a un servidor.
- Recuperación aumentada (RAG) en aplicaciones offline: el modelo permite indexar bases de conocimiento grandes y recuperar fragmentos relevantes por similitud vectorial sin conexión, aprovechando la NPU para reducir consumo energético.
- Búsqueda visual por imagen en galerías del dispositivo: la torre de visión (hasta 140 tokens) permite vectorizar miniaturas y consultarlas con texto o con otra imagen directamente en local.
- Deduplicación y clústering de contenido: embeddings generados on-device sirven para agrupar noticias, correos o notas similares sin salir del terminal.
- Clasificación y filtrado semántico en pipelines de notificaciones: el modelo puntúa la relevancia de cada ítem frente a un perfil vectorial precalculado, con latencia contenida al ejecutarse en NPU.
- Recomendación de contenido en apps de lectura: se calculan embeddings de artículos y del historial del usuario para sugerir lecturas afines dentro del dispositivo.
- Moderación de contenido en local: embeddings de texto permiten detectar similitud con patrones previamente etiquetados como sensibles sin subir el contenido a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU/NPU: MediaTek MT6993 (Dimensity 9500). Requiere NPU compatible con el Neuropilot SDK v9.0.3; no se ha validado en otros SoCs.
- Almacenamiento: el repositorio ocupa 1,6 GB, más el espacio adicional del runtime LiteRT-LM.
- RAM: no disponible en la información del repositorio.
- Dispositivo de referencia: Oppo Find X9 Pro con ColorOS 17.
- Runtime y despliegue: LiteRT-LM v2.5.0 con Neuropilot SDK v9.0.3; cliente de ejemplo `usysnap`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: los pesos están compilados para la NPU del MT6993, no en formatos genéricos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay información suficiente para comparar con modelos de embeddings on-device equiparables (por ejemplo, variantes de EmbeddingGemma o E5-small desplegadas en móvil), ya que el repositorio no publica métricas de calidad ni de rendimiento comparadas. La única referencia es el modelo base declarado, `google/embeddinggemma-2`, del que esta build es una cuantización/portado:

| Aspecto | embeddinggemma-2-mt6993-npu | google/embeddinggemma-2 (base) |
|---|---|---|
| Tarea | feature-extraction | feature-extraction |
| Licencia | apache-2.0 | no disponible en este repo (heredada, apache-2.0) |
| Formato | LiteRT-LM para NPU MT6993 | no disponible en este repo |
| Modalidades | texto + visión (audio excluido) | no disponible en este repo |
| Contexto texto / visión | 1024 / 140 | no disponible en este repo |
| Disponibilidad | solo NPU MT6993, cliente usysnap | hub oficial de Google |

## Limitaciones y advertencias

- Build no oficial: el autor indica explícitamente que se trata de una compilación no oficial («Unofficial pre-compiled build»), por lo que el soporte y la trazabilidad dependen de un único mantenedor.
- Lock-in de hardware: solo funciona en el SoC MediaTek MT6993 con Neuropilot SDK v9.0.3 y LiteRT-LM v2.5.0; no hay portabilidad documentada a otros chips.
- Contexto muy limitado para texto (1024 tokens) y para visión (140 tokens), lo que restringe la indexación de documentos largos o imágenes complejas.
- Torre de audio omitida en esta build; los casos de uso multimodales de audio no son viables.
- No hay información publicada sobre sesgos, tasas de alucinación ni idiomas soportados.
- Riesgo de degradación numérica por conversión a FP16 y cuantización, no medida con benchmarks en el repositorio.
- Licencia apache-2.0 en el repositorio de esta build; no se documentan aquí restricciones adicionales del modelo base, pero conviene verificar la licencia de `google/embeddinggemma-2` antes de uso comercial.
- Dependencia de un cliente concreto (`usysnap`); no se describe integración con SDK de Android estándar ni con APIs de ML Kit.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; falta validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/usyless/embeddinggemma-2-mt6993-npu
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Cliente/runtime usysnap: https://github.com/usyless/usysnap
- Cuaderno de compilación: https://github.com/usyless/usysnap/blob/main/scripts/colab/embeddinggemma2_mt6993_npu.ipynb
- LiteRT-LM: https://ai.google.dev/edge/litert-lm
- Neuropilot SDK de MediaTek: https://neuropilot.mediatek.com/
