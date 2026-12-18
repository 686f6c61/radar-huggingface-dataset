# Shaunish/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una redistribución en formato GGUF de una variante "uncensored" (mediante técnicas de abliteration) del modelo base Qwen/Qwen4-35B-A3B. La ficha corresponde al repositorio de Shaunish, que replica el trabajo de cuantización publicado originalmente por AtomicChat. El modelo está orientado a inferencia local con llama.cpp y a pipelines de imagen-texto-a-texto, según el campo `pipeline_tag` del repositorio.

El nombre indica una arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. El repositorio ofrece cuantizaciones dinámicas de 2 a 4 bits (AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS) en dos versiones (v1.8 original y v6 con una LoRA de reparación separada) y pesa 517,5 GB en total.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B en hardware de consumo mediante cuantización agresiva, eliminando las restricciones de contenido del modelo original. No obstante, el repositorio no publica datos de idiomas, benchmarks ni detalles de entrenamiento, y el recuento de parámetros aparece marcado como no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), inferida del sufijo A3B del nombre; detalles no disponibles |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (según el sufijo A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS (GGUF dinámico); BF16, FP8 y NVFP4 en safetensors (versión 1.8); MLX 4-bit en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors, MLX |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La variante "Uncensored" se obtiene mediante abliteration, una técnica que identifica y elimina direcciones de activación asociadas al rechazo de contenido, reduciendo la tendencia del modelo a negarse a responder. El proceso de cuantización utiliza imatrix (matrices de importancia) para calibrar la pérdida de precisión en las cuantizaciones de baja bits.

La versión v6 incorpora una LoRA de reparación separada (Repair LoRA) que, según el autor, reduce el número de tokens de salida en un 19,1% y el tiempo de generación en un 17,1% frente a la versión 1.8 en 2.400 ejecuciones emparejadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen4.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), lo que sugiere capacidades multimodales de entrada.
- Generación de código y matemáticas, presumiblemente heredadas del modelo base, aunque no hay benchmarks que lo confirmen.
- Comportamiento "uncensored": menor tasa de rechazo ante solicitudes sensibles gracias a la abliteration.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ2 e IQ3 permiten cargar un MoE de 35B en GPUs con 12-24 GB de VRAM, algo inviable en precisión completa.
- Asistentes conversacionales sin filtros de contenido: para aplicaciones de investigación en seguridad, red teaming o generación creativa donde se requiere menor tasa de rechazo.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados.
- Prototipado de agentes con llama.cpp: la integración con llama.cpp facilita el despliegue en entornos sin infraestructura de servidor dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece múltiples niveles de compresión para medir el compromiso entre calidad y tamaño en un mismo modelo.
- Investigación sobre abliteration: útil para estudiar el efecto de la eliminación de direcciones de rechazo en modelos MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la comparación interna entre versiones: v6 con Repair LoRA usa un 19,1% menos de tokens de salida y tarda un 17,1% menos que v1.8 en 2.400 ejecuciones emparejadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El repositorio pesa 517,5 GB en total, pero cada cuantización individual ocupa una fracción. Las cuantizaciones IQ2 de un MoE de 35B suelen situarse en torno a 10-15 GB, e IQ4 en torno a 20-25 GB, aunque estos valores son estimaciones basadas en el tamaño nominal y no en datos del repositorio.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: probable para las cuantizaciones IQ2 e IQ3 en GPUs de 16-24 GB, pero no confirmado por el autor.
- Opciones de despliegue: llama.cpp (indicado en los tags), Atomic Chat (aplicación del autor de la cuantización original), MLX 4-bit para Apple Silicon.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors, MLX | Variante abliterated, cuantizaciones dinámicas IQ2-IQ4 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con filtros de contenido |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La abliteration reduce los filtros de seguridad, lo que aumenta el riesgo de generar contenido dañino, ilegal o sesgado; no es apto para producción sin moderación externa.
- El recuento de parámetros está marcado como no verificado en el repositorio; el tamaño real de los pesos y la VRAM necesaria deben medirse empíricamente.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni benchmarks, lo que dificulta evaluar su calidad frente al modelo base.
- Las cuantizaciones IQ2 e IQ3 introducen pérdida de precisión significativa; la calidad puede degradarse en tareas de razonamiento o código.
- La licencia Apache 2.0 del modelo base se mantiene, pero el uso comercial de una variante abliterated puede conllevar riesgos legales y reputacionales según la jurisdicción.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- La versión v6 requiere aplicar una LoRA de reparación separada para obtener los beneficios de rendimiento declarados; sin ella, el comportamiento es el de v1.8.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shaunish/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio original de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
