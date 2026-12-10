# WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, emplea una arquitectura hibrida que combina 30 capas Gated DeltaNet con 10 capas de atencion dispersa (QSA), ademas de un tower de vision y un bloque MTP (multi-token prediction) para decodificacion especulativa. Esta ficha documenta concretamente el artefacto NInfer v3 publicado por WaveCut, una conversion del GGUF Q8_0 de Unsloth optimizada para el motor de inferencia NInfer-all.

El modelo resuelve tareas multimodales de imagen-texto a texto con un coste computacional de inferencia reducido gracias a su naturaleza MoE: solo se activan 8 de los 256 expertos enrutados por capa, mas un experto compartido. Su ventana de contexto, los idiomas soportados y los datos exactos de entrenamiento no estan disponibles en la informacion proporcionada.

La relevancia de este artefacto concreto reside en su empaquetado: mantiene los bloques de cuantizacion ggml byte a byte y anade una cabeza de propuesta de 131.072 filas para acelerar la decodificacion especulativa mediante el bloque MTP, con soporte de vision en BF16. Requiere exclusivamente el motor NInfer-all (rama `master`), ya que las builds estandar de NInfer rechazan este fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas de atencion dispersa (QSA), con tower de vision y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token; 8 de 256 expertos enrutados mas 1 experto compartido por capa |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (expertos, shared experts, proyecciones, cabeza de salida, tabla de tokens); BF16 (routers, indexer, normas, Vision tower); FP32/BF16 en controles GDN |
| Idiomas soportados | no disponible (la cabeza de propuesta incluye 1.024 tokens rusos frecuentes, lo que sugiere cobertura multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v3), 39.374.825.216 bytes (36,67 GiB); derivado de GGUF Q8_0 |
| Tamano del repositorio | 117,8 GB |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF (revisiones 85a51187 y 400b9113) |
| Motor de inferencia | NInfer-all (rama `master`, commit e626020593 o posterior) |
| Componentes incluidos | Texto, Vision tower (BF16, 0,9 GB), bloque MTP, cabeza de propuesta |
| Tabla n-gram | Externa: WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3 (SHA-256 3d2a20b5...) |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atencion: 30 capas Gated DeltaNet (un modelo de estado recurrente con compuertas) y 10 capas de atencion dispersa QSA, sobre 40 capas totales. Cada capa contiene 256 expertos enrutados de los que se activan 8 por token, mas un experto compartido, lo que resulta en unos 3B parametros activos sobre 35B totales. El modelo incorpora un embedding n-gram con hashing (tabla publicada por separado), un tower de vision para entrada de imagenes y video, y un bloque MTP (multi-token prediction) que actua como cabeza de propuesta para decodificacion especulativa.

