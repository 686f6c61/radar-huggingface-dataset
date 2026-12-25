# pastashrimps/Hy4.1-flash-MLX-oQ6h-Vision-MTP

## Resumen

Hy4.1-flash-MLX-oQ6h-Vision-MTP es una conversión cuantizada en formato MLX del modelo multimodal Tencent Hy4.1-flash, publicada por el usuario pastashrimps. Se trata de una variante de 220.000 millones de parámetros totales (incluidas las tablas Engram) con 11.300 millones de parámetros activos por token, lo que indica una arquitectura de mezcla de expertos (MoE). El modelo original es un instruct multimodal de Tencent con soporte de visión y una ventana de contexto de hasta 1 millón de tokens.

La relevancia de esta conversión radica en que reduce el tamaño de los pesos de 440,534 GB a 185,050 GB (un 57,99 % menos) mediante cuantización oQ6h con trellis v2, un formato propio de oMLX que almacena códigos trellis en lugar de pesos afines convencionales. Además, conserva el procesador de imagen, los pesos de visión y el borrador especulativo nativo DFly2.1 de cinco capas, lo que permite decodificación especulativa multi-token en hardware Apple Silicon.

No es un checkpoint directamente compatible con mlx-lm ni mlx-vlm: requiere oMLX 0.8.6rc2 o superior con soporte de oQh trellis v2 y el PR #7000 para DFly2.1. La conversión no aplica abliteración, poda ni edición de comportamiento sobre el modelo instruct original de Tencent.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Hunyuan Hy4.1-flash) con decodificador especulativo DFly2.1 |
| Parámetros totales | 220.000 millones (incluidas tablas Engram) |
| Parámetros activos | 11.300 millones por token (texto) |
| Longitud de contexto | Hasta 1 millón de tokens |
| Tipos de cuantización | oQ6h / oQh trellis v2; plan afín por defecto de 6 bits con grupo 64; 415 overrides explícitos (411 a 8 bits y 4 a 6 bits con grupo 32); borrador DFly2.1 en BF16 |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (licencia "other" de Tencent) |
| Formato de pesos | Safetensors MLX (28 shards, 185,050 GB); 3.566 tensores; 96 tensores BF16 del borrador DFly2.1 |

## Arquitectura y entrenamiento

El modelo base es Tencent Hy4.1-flash, un transformer de mezcla de expertos multimodal con 220.000 millones de parámetros totales, de los cuales 11.300 millones se activan por token en la parte de texto. Incluye tablas Engram en el recuento total de parámetros. La variante publicada conserva el procesador de imagen y los pesos de visión del checkpoint original, así como el borrador especulativo nativo DFly2.1 de cinco capas, que permite predicción multi-token (MTP) para acelerar la inferencia.

