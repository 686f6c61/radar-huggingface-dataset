# WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3

## Resumen

Qwen4-35B-A3B-Q8_0-NInfer-v3 es un artefacto de cuantización publicado por el usuario WaveCut para el motor de inferencia NInfer (concretamente su fork NInfer-all). Empaqueta en formato GGUF el modelo Qwen4-35B-A3B de Qwen en su variante Q8_0 preparada por Unsloth, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token.

El modelo base combina 40 capas (30 de Gated DeltaNet y 10 de atención dispersa QSA), 256 expertos enrutados por capa con 8 activos más un experto compartido, una torre de visión, un bloque MTP (multi-token prediction) para decodificación especulativa y una tabla de embeddings de n-gramas con hash. Este artefacto conserva los bloques ggml de cuantización Q8_0 byte a byte e incorpora los pesos MTP actualizados por Qwen el 7 de diciembre de 2026.

Es relevante porque demuestra una ruta de ejecución de un MoE multimodal de 35B en GPUs de consumo y estación de trabajo (el autor etiqueta RTX 3090 y RTX A6000), con soporte de visión, decodificación especulativa mediante MTP y cuantización Q8_0, aunque queda restringido a un motor concreto: las compilaciones estándar de NInfer rechazan el archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa (8 activos + 1 compartido), torre de visión, bloque MTP y embeddings de n-gramas con hash |
| Parametros totales | 35B (familia Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q8_0 para expertos, proyecciones, cabeza de salida y tabla de tokens; BF16 para routers, indexador QSA, torre de visión y bloque MTP (matrices Q8_0) |
| Idiomas soportados | No disponible (la tabla de propuesta incluye 1.024 tokens frecuentes en ruso entre los 131.072 tokens más frecuentes del corpus de ranking) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3; el modelo base de Unsloth es GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con dos mecanismos de atención distintos: 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención dispersa QSA, combinadas con conexiones hiper-conexión entre capas. Cada capa enruta cada token a 8 de sus 256 expertos más un experto compartido, lo que reduce el coste de cómputo a unos 3B parámetros activos sobre 35B totales. Adicionalmente incorpora una tabla de embeddings de n-gramas con hash, una torre de visión para entrada de imagen y vídeo, y un bloque MTP con cabeza de propuesta para decodificación especulativa.

El artefacto NInfer v3 no reentrena ni recalibra: conserva los bloques ggml Q8_0 del GGUF de Unsloth byte a byte y los multiplica en sitio en el motor. Los routers pasan a BF16, las proyecciones de hiper-conexión permanecen en Q8_0 ggml, y los controles GDN (normas, convolución, `A_log`, `dt_bias`) se restauran en BF16/FP32 siguiendo las convenciones del exportador de llama.cpp. La cabeza de propuesta usa las 131.072 filas más frecuentes de la cabeza de salida, y el bloque MTP corresponde a la versión publicada por Qwen el 2026-12-07 (revisión `400b9113` del GGUF de Unsloth). No se dispone de datos sobre volumen de tokens, composición del dataset ni etapas de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento con aproximadamente 3B parámetros activos por token.
- Procesamiento multimodal de entrada imagen y texto (pipeline `image-text-to-text`), con torre de visión en BF16 y preprocesadores de imagen y vídeo incluidos.
- Decodificación especulativa mediante bloque MTP con cabeza de propuesta de 131.072 filas y verificación con la cabeza completa.
- Eficiencia de memoria y cómputo gracias a la arquitectura MoE (8 de 256 expertos activos) y a las capas Gated DeltaNet de atención lineal.
- Soporte de contexto amplio derivado de las capas lineales (longitud exacta no disponible).
- Capacidades multilingües: no detalladas; la tabla de propuesta incluye 1.024 tokens frecuentes en ruso, lo que sugiere cobertura de ese idioma.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en estación de trabajo: el artefacto incluye la torre de visión y los preprocesadores de imagen y vídeo, por lo que puede analizar capturas, diagramas o fotogramas junto con texto en equipos con una RTX 3090 o RTX A6000, GPUs etiquetadas por el autor como objetivo.
- Despliegue local con Q8_0 sin pérdida adicional de calibración: al conservar los bloques ggml byte a byte, la salida de texto sin borradores es idéntica a la del GGUF de origen, útil para validar resultados frente a una referencia.
- Decodificación especulativa en producción: el bloque MTP permite generar borradores y verificarlos con la cabeza completa, reduciendo la latencia por token en escenarios de generación larga.
- Procesamiento de documentos técnicos largos: las 30 capas Gated DeltaNet mantienen estado lineal, lo que favorece secuencias extensas con menos memoria de clave-valor.
- Evaluación comparativa de cuantizaciones: sirve como referencia Q8_0 para medir el impacto de cuantizaciones inferiores (Q6_K, Q4_K_M) en el mismo modelo base.
- Investigación en motores de inferencia: es un artefacto de referencia que ejercita decodificación especulativa MTP, embeddings de n-gramas y torre de visión en un mismo formato, útil para desarrolladores que trabajan sobre NInfer-all y forks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 39,4 GB. La torre de visión en BF16 ocupa 0,9 GB y la tabla de n-gramas se distribuye como repositorio aparte.
- VRAM estimada: aproximadamente 40 GB o más para cargar todos los pesos Q8_0 y BF16, más el espacio de contexto y la caché de estado de las capas lineales (estimación propia a partir del tamaño del repositorio; no publicada por el autor).
- GPU recomendadas por el autor: RTX 3090 (24 GB, no cabe en cuantización Q8_0 completa; requeriría descarga parcial o menor cuantización) y RTX A6000 (48 GB, ajustada).
- GPUs de centro de datos como A100 80 GB o H100 80 GB: caben con holgura para el Q8_0.
- Despliegue: motor NInfer-all (commit `e626020593` o posterior) mediante releases de GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta). Las compilaciones estándar de NInfer rechazan este archivo. No hay soporte indicado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3 | 35B / ~3B | No disponible | Apache 2.0 | GGUF (NInfer v3) | Solo NInfer-all; incluye visión, MTP y n-gramas |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / ~3B | No disponible | Apache 2.0 (herencia del base) | GGUF (varias cuantizaciones) | Modelo base de este artefacto; compatible con llama.cpp y otros motores GGUF |
| Qwen/Qwen4-35B-A3B | 35B / ~3B | No disponible | Apache 2.0 | Safetensors (formato base de Qwen) | Pesos originales del modelo; sin cuantizar |

No se dispone de datos de benchmarks ni de contexto publicado en la información proporcionada para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Restricción de motor: stock NInfer rechaza el archivo; se requiere NInfer-all (commit `e626020593` o posterior) o la imagen Docker indicada. No es un GGUF utilizable en llama.cpp, Ollama o vLLM.
- Bloque MTP actualizado el 2026-12-07: las descargas anteriores deben repetirse; la caché de contexto en disco y los perfiles de expertos registrados con la versión anterior se invalidan.
- La tabla de n-gramas no está incluida en el repositorio; se publica aparte en `WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all`. Sin ella, las funciones de n-gramas no están operativas.
- Tamaño de 39,4 GB en Q8_0, lo que dificulta la ejecución en GPUs de 24 GB en configuración completa.
- Riesgo de alucinación inherente a modelos generativos de este tamaño; no se han publicado evaluaciones de seguridad o fiabilidad para esta variante.
- Idiomas soportados no documentados oficialmente; la inclusión de tokens en ruso en la cabeza de propuesta no implica una evaluación de calidad en ese idioma.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el artefacto depende de un fork de terceros con mantenimiento financiado por el autor, lo que supone un riesgo de continuidad.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Commit mínimo de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit de Qwen con los pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
