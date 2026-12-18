# WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3

## Resumen

Qwen4-35B-A3B-Q8_0-NInfer-v3 es un artefacto de inferencia publicado por WaveCut que empaqueta el modelo Qwen4-35B-A3B de Qwen (en su versión GGUF cuantizada por Unsloth) en un formato específico para el motor NInfer, en concreto para el fork NInfer-all del autor. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, lo que permite ejecutarlo en GPU de consumo y de gama profesional como RTX 3090 o RTX A6000.

El modelo combina 40 capas (30 de tipo Gated DeltaNet y 10 de atención dispersa QSA), 256 expertos enrutados con ocho activos más un experto compartido por token, una torre de visión, un bloque MTP (multi-token prediction) para decodificación especulativa y una tabla de embeddings de n-gramas con hash. La relevancia de este artefacto radica en que conserva los bloques ggml de cada tensor byte a byte, de modo que el motor multiplica los bloques directamente en memoria, y en que integra los pesos MTP actualizados por Qwen el 7 de diciembre de 2026.

El repositorio ocupa 117,8 GB y acumula 19.043 descargas. Su licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, por lo que soporta entrada multimodal de imagen y vídeo además de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados, 8 activos + 1 compartido por token, torre de visión y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (expertos enrutados, expertos compartidos, proyecciones QSA y GDN, cabeza de salida y tabla de tokens); BF16/FP32 (routers, normas, convolución, controles GDN, indexador); BF16 en torre de visión y bloque MTP |
| Idiomas soportados | No disponible (el corpus de ranking del cabezal de propuesta incluye 1.024 tokens rusos frecuentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF adaptado al formato NInfer v3 (no compatible con NInfer estándar) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos con dos tipos de capa: 30 capas Gated DeltaNet (una variante de atención lineal con decaimiento) y 10 capas de atención dispersa QSA con indexador en BF16. Cada capa contiene 256 expertos enrutados, de los que se activan ocho más un experto compartido por token, lo que da los aproximadamente 3B de parámetros activos sobre un total de 35B. Además incorpora una tabla de embeddings de n-gramas con hash (componente `ngram`), una torre de visión en BF16 de 0,9 GB con preprocesadores de imagen y vídeo, y un bloque MTP con cabezal de propuesta para decodificación especulativa.

El artefacto no es un modelo entrenado desde cero, sino una reempaquetación del GGUF de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`, revisión `400b9113`) en el formato NInfer v3. Los expertos enrutados se almacenan en orden expert-major (cada experto es un rango contiguo de bytes) con cuantización Q8_0, y el motor multiplica los bloques ggml en su sitio sin descomprimirlos. El bloque MTP corresponde a los pesos que Qwen publicó el 7 de diciembre de 2026 (commit `e45bb952`), y el cabezal de propuesta usa 131.072 filas de la cabeza de salida (los tokens más frecuentes del corpus de ranking del repositorio). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general con un modelo MoE de 35B totales y 3B activos.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión incluida en BF16, con soporte de preprocesado de vídeo.
- Decodificación especulativa mediante el bloque MTP y su cabezal de propuesta, que verifica cada borrador contra la cabeza de salida completa.
- Modelado de secuencias largas mediante las 30 capas Gated DeltaNet, de coste lineal en longitud de contexto, combinadas con 10 capas de atención dispersa.
- Capacidad de representación de n-gramas mediante la tabla de embeddings con hash (publicada como artefacto separado).
- Capacidades multilingües: no disponibles de forma explícita; el cabezal de propuesta incluye 1.024 tokens rusos frecuentes.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el modelo activa solo unos 3B de parámetros por token, por lo que puede ejecutarse en una RTX 3090 o RTX A6000 con el motor NInfer-all, algo inviable para un modelo denso de 35B.
- Procesamiento de documentos con imagen y texto: la torre de visión en BF16 y el preprocesador de vídeo permiten extraer información de capturas, escaneos o fotogramas y responder preguntas sobre ellos en un mismo pipeline.
- Generación de texto de alta calidad con decodificación especulativa: el bloque MTP y el cabezal de propuesta reducen el número de pasos de decodificación, útil en aplicaciones interactivas donde la latencia importa.
- Servicio de chat multi-turno con contexto largo: las capas Gated DeltaNet de coste lineal permiten manejar conversaciones extensas sin el crecimiento cuadrático de la atención completa (la longitud máxima de contexto no está documentada).
- Investigación sobre arquitecturas híbridas: el artefacto expone de forma separada las capas GDN, las capas QSA, los routers en BF16 y la tabla de n-gramas, lo que facilita analizar el comportamiento de cada componente.
- Evaluación de motores de inferencia: al conservar los bloques ggml byte a byte, sirve para comparar el rendimiento de NInfer-all frente a llama.cpp u otros motores sobre los mismos pesos cuantizados.
- Reproducción de resultados con pesos MTP actualizados: el artefacto fija la revisión del bloque MTP del 7 de diciembre de 2026, lo que permite reproducir exactamente el comportamiento de decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 117,8 GB en disco; el modelo completo en Q8_0 ronda esa cifra, aunque al ser MoE solo se activan unos 3B de parámetros por token, lo que reduce el ancho de banda necesario. No se proporciona una estimación de VRAM en ejecución.
- GPU recomendadas: las etiquetas del repositorio mencionan RTX 3090 y RTX A6000 como objetivos de ejecución.
- GPU de consumo: sí, cabe en una RTX 3090 según las etiquetas del autor (no se detalla si con offloading de expertos a RAM o en una sola tarjeta).
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama `master`, commit `e626020593` o posterior). Las builds estándar de NInfer rechazan el archivo porque la familia de modelo y los formatos `gguf_*` solo existen en NInfer-all. Se ofrece la imagen Docker `ghcr.io/iamwavecut/ninfer-all`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B | ~3B | No disponible | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B | ~3B | No disponible | Apache 2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| Este artefacto (NInfer v3) | 35B | ~3B | No disponible | Apache 2.0 | Hugging Face (WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre ellas es el formato de pesos y el motor de inferencia compatible, no la arquitectura ni los parámetros.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona con NInfer-all; las builds estándar de NInfer lo rechazan. Esto limita su uso a un fork mantenido por un único autor.
- Dependencia de mantenimiento: el autor solicita patrocinadores para costear el alquiler de GPU necesario para mantener el proyecto, lo que introduce riesgo de continuidad.
- Versión de pesos MTP: si se descargó el archivo antes del 7 de diciembre de 2026, contiene el bloque MTP antiguo y debe descargarse de nuevo; además, el identificador del artefacto es nuevo, por lo que las cachés de contexto en disco y los perfiles de expertos previos se invalidan.
- Tabla de n-gramas externa: la tabla de n-gramas no está incluida en el archivo; el componente `ngram` referencia un artefacto separado (WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all), y el motor debe leerla desde allí.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no disponible; al ser un modelo de lenguaje de propósito general, aplica el riesgo habitual, pero no hay evaluación publicada en la información disponible.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y los idiomas soportados no están listados.
- Licencia: Apache 2.0 permite uso comercial, pero la licencia del artefacto no cubre posibles restricciones adicionales de los pesos base de Qwen (no detalladas aquí).
- Repositorio de gran tamaño (117,8 GB), lo que exige espacio en disco y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit compatible: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Repositorio NInfer original: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