La conversión se realizó con oMLX 0.8.9 (build 4515) usando oQ6h / oQh trellis versión 2, un formato que aplica transformadas de Hadamard, búsqueda de tiles en GPU y propagación de error entre tiles. La calibración se hizo con el dataset `oqe_code_multilingual` (128 muestras × 512 tokens), reutilizando caché de imatrix con 616 entradas y cobertura completa de los 65.280 expertos (cero expertos con conteo cero). El proceso de cuantización oQh tardó 27.634,1 segundos (aproximadamente 7 horas y 40 minutos) y generó 427.456.512 tiles trellis. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en modo instruct (el modelo base es el instruct de Tencent, sin edición de comportamiento).
- Comprensión de imagen y texto (pipeline image-text-to-text) con procesador de imagen y pesos de visión conservados.
- Razonamiento multi-paso y conversaciones multi-turno gracias a la ventana de contexto de hasta 1 millón de tokens.
- Decodificación especulativa multi-token mediante el borrador DFly2.1 de cinco capas (modo Lightning MTP en oMLX).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de un modelo MoE de 220.000 millones de parámetros: la cuantización oQ6h reduce los pesos a 185 GB, lo que permite cargar el modelo en equipos Mac con memoria unificada muy alta (por ejemplo, Mac Studio con 192 GB o superiores) usando oMLX con soporte de oQh trellis v2.
- Análisis de documentos largos con imágenes: la ventana de hasta 1 millón de tokens y el soporte de visión permiten procesar informes extensos, contratos o expedientes con figuras y tablas en una sola pasada, manteniendo el contexto completo.
- Asistentes conversacionales multi-turno con contexto extenso: el modelo puede mantener hilos largos de conversación sin truncamiento gracias a la ventana de 1M tokens, útil en atención al cliente o soporte técnico especializado.
- Aceleración de la generación mediante decodificación especulativa: activando Lightning MTP con el borrador DFly2.1 (profundidad inicial recomendada de Fixed 4 según el autor del PR #7000), se reduce la latencia por token en comparación con la decodificación autoregresiva estándar.
- Evaluación e investigación de formatos de cuantización trellis: el repositorio documenta métricas de conversión (tiles, overrides, calibración, cobertura de expertos) que sirven como referencia para estudiar el impacto de oQ6h frente a otros esquemas de cuantización.
- Prototipado de pipelines multimodales en local sin depender de APIs externas: al conservar visión y tokenizer completos, permite experimentar con tareas image-text-to-text en entornos con requisitos de privacidad o sin conexión.
- Integración en flujos de trabajo con oMLX: el modelo se instala y verifica mediante el descargador de Hugging Face integrado en oMLX y el manifiesto SHA256SUMS, lo que facilita su despliegue reproducible en estaciones de trabajo Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la inclusión de los componentes de visión y del borrador DFly2.1 no constituye una afirmación de que la comprensión de imágenes o la calidad de las respuestas hayan sido evaluadas. El autor remite a la model card de Tencent para la arquitectura y los resultados de evaluación del modelo original.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos ocupan 185,050 GB en cuantización oQ6h (28 shards), por lo que se necesita memoria unificada o VRAM superior a esa cifra más el overhead de activaciones y contexto.
- GPU recomendadas: el formato oQ6h trellis v2 es específico de oMLX y está orientado a Apple Silicon con memoria unificada; no se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en la información proporcionada.
- Cabe en GPU de consumo: no en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.) dado el tamaño de 185 GB; requiere equipos Apple con memoria unificada muy alta (Mac Studio de 192 GB o superiores).
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior con soporte de oQh trellis v2 y DFly2.1 (PR #7000 o posterior). No es compatible como drop-in con mlx-lm ni mlx-vlm. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El borrador DFly2.1 permite decodificación especulativa multi-token, con profundidad MTP inicial recomendada de Fixed 4 (basada en pruebas Q8 del autor del PR, no en benchmarks de esta build oQ6h).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-MLX-oQ6h-Vision-MTP (esta ficha) | 220B totales / 11,3B activos | Hasta 1M tokens | oQ6h trellis v2, 185,050 GB, MLX | tencent-hy-license | Hugging Face, requiere oMLX |
| tencent/Hy4.1-flash (original) | 220B totales / 11,3B activos | Hasta 1M tokens | BF16, 440,534 GB, 132 shards | tencent-hy-license | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada en la información proporcionada es frente al checkpoint original de Tencent: la conversión reduce los pesos un 57,99 % (de 440,534 GB a 185,050 GB) y pasa de 132 a 28 shards, manteniendo visión y añadiendo el borrador DFly2.1 en BF16. No se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La cuantización cambia la representación de almacenamiento y puede alterar las predicciones; no es una conversión sin pérdidas.
- El checkpoint no es compatible con mlx-lm ni mlx-vlm estándar: requiere oMLX con oQh trellis v2 y DFly2.1 (PR #7000). La build 0.8.9 sin modificar rechazó 17 parámetros de DFly2.1 en la primera prueba de carga.
- No se han publicado benchmarks de calidad ni de comprensión de imágenes para esta build oQ6h; la profundidad MTP recomendada (Fixed 4) proviene de pruebas Q8, no de esta cuantización.
- La licencia tencent-hy-license es una licencia "other" de Tencent; deben revisarse sus restricciones para uso comercial antes de desplegar en producción.
- Idiomas soportados no disponibles: no se puede confirmar la cobertura multilingüe del modelo.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria extensa.
- El recuento de parámetros no está verificado según la propia metadata de Hugging Face; el tamaño de pesos y los requisitos de memoria deben tomarse de los datos de shards documentados (185,050 GB), no de inferencias sobre el número de parámetros.
- El tamaño de 185 GB de pesos limita el despliegue a equipos con memoria unificada muy alta; no es viable en GPUs de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pastashrimps/Hy4.1-flash-MLX-oQ6h-Vision-MTP
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Revisión fijada del modelo base: https://huggingface.co/tencent/Hy4.1-flash/tree/0db369642c550cab91645d0c4a6bc1739da2ac0c
- Guía de cuantización oQ de oMLX: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Release de oMLX 0.8.6rc2 (oQh trellis v2): https://github.com/jundot/omlx/releases/tag/v0.8.6rc2
- PR #7000 de oMLX (soporte DFly2.1): https://github.com/jundot/omlx/pull/7000
- Licencia: https://huggingface.co/pastashrimps/Hy4.1-flash-MLX-oQ6h-Vision-MTP/blob/main/LICENSE
- Aviso legal: https://huggingface.co/pastashrimps/Hy4.1-flash-MLX-oQ6h-Vision-MTP/blob/main/NOTICE
- Checksums: https://huggingface.co/pastashrimps/Hy4.1-flash-MLX-oQ6h-Vision-MTP/blob/main/SHA256SUMS
