# studio-rizi/NemoChonk-Nano-95B-A7B-Uncensored-MLX-Near45

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MLX-Near45 es una conversión cuantizada en formato MLX affine del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, publicada por el usuario studio-rizi. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Mistral 5 y nomenclatura MoE (95B totales, 7B activos segun el nombre), pensado para ejecutarse en Apple Silicon mediante la librería mlx-vlm. No incluye fine-tuning adicional: es una cuantización del checkpoint base en la revisión ebe02149e9b716be26b00563031bbeed35c69ba2.

La relevancia de esta ficha radica en que documenta una receta de cuantización mixta (3, 4 y 8 bits según el módulo) que comprime el modelo a 45,125 GB decimales en 86 ficheros safetensors, manteniendo visión y proyector en precisión original. El autor valida la carga y una generación corta de texto e imagen emparejada en un M1 Max de 64 GB, con 8,70–9,14 tokens/s de decodificación y 45,84 GB de asignación máxima de MLX. No es una receta oficial oQ2.7e ni una versión con MTP.

Es importante señalar que el modelo está marcado como "Uncensored" por su upstream, que la licencia es la Mistral 5 Ecosystem Open-Weight License (no MIT) y que el autor advierte explícitamente de que la evaluación realizada es un smoke test de ejecución y condicionamiento visual, no una comparativa de calidad ni de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 (transformer multimodal, MoE segun nomenclatura A7B) |
| Parametros totales | 95B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 7B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine mixta: expertos enrutados 3 bit (grupo 128); embeddings y FFN compartida 4 bit (grupo 64); output head, FFN densa y QKV fusionado GDP 8 bit (grupo 128); visión/proyector, atención dispersa, router, controles recurrentes, convolución y normalizaciones en precisión original |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (atribución 2026 – Mistral) |
| Formato de pesos | safetensors (MLX affine), 86 ficheros, 45.124.871.163 bytes totales |

## Arquitectura y entrenamiento

El modelo base es un Mistral 5 multimodal de tipo image-text-to-text con nomenclatura MoE (95B totales, 7B activos). Esta versión concreta no ha recibido entrenamiento adicional: es una conversión de pesos del checkpoint upstream en la revisión ebe02149e9b716be26b00563031bbeed35c69ba2, con conversión nativa de layout para visión y proyector, que conservan la precisión de origen. No incluye MTP (multi-token prediction) y no sigue la receta oficial oQ2.7e.

La innovación técnica principal de esta publicación es la política de cuantización diferenciada por módulo: los expertos enrutados se comprimen a 3 bits con grupo 128, los embeddings y la FFN compartida a 4 bits con grupo 64, y el output head, la FFN densa y el QKV fusionado GDP a 8 bits con grupo 128, mientras que los componentes sensibles (visión, proyector, router, atención dispersa, controles recurrentes, convoluciones y normalizaciones) permanecen en precisión original. El resultado son 45.124.871.163 bytes (45,125 GB decimales), de los cuales 45.124.665.790 bytes son payload de tensores. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo multimodal image-text-to-text.
- Procesamiento de imágenes: el pipeline declarado es image-text-to-text y el autor valida condicionamiento visual con un par de imágenes que difieren solo en el color de un cuadrado, obteniendo las respuestas "Red" y "Blue" respectivamente.
- Aritmética básica: el autor reporta que un caso aritmético produjo la respuesta final 12.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas figura como no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: cargar el modelo con mlx-vlm sobre un M1 Max de 64 GB o superior usando mlx_vlm.load(path, lazy=True, strict=True, trust_remote_code=False) y generar con mlx_vlm.generate tras formatear el prompt con apply_chat_template y el número de imágenes. Es adecuado porque la cuantización mixta reduce el peso a 45,125 GB y el autor ha validado la carga estricta en ese hardware.
- Clasificación visual simple con condicionamiento por color o forma: el caso validado de dos imágenes con un cuadrado de distinto color demuestra que el modelo distingue atributos visuales elementales; sirve para prototipos de etiquetado visual de baja complejidad.
- Asistente multimodal de escritorio en macOS: al ejecutarse nativamente con MLX 0.32.5 y mlx-vlm, puede integrarse en aplicaciones locales que combinen texto e imagen sin depender de la nube, siempre que se acepte el rendimiento de 8,70–9,14 tokens/s.
- Experimentación con cuantización mixta: la receta por módulo (3/4/8 bits más precisión original en componentes sensibles) sirve como referencia para investigadores que quieran reproducir o comparar políticas de compresión en modelos MoE multimodales.
- Evaluación de modelos "uncensored" en entornos controlados: al derivar de un upstream sin censura, puede emplearse en estudios sobre comportamiento de modelos sin filtros, con las advertencias de seguridad y licencia correspondientes.
- Prototipado de pipelines image-text-to-text con MLX-VLM: útil para desarrolladores que necesiten validar integraciones con la API de mlx-vlm (load, apply_chat_template, generate) antes de pasar a modelos de mayor calidad o a recetas oficiales.
- Pruebas de aritmética y razonamiento corto en local: el caso aritmético validado (respuesta 12) permite usar el modelo como banco de pruebas de prompts numéricos en un entorno de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la evaluación realizada es un smoke test de ejecución y condicionamiento visual, no una comparativa de OCR, contexto largo, paridad de calidad ni benchmarks.

