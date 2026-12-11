# prithivMLmods/Qwen4-35B-A3B-Uncensored-GGUF-Collection

## Resumen

Esta ficha describe la colección de cuantizaciones GGUF publicada por el usuario prithivMLmods bajo el identificador `Qwen4-35B-A3B-Uncensored-GGUF-Collection`. No se trata de un modelo original, sino de un repositorio agregador que recopila versiones cuantizadas y "uncensored" (abliterated/decensored) de modelos derivados de Qwen4-35B-A3B, el modelo base de Alibaba con arquitectura Mixture-of-Experts (MoE). El repositorio incluye variantes de distintos autores de la comunidad (AtomicChat, OpenUncensored, dealignai) junto con ficheros de proyección multimodal compartidos.

Los modelos derivados conservan la arquitectura multimodal image-text-to-text del base y añaden soporte para decodificación especulativa mediante Multi-Token Prediction (MTP) integrado en los pesos, además de cuantizaciones NVFP4 optimizadas para hardware NVIDIA Blackwell (arquitecturas SM120, GB202, B200, B300). El paquete está pensado para inferencia local con llama.cpp, llama-server y llama-cli.

La relevancia actual radica en que combina tres tendencias: modelos MoE con pocos parámetros activos para eficiencia, cuantización de precisión ultra-baja (FP4) para GPUs de consumo y de centro de datos, y variantes sin censura para casos de uso donde el filtrado del modelo base resulta limitante. El dato de parámetros reales en safetensors (56,4 mil millones) no coincide con la nomenclatura "35B-A3B" del nombre, lo que conviene tener en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con Multi-Token Prediction (MTP) y Qwen Sparse Attention (QSA) segun tags |
| Parametros totales | 56.376.752.001 (dato real en safetensors); la nomenclatura del nombre indica 35B-A3B |
| Parametros activos | 3B segun la nomenclatura "A3B" (no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, Q4_K_M, Q4_K_S, Q8_0, mmproj-bf16, mmproj-q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con enrutamiento de expertos, atención dispersa (Qwen Sparse Attention, QSA) y un codificador de visión para entrada de imágenes, según los tags del repositorio. La nomenclatura "A3B" indica aproximadamente 3 mil millones de parámetros activos por token sobre un total nominal de 35B, aunque el recuento real de safetensors asciende a 56,4 mil millones, discrepancia que probablemente refleje el total incluyendo el codificador de visión y cabezas adicionales.

Las variantes incluidas incorporan MTP (Multi-Token Prediction) con cabezas de predicción adicionales empaquetadas en los pesos GGUF, lo que permite decodificación especulativa sin modelo borrador separado. Los derivados "uncensored" han sido sometidos a procesos de abliteration/decensoring (tag "heretic") que eliminan o atenúan las capas de rechazo del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante ficheros mmproj.
- Razonamiento y generación de código (capacidades heredadas del base Qwen4, no verificadas en esta ficha).
- Decodificación especulativa integrada vía MTP para acelerar la inferencia local.
- Cuantización NVFP4 optimizada para aceleradores NVIDIA Blackwell.
- Respuestas sin las capas de rechazo del modelo original (variantes uncensored/abliterated).
- Soporte de despliegue en llama.cpp, llama-server y llama-cli.
- Idiomas: únicamente inglés según el campo `language`.

## Casos de uso

- Inferencia local en estación de trabajo con GPU Blackwell: cargar la variante NVFP4 (46 GB) en una RTX Pro 6000 o RTX 50-series para obtener la máxima eficiencia de memoria y velocidad con decodificación MTP.
- Despliegue en servidor con llama-server: servir la variante Q4_K_M (36,1 GB) como endpoint compatible con OpenAI para aplicaciones conversacionales internas, equilibrando calidad y huella de memoria.
- Análisis de imágenes y documentos: usar los ficheros mmproj junto con el modelo para tareas de image-text-to-text, como descripción de capturas o extracción de información de figuras.
- Investigación sobre alineación y censura: comparar el comportamiento de las variantes uncensored frente al base Qwen4-35B-A3B para estudiar el efecto de la abliteration en dominios sensibles.
- Evaluación de cuantizaciones: medir la degradación de calidad entre Q8_0 (60 GB), Q4_K_M (36,1 GB) y NVFP4 (46 GB) sobre el mismo conjunto de prompts para elegir el compromiso adecuado.
- Prototipado de asistentes multimodales sin conexión: ejecutar el modelo en hardware de consumo con Q4_K_S (34,7 GB) para entornos con requisitos de privacidad y sin acceso a la nube.
- Benchmarking de decodificación especulativa: comparar el throughput con MTP frente a decodificación estándar en llama.cpp para cuantificar la aceleración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para NVFP4: ~46 GB (requiere GPU Blackwell con soporte FP4: RTX Pro 6000, RTX 50-series, B200, B300).
- VRAM estimada para Q4_K_M: ~36,1 GB; Q4_K_S: ~34,7 GB; Q8_0: ~60 GB.
- Ficheros mmproj adicionales: 903 MB (bf16) o 614 MB (q8_0) para capacidades de visión.
- GPU recomendadas: NVIDIA Blackwell (RTX Pro 6000, B200, B300) para NVFP4; para Q4_K_M se requiere al menos 40 GB de VRAM (A100 40GB/80GB, H100, o varias GPU de consumo).
- No cabe en GPUs de consumo convencionales de 24 GB en las cuantizaciones publicadas; requeriría partición entre GPU y CPU (offload) en llama.cpp.
- Opciones de despliegue: llama.cpp, llama-server, llama-cli, text-generation-inference (tag), transformers.
- Latencia y throughput: no disponibles; la decodificación MTP está orientada a mejorar el throughput en hardware Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4B (3B activos) | no disponible | apache-2.0 | safetensors | Modelo original de Alibaba, con censura |
| Esta colección (variantes uncensored) | 56,4B (3B activos) | no disponible | apache-2.0 | GGUF | Derivados abliterated con MTP y NVFP4 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El recuento real de parámetros (56,4B) difiere del nombre comercial "35B-A3B"; verificar requisitos de memoria antes de desplegar.
- Las variantes uncensored eliminan filtros de seguridad: pueden producir contenido sensible, ofensivo o legalmente problemático sin restricciones.
- Riesgo de alucinación inherente a los modelos de lenguaje; no verificado en esta colección.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Longitud de contexto no especificada en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por variantes sin censura recae en el desplegador.
- NVFP4 requiere hardware Blackwell específico; en GPUs anteriores habrá que usar las cuantizaciones K-quant.
- El repositorio es una colección agregada de terceros; la calidad de cada variante depende del autor original (AtomicChat, OpenUncensored, dealignai).
- La model card está incompleta (se corta en la sección de dealignai) y no documenta el proceso de cuantización ni validación de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-Uncensored-GGUF-Collection
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Variante OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante dealignai: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
