# Vontra/Qwen3.8-Flash-Next-MLX-oQ6

## Resumen

Qwen3.8-Flash-Next-MLX-oQ6 es una conversión comunitaria a formato MLX del modelo Qwen3.8-Flash-Next de Qwen, publicada por el usuario Vontra (con empaquetado y validación atribuidos a TensorFold). Se trata de un modelo vision-language de arquitectura sparse mixture-of-experts (`qwen4_exp`) cuantizado en precisión mixta de 6 bits (oQ6) directamente desde el checkpoint BF16 oficial, pensado para ejecutarse en Apple Silicon mediante MLX y MLX-VLM. El repositorio ocupa 155,8 GB repartidos en 31 shards de safetensors.

El modelo base combina 125B parámetros en el modelo de lenguaje (6B activos por token) con 51B parámetros adicionales en embeddings hashed de n-gramas, lo que da un total real de 177.392.830.611 parámetros según los safetensors. Incorpora Gated DeltaNet, Qwen Sparse Attention, 48 capas, 512 expertos enrutados (10 activos más 1 compartido) y una ventana de contexto nativa configurada de 262.144 tokens.

Su relevancia es doble: por un lado, permite ejecutar localmente en Macs de gama alta un modelo de escala frontier con capacidades multimodales; por otro, es un ejemplo de cuantización guiada por sensibilidad por capas, con 228 módulos protegidos a 6/8 bits y grupo de cuantización de tamaño 32 para acomodar las tablas de embeddings de 160 dimensiones. Es una conversión de comunidad, no un lanzamiento oficial de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen4_exp` vision-language sparse MoE (Gated DeltaNet + Qwen Sparse Attention) |
| Parámetros totales | 177.392.830.611 (125B LM + 51B embeddings de n-gramas) |
| Parámetros activos | 6B (10 expertos enrutados de 512, más 1 compartido) |
| Longitud de contexto | 262.144 tokens (configurado) |
| Tipos de cuantización | oQ6 mixta: base 6 bits afín, 228 módulos protegidos a 6/8 bits, group size 32 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | MLX safetensors (31 shards, 155,78 GB) |

## Arquitectura y entrenamiento

La arquitectura `qwen4_exp` del modelo base es un transformer sparse MoE con 48 capas, hidden size de 2.560, 24 cabezas de atención y solo 2 cabezas KV (GQA extremo). Combina dos mecanismos de atención: Gated DeltaNet (atención lineal con estado recurrente con compuertas) y Qwen Sparse Attention, además de streams residuales con compuertas ensanchadas y embeddings hashed de bigramas y trigramas que aportan 51B parámetros adicionales. El enrutamiento MoE activa 10 de 512 expertos por token más un experto compartido, lo que mantiene el coste de inferencia en el nivel de un modelo de 6B activos pese al tamaño total.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original en la información proporcionada; esos detalles corresponden a la model card upstream de Qwen, no incluida aquí. La conversión MLX sí está documentada: se midió la sensibilidad por capas con un proxy validado de 4 bits y después se recuantizaron los tensores releyendo el checkpoint BF16 oficial, verificando los 3.671 tensores convertidos y los 31 shards. Esta versión base no incluye la cabeza MTP (multi-token prediction) nativa opcional.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): el procesador de visión upstream se conserva intacto.
- Comprensión y generación de código, matemáticas y tareas analíticas propias de un modelo de 6B activos.
- Capacidades multilingües: no disponible el desglose de idiomas en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; depende de la plantilla de chat upstream preservada.
- Modo thinking con etiquetas think: no confirmado en la información disponible para esta conversión.
- Decodificación especulativa vía MTP: la cabeza MTP no está incluida en esta release base; existe una build MTP separada que requiere soporte de runtime `qwen4_exp` con MTP.

## Casos de uso

- Asistente local en Mac de gama alta: un Mac Studio con memoria unificada suficiente puede cargar los 155,78 GB del checkpoint y servir un asistente multimodal privado sin conexión, con ~19,5 tokens/s sostenidos en servidor oMLX.
- Análisis de documentos largos con imágenes: la ventana de 262.144 tokens permite ingerir contratos, informes o expedientes completos junto con capturas y diagramas en una sola pasada.
- Procesamiento por lotes de imágenes y texto: pipelines de extracción de información de capturas de pantalla, formularios escaneados o gráficos combinando el procesador de visión con el LM en MLX-VLM.
- Prototipado de agentes multimodales en local: el contexto largo y el MoE de 6B activos permiten mantener bucles de razonamiento multi-paso con historial extenso sin coste de API.
- Investigación en cuantización: el esquema oQ6 con asignación guiada por sensibilidad y 228 módulos protegidos sirve como referencia reproducible para estudiar el impacto de la precisión mixta en MoE de gran escala.
- Evaluación comparativa de arquitecturas híbridas: Gated DeltaNet más Sparse Attention frente a transformers densos en tareas de contexto largo, ejecutable en hardware de consumo profesional Apple.
- Desarrollo y depuración offline en entornos air-gapped: al no requerir servicios en la nube, encaja en laboratorios con restricciones de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos corresponden al rendimiento de inferencia de esta conversión en un Apple M3 Studio con generación determinista solo texto:

| Ruta de prueba | Resultado |
|---|---:|
| Smoke test MLX copia exacta | 23,1 tokens/s |
| MLX standalone, respuesta explicativa de 142 tokens | 21,1 tokens/s |
| Servidor oMLX, respuesta de 512 tokens en caliente | 19,5 tokens/s |
| Carga inicial del modelo en oMLX | 22,77 s |

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint pesa 155,78 GB (145,08 GiB), por lo que se necesita un Mac con al menos 192 GB de memoria unificada para dejar margen a KV cache y buffers; los 256 GB son el objetivo realista.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra / M3 Studio con 256 GB); no está pensado para GPUs NVIDIA ni CUDA.
- GPU de consumo: no cabe en ningún Mac de 64 GB ni de 128 GB; requiere la colección de 256 GB de TensorFold.
- Despliegue: MLX-VLM (`python -m mlx_vlm.generate`) y servidor oMLX; es imprescindible una build que liste explícitamente soporte para `qwen4_exp`, ya que versiones antiguas de MLX-VLM no cargan el checkpoint.
- Throughput: ~19,5 tokens/s sostenidos en servidor oMLX; la latencia varía con longitud de prompt, estado de caché, muestreo y presión de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-MLX-oQ6 (este) | 177B totales / 6B activos | 262.144 | MLX safetensors 6 bits | Qwen Community 1.0 | Hugging Face, 112 descargas |
| Qwen3.8-Flash-Next (base) | 177B totales / 6B activos | 262.144 | BF16 safetensors | Qwen Community 1.0 | Hugging Face, oficial |
| Alternativas MLX de otros MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de calidad frente a modelos de la misma categoría; la comparación se limita a especificaciones estructurales.

## Limitaciones y advertencias

- Es una conversión de comunidad, no una release oficial de Qwen; los fallos de conversión o de runtime no están cubiertos por el soporte upstream.
- Requiere runtime `qwen4_exp`; versiones antiguas de MLX-VLM fallan al cargar el checkpoint.
- No adjuntar el drafter MTP de Qwen3.8 27B: los tamaños ocultos difieren y es incompatible con Flash Next.
- La cabeza MTP nativa no está incluida en esta build, por lo que no hay decodificación especulativa integrada.
- Licencia Qwen Community License 1.0: revisar las cláusulas de uso comercial y las restricciones de redistribución antes de desplegar en producción; el texto completo está incluido en el repositorio.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para esta cuantización.
- La cuantización a 6 bits puede degradar tareas sensibles (matemáticas de precisión, código de sintaxis estricta) respecto al BF16 original; no se aportan métricas de la pérdida.
- Idiomas soportados y sesgos conocidos: no disponible en la información proporcionada.
- El tamaño de 155,78 GB limita el despliegue a equipos con 256 GB de memoria unificada; no hay ruta práctica para GPUs de consumo.
- Los resultados de velocidad proceden de un único M3 Studio y no son extrapolables a otros equipos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vontra/Qwen3.8-Flash-Next-MLX-oQ6
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Blog de Qwen sobre el modelo: https://qwen.ai/blog?id=qwen3.8-flash-next
- Repositorio MLX-VLM: https://github.com/ml-explore/mlx-vlm
- Perfil del empaquetador TensorFold: https://huggingface.co/TensorFold
- Colección para Macs de 256 GB: https://huggingface.co/collections/TensorFold/mlx-models-for-256gb-macs-6a9ff0ef9fed7c5bdca15e9b
- Licencia Qwen Community 1.0: incluida en el repositorio (LICENSE)
