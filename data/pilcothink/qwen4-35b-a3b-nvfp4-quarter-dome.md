# Pilcothink/Qwen4-35B-A3B-NVFP4-Quarter-dome

## Resumen

Qwen4-35B-A3B-NVFP4-Quarter-dome es un checkpoint cuantizado en precisión mixta NVFP4 del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario Pilcothink. Se trata de una variante de cuantización orientada al despliegue en hardware NVIDIA DGX Spark, que combina expertos enrutados en W4A4 NVFP4 con una cabeza de lenguaje objetivo en W4A16 y una tabla de embeddings N-gram que se mantiene en BF16. El resultado es un artefacto pensado para servir el modelo con vLLM y decodificación especulativa mediante un drafter separado DFlash2.

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros nominales y 3B activos por token, según la nomenclatura A3B. Sin embargo, el recuento real de parámetros del safetensors asciende a 56.823.261.843, una diferencia que se explica por la inclusión de la tabla de embeddings N-gram en BF16 (40,96 GB) y otros componentes auxiliares. La ventana de contexto, los idiomas soportados y los detalles de entrenamiento del modelo base no están disponibles en la información proporcionada.

La relevancia de este checkpoint es fundamentalmente práctica: reduce el peso de los expertos a 22,49 GB (excluyendo la tabla N-gram) para hacer viable la inferencia de un MoE de gran tamaño en una única DGX Spark, con soporte para caché KV en NVFP4 y decodificación especulativa. Es un artefacto de despliegue, no un modelo nuevo, y su evaluación de rendimiento está pendiente según la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, según tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (recuento real del safetensors) |
| Parametros activos | 3B nominales según nomenclatura A3B (no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados; NVFP4 W4A16 en cabeza LM; BF16 en embeddings N-gram; caché KV en NVFP4 y caché de índice en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors compatible con ModelOpt; 63,45 GB totales (22,49 GB sin tabla N-gram) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros nominales y 3B activos, según la convención de nombres. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La arquitectura concreta de atención, el esquema de enrutamiento y la ventana de contexto del modelo original no están disponibles en la documentación consultada.

La innovación técnica de este checkpoint reside en la cuantización post-entrenamiento (PTQ) realizada con el exportador propio de Pilcothink sobre PyTorch, que produce pesos compatibles con ModelOpt. Los expertos enrutados se cuantizan a W4A4 NVFP4, mientras que la cabeza LM usa W4A16 NVFP4 con selección de escala ponderada por la entrada. La tabla de embeddings N-gram se conserva en BF16 por sensibilidad a la precisión. El despliegue previsto emplea B12X QSA con caché KV en NVFP4 y caché de índice en FP8, junto con un drafter DFlash2 separado que usa atención FlashInfer y su propia caché KV en BF16, permitiendo entre uno y siete tokens borrador por paso (el ejemplo de la guía usa cuatro).

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan capacidades específicas en la información disponible.
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de entrada.
- Decodificación especulativa: integración con el drafter DFlash2 para acelerar la generación mediante tokens borrador verificados por la cabeza W4A16.
- Tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- Despliegue en DGX Spark: el checkpoint está diseñado específicamente para ejecutarse en una única NVIDIA DGX Spark, con pesos de expertos de 22,49 GB que caben en la memoria del dispositivo. Es el escenario principal para el que se publicó.
- Inferencia multimodal en local: al declarar pipeline `image-text-to-text`, puede emplearse para tareas de descripción de imágenes, respuesta a preguntas visuales y extracción de información de documentos, siempre que se valide el comportamiento real del modelo base.
- Servicio con vLLM: la etiqueta `vllm` y el formato ModelOpt permiten integrarlo en un servidor vLLM para exposición de API compatible con endpoints, útil en prototipos y entornos de investigación.
- Aceleración de latencia con decodificación especulativa: el drafter DFlash2 con uno a siete tokens borrador por paso permite reducir la latencia en cargas interactivas donde el tiempo por token es crítico.
- Evaluación de cuantización NVFP4: sirve como referencia para estudiar la pérdida de calidad de W4A4 en expertos frente a BF16, comparando con el checkpoint NVFP4 Spark del mismo autor.
- Investigación en eficiencia de memoria: la combinación de caché KV NVFP4, caché de índice FP8 y tabla N-gram BF16 es un caso de estudio para técnicas de gestión de memoria en MoE de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de Quarter-dome están pendientes y remite a la evaluación del checkpoint anterior NVFP4 Spark, cuyos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos sin la tabla N-gram ocupan 22,49 GB (20,94 GiB); el payload completo de safetensors es de 63,45 GB (59,09 GiB), incluyendo 40,96 GB (38,15 GiB) de tabla N-gram en BF16. La memoria total necesaria depende de si la tabla se carga completa en memoria.
- GPU recomendadas: NVIDIA DGX Spark es el objetivo declarado. No se especifican otras GPU compatibles con NVFP4 en la información disponible.
- Cabe en GPU de consumo: no disponible. NVFP4 requiere soporte de hardware específico y no se confirma compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: vLLM (etiqueta declarada), transformers (librería declarada) y el stack B12X QSA con FlashInfer para el drafter. Las instrucciones de servicio están anunciadas como "coming soon" en la model card.
- Latencia y throughput estimados: no disponible. La decodificación especulativa con DFlash2 admite de uno a siete tokens borrador por paso, lo que en principio reduce el número de pasos de verificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Quarter-dome | 56,8B reales (35B/3B nominales) | no disponible | NVFP4 mixta + BF16 N-gram | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B/3B nominales | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Pilcothink/Qwen4-35B-A3B-NVFP4-spark | no disponible | no disponible | NVFP4 | Apache 2.0 | Hugging Face, con evaluación publicada |

## Limitaciones y advertencias

- Evaluación pendiente: la model card declara que los benchmarks de Quarter-dome están por publicar, por lo que no hay evidencia de la degradación de calidad introducida por la cuantización W4A4 en los expertos.
- Instrucciones de servicio incompletas: la sección de uso indica "coming soon", de modo que el despliegue requiere trabajo de integración propio.
- Dependencia de hardware específico: NVFP4 y el stack B12X están orientados a DGX Spark; la portabilidad a otras GPU no está documentada.
- Tamaño real superior al nominal: el safetensors contiene 56,8B parámetros por la tabla N-gram en BF16, lo que puede desbordar estimaciones de memoria basadas en los 35B nominales.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; deben evaluarse sobre el modelo base.
- Idiomas y contexto: sin datos publicados, no se puede garantizar comportamiento multilingüe ni ventanas largas.
- Madurez del artefacto: 0 descargas y 0 likes en el momento de la consulta, con creación y actualización el mismo día; es un checkpoint reciente y sin validación comunitaria.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse que las dependencias del stack de despliegue (B12X, FlashInfer, DFlash2) tengan licencias compatibles.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-NVFP4-Quarter-dome
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de partida NVFP4 Spark: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-NVFP4-spark
- Drafter DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Kernels B12X: https://github.com/local-inference-lab/b12x
- PyTorch: https://github.com/pytorch/pytorch