| Metrica | Valor reportado |
|---|---|
| Decodificacion (M1 Max 64 GB, ejecucion corta) | 8,70–9,14 tokens/s |
| Asignacion maxima de MLX | 45,84 GB |
| Carga estricta nativa | Correcta con mlx_vlm.load(path, lazy=True, strict=True, trust_remote_code=False) |
| Caso aritmetico | Respuesta final 12 |
| Par de imagenes con cuadrado de distinto color | "Red" y "Blue" respectivamente |

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa 45,125 GB decimales en safetensors; el autor reporta una asignación máxima de MLX de 45,84 GB durante la generación corta, por lo que se necesita un equipo con al menos 64 GB de memoria unificada para margen operativo.
- GPU recomendadas: Apple Silicon con MLX 0.32.5; el autor valida en un M1 Max de 64 GB. No hay datos para GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es MLX affine, no compatible directamente con CUDA.
- Cabe en GPU consumer: en Apple Silicon de 64 GB o más sí; en GPUs consumer NVIDIA no está soportado por el formato MLX.
- Opciones de despliegue: mlx-vlm con un checkout parcheado (PR #3013 en el commit 9f940f1206be45051044b75d2b27f6a42832ae7d más el diff del PR #3020 en el commit 81f909a000cbd00e9767c431829317c7045a6a00) y MLX 0.32.5. Las releases públicas sin parchear no están verificadas. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,70–9,14 tokens/s de decodificación en M1 Max de 64 GB durante una ejecución corta; no se reportan métricas de prefill ni de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-MLX-Near45 (esta ficha) | 95B totales / 7B activos (sin verificar) | no disponible | 8,70–9,14 tok/s en M1 Max 64 GB (smoke test) | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (upstream) | 95B totales / 7B activos (sin verificar) | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face, checkpoint base |
| Mistral 5 (modelo oficial de referencia) | no disponible | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | no disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo deriva de un upstream marcado como "Uncensored", lo que implica ausencia de filtros de seguridad; no es adecuado para producción orientada al público sin capas de moderación adicionales.
- Riesgo de alucinación: no evaluado; el autor no reporta métricas de fidelidad ni de calidad.
- La evaluación realizada es un smoke test de ejecución y condicionamiento visual con dos casos puntuales (aritmética y par de imágenes); no hay evidencia de paridad de calidad con el modelo base ni de rendimiento en OCR o contexto largo.
- Longitud de contexto e idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- Requiere un entorno Python parcheado con dos PRs concretos de mlx-vlm (PR #3013 y PR #3020) y MLX 0.32.5; las releases públicas sin parchear no están verificadas, lo que complica la reproducibilidad en producción.
- La licencia Mistral 5 Ecosystem Open-Weight License no es MIT; incluye condiciones de atribución (2026 – Mistral) y restricciones comerciales que deben revisarse en LICENSE.md antes de cualquier uso comercial.
- El formato es MLX affine, exclusivo de Apple Silicon; no hay pesos GGUF ni safetensors estándar para GPUs NVIDIA en esta publicación.
- El recuento de parámetros (95B totales, 7B activos) procede del nombre del modelo y está marcado como no verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El modelo base está fijado a una revisión concreta (ebe02149e9b716be26b00563031bbeed35c69ba2); cambios en el upstream no se reflejan automáticamente.
- No incluye MTP ni sigue la receta oficial oQ2.7e, por lo que el rendimiento puede diferir de otras cuantizaciones del mismo modelo.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/studio-rizi/NemoChonk-Nano-95B-A7B-Uncensored-MLX-Near45
- Modelo base en Hugging Face: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Revisión concreta del modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/tree/ebe02149e9b716be26b00563031bbeed35c69ba2
- PR de mlx-vlm con soporte nativo de Mistral 5 (#3013): https://github.com/Neywa-Labs/mlx-vlm/pull/3013
- PR de mlx-vlm con override por módulo (#3020): https://github.com/Neywa-Labs/mlx-vlm/pull/3020
- Licencia (LICENSE.md en el repo): https://huggingface.co/studio-rizi/NemoChonk-Nano-95B-A7B-Uncensored-MLX-Near45/blob/main/LICENSE.md
