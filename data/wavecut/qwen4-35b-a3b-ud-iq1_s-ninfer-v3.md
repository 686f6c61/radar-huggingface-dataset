# WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3

## Resumen

WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3 es un artefacto de cuantización del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Qwen y cuantizado por Unsloth. Este artefacto concreto lo publica WaveCut y está empaquetado en el formato propietario NInfer v3, pensado para el motor de inferencia NInfer-all (rama `master` del repositorio `iamwavecut/ninfer-all`). El modelo base tiene 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, con 40 capas de las cuales 30 son Gated DeltaNet y 10 son atención dispersa (QSA).

La relevancia de este artefacto reside en su agresiva compresión: el archivo único ocupa 10,10 GiB, lo que permite ejecutar un modelo de 35B en GPUs de consumo como la RTX 3090 o la RTX A6000, según indican las etiquetas del repositorio. Incorpora además una torre de visión (image-text-to-text), un bloque MTP (multi-token prediction) para decodificación especulativa y una tabla de n-gramas hasheada publicada por separado.

Es importante subrayar que este no es un GGUF estándar ni funciona con llama.cpp, Ollama o vLLM: requiere una compilación específica de NInfer-all (a partir del commit `e626020593`). Las compilaciones estándar de NInfer rechazan el archivo porque la familia de modelos y los formatos `gguf_*` solo existen en esa rama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas de atención dispersa (QSA), con bloque MTP y torre de visión |
| Parámetros totales | 35B (aproximado, según nombre del modelo) |
| Parámetros activos | ~3B por token (8 expertos enrutados + 1 compartido, de 256 por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mezcla por tensor: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, Q4_K, Q5_K, Q8_0, IQ4_NL, BF16, FP32 |
| Idiomas soportados | no disponible (la tabla de n-gramas incluye 1.024 tokens frecuentes en ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario NInfer v3); modelo base en GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una mezcla de expertos con 40 capas: 30 capas Gated DeltaNet (un mecanismo de atención lineal recurrente) y 10 capas de atención dispersa. Cada capa contiene 256 expertos enrutados, de los cuales se activan 8 por token más un experto compartido, resultando en unos 3B parámetros activos. Incorpora además un embedding de n-gramas hasheado, una torre de visión y un bloque MTP para predicción multi-token.

Este artefacto concreto no entrena el modelo: es una conversión de cuantización. Conserva los bloques ggml de cada tensor byte a byte (excepto las matrices de hiperconexión que el GGUF almacena como Q4_K, requantizadas a Q8_0). Los expertos enrutados usan IQ1_S en 24 capas, IQ1_M en 8 y IQ2_XXS en 8 para las proyecciones gate/up, mientras que las proyecciones down usan IQ2_XXS (32 capas) e IQ2_XS (8). Los expertos compartidos están en Q5_K. Los routers se guardan en BF16. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día (commit `e45bb952`). No se dispone de información sobre el dataset de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text declarado).
- Procesamiento de imágenes y vídeo mediante la torre de visión incluida (mmproj-BF16, 0,9 GB).
- Decodificación especulativa mediante el bloque MTP con cabeza de propuesta (131.072 filas del output head en Q4_K).
- Embedding de n-gramas hasheado para mejorar la eficiencia en la representación de tokens.
- Soporte multilingüe: no confirmado; la tabla de n-gramas incluye tokens frecuentes en ruso.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el archivo de 10,10 GiB permite ejecutar un modelo de 35B (3B activos) en una RTX 3090 (24 GB) o RTX A6000 (48 GB), dejando margen para contexto y caché KV. Adecuado para desarrolladores que quieren probar un MoE grande sin infraestructura de centro de datos.
- Procesamiento de documentos con imágenes: al incluir torre de visión, puede extraer información de capturas, diagramas o documentos escaneados en pipelines de digitalización.
- Prototipado de asistentes multimodales: la ventana de contexto y la naturaleza MoE permiten conversaciones multi-turno con imágenes intercaladas, útil para demos y validación de producto.
- Investigación en cuantización extrema: sirve como caso de estudio de cómo la cuantización mixta por tensor (IQ1_S/IQ2_XXS) afecta la calidad en modelos MoE con capas híbridas (DeltaNet + atención dispersa).
- Evaluación de decodificación especulativa: el bloque MTP con cabeza de propuesta permite medir la aceleración por drafting en entornos con presupuesto de VRAM limitado.
- Experimentación con Gated DeltaNet: útil para investigadores que estudian mecanismos de atención lineal frente a atención completa en modelos de gran escala.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita uso comercial, siempre que se cumplan las condiciones del motor NInfer-all.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 10,10 GiB; con caché KV y overhead del motor, se estima un consumo de 12-16 GB según longitud de contexto (estimación, no confirmada en la información).
- GPU recomendadas: RTX 3090 (24 GB) y RTX A6000 (48 GB), según las etiquetas del repositorio.
- Cabe en GPU de consumo: sí, en RTX 3090 y superiores; probablemente también en RTX 4090 (24 GB).
- Opciones de despliegue: exclusivamente NInfer-all (rama `master`, commit `e626020593` o posterior). No compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Motor |
|---|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3 | 35B | ~3B | no disponible | Apache 2.0 | .ninfer | NInfer-all |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B | ~3B | no disponible | Apache 2.0 | GGUF | llama.cpp y compatibles |
| Qwen/Qwen4-35B-A3B (original) | 35B | ~3B | no disponible | Apache 2.0 | safetensors | Transformers, vLLM, etc. |

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona con NInfer-all; las compilaciones estándar de NInfer lo rechazan.
- Cuantización extrema: IQ1_S en la mayoría de expertos implica pérdida de calidad no cuantificada en la información disponible; no apto para tareas que requieran precisión alta sin validación previa.
- Tabla de n-gramas externa: el archivo no incluye la tabla; debe descargarse por separado (WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3) o usar otra tabla con las mismas constantes hash y geometría.
- Actualización del bloque MTP: los archivos descargados antes del 7 de diciembre de 2026 contienen el bloque antiguo y deben descargarse de nuevo; las cachés de disco previas no son válidas.
- Idiomas soportados no confirmados: no hay lista oficial; la presencia de tokens rusos en la tabla de n-gramas sugiere sesgo hacia ese idioma en la selección de tokens frecuentes.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el motor NInfer-all es un proyecto personal con financiación precaria (el autor busca patrocinadores), lo que supone riesgo de mantenimiento a largo plazo.
- Contexto máximo no especificado: no se puede planificar el dimensionamiento de la caché KV sin ese dato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Motor NInfer: https://github.com/Neroued/ninfer
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit del motor: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases del motor: https://github.com/iamwavecut/ninfer-all/releases
- Commit de actualización MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor: https://selit.ski/#contact