El artefacto NInfer v3 preserva los bloques ggml de cuantizacion Q8_0 del GGUF original byte a byte, con representacion expert-major (cada experto ocupa un rango contiguo de bytes). Los routers se almacenan en BF16 (convertidos desde F32 del GGUF), el indexer de las capas QSA en BF16, y las normas, convoluciones y parametros `A_log`/`dt_bias` en BF16/FP32 segun las convenciones del exportador de llama.cpp. La cabeza de propuesta contiene 131.072 filas de la cabeza de salida en sus bloques Q8_0. El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen en el commit e45bb9529f.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen-texto a texto), segun el pipeline declarado `image-text-to-text`.
- Procesamiento de imagenes y video mediante el tower de vision incluido en BF16, con las configuraciones de preprocesador de imagen y video de la release.
- Decodificacion especulativa acelerada mediante el bloque MTP y la cabeza de propuesta de 131.072 filas.
- Embedding n-gram con hashing para mejora de representacion lexica (tabla externa).
- Capacidades multilingues: no confirmadas oficialmente, aunque la cabeza de propuesta incluye 1.024 tokens rusos frecuentes, lo que indica al menos cobertura de ruso ademas del ingles probable.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal local en GPU de gama alta: el artefacto esta disenado para RTX 3090 y RTX A6000 (etiquetas del repositorio), permitiendo ejecutar un modelo de 35B con vision en hardware de estacion de trabajo mediante cuantizacion Q8_0 y 3B parametros activos.
- Analisis de imagenes y video en pipelines de documentacion: el tower de vision en BF16 y las configuraciones de preprocesador permiten procesar entradas visuales junto a texto, adecuado para extraccion de informacion de capturas, diagramas o fotogramas.
- Generacion de texto acelerada con decodificacion especulativa: el bloque MTP y la cabeza de propuesta reducen la latencia por token al proponer borradores que la cabeza completa verifica, util en servicios interactivos con requisitos de baja latencia.
- Procesamiento de texto multilingue con enfasis en ruso e ingles: la inclusion de tokens rusos frecuentes en la cabeza de propuesta sugiere un uso previsto para cargas de trabajo en esos idiomas, aunque la cobertura exacta no esta documentada.
- Despliegue en entornos con memoria limitada: los 36,67 GiB del fichero principal caben en GPUs de 48 GB (A6000) y, con planificacion de offload, en 24 GB (RTX 3090), gracias a la representacion expert-major que facilita la carga selectiva de expertos.
- Investigacion en arquitecturas hibridas SSM-atencion: las 30 capas Gated DeltaNet combinadas con QSA ofrecen un banco de pruebas para estudiar eficiencia de atencion lineal frente a atencion dispersa en modelos MoE.
- Evaluacion de motores de inferencia alternativos: el artefacto sirve para comparar el rendimiento de NInfer-all frente a llama.cpp u otros motores sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 37 GB para el fichero principal en Q8_0 (36,67 GiB), mas 0,9 GB del Vision tower en BF16 y la tabla n-gram externa (tamano no especificado). Total estimado en torno a 38-40 GB en GPU.
- GPU recomendadas: RTX A6000 (48 GB) para carga completa; RTX 3090 (24 GB) requiere offload parcial de capas o expertos a RAM/CPU.
- Cabe en consumer GPU: solo en RTX 3090/4090 (24 GB) con offload parcial; no cabe integramente en GPUs de 24 GB o menos.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master`, commit e626020593 o posterior). Las builds estandar de NInfer rechazan este fichero. No es compatible con llama.cpp, vLLM, Ollama ni TGI en el formato `.ninfer`.
- Latencia y throughput: no disponibles. La decodificacion especulativa via MTP y cabeza de propuesta esta disenada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (NInfer v3, este artefacto) | 35B | ~3B | no disponible | Apache 2.0 | `.ninfer` / NInfer-all |
| Qwen4-35B-A3B (GGUF Q8_0 de Unsloth) | 35B | ~3B | no disponible | Apache 2.0 | GGUF / llama.cpp y derivados |
| Qwen4-35B-A3B (original Qwen) | 35B | ~3B | no disponible | Apache 2.0 | safetensors / transformers |

La comparativa con modelos de otras familias (por ejemplo, otros MoE de ~30-40B con ~3B activos) no esta disponible en la informacion proporcionada. La diferencia principal entre las tres variantes listadas es el formato y el motor de inferencia, no los pesos subyacentes.

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero `.ninfer` solo funciona con NInfer-all desde el commit e626020593; las builds estandar de NInfer lo rechazan. No es portable a llama.cpp, vLLM, Ollama ni TGI.
- Dependencia de ficheros externos: la tabla n-gram se publica en un repositorio separado (WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3); sin ella el modelo no opera segun lo previsto. Se recomienda la tabla BF16.
- Actualizacion del bloque MTP: los ficheros descargados antes del 7 de diciembre de 2026 contienen el bloque MTP antiguo y deben descargarse de nuevo. Las caches de contexto en disco y los perfiles de expertos grabados con la version anterior quedan invalidados.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas: la cobertura oficial no esta declarada; la presencia de tokens rusos en la cabeza de propuesta sugiere sesgo hacia ruso e ingles, con cobertura incierta en castellano.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el artefacto hereda las condiciones del modelo base de Qwen y del GGUF de Unsloth.
- El autor solicita patrocinio para costear las GPU de desarrollo; el proyecto depende de un unico mantenedor y de la rama `master` de un fork, lo que supone riesgo de mantenimiento a largo plazo.
- Tamano del repositorio de 117,8 GB: requiere almacenamiento considerable y ancho de banda para la descarga inicial.

## Enlaces

- Repositorio Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3
- Modelo base GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Motor NInfer: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit del motor requerido: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit de pesos MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor: https://selit.ski/#contact
