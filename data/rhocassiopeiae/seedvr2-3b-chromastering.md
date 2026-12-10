# RhoCassiopeiae/SeedVR2-3B-Chromastering

## Resumen

SeedVR2-3B-Chromastering es una conversión independiente a formato GGUF del modelo ByteDance-Seed/SeedVR2-3B, un transformer de difusión disenado para restauración y superresolución generativa de vídeo. Lo publica el usuario RhoCassiopeiae como pesos preparados específicamente para Sydral, el motor de restauración de vídeo integrado en la aplicación Chromastering. No se ha reentrenado ni modificado la arquitectura original: se trata únicamente de una cuantización de los pesos.

El modelo base emplea una arquitectura NaDiT (Native Resolution Diffusion Transformer) de aproximadamente 3.390 millones de parámetros, orientada a procesar vídeo a resolución nativa sin reescalado forzado. Esta ficha cubre la variante de 3B; el ecosistema Chromastering distribuye además variantes de 7B y 7B Sharp que comparten el mismo VAE.

La relevancia de esta publicación radica en que ofrece los pesos en tres precisiones (Q6_K, Q8_0 y F16) con tamanos de 2,86 GB, 3,62 GB y 6,79 GB respectivamente, lo que facilita su despliegue en hardware de consumo. El VAE se distribuye por separado en F16 GGUF (501 MB) y es común a todas las variantes SeedVR2 de Chromastering.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NaDiT (Native Resolution Diffusion Transformer), transformer de difusión |
| Parametros totales | 3.392.101.088 (~3,39 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | Q6_K (2,86 GB), Q8_0 (3,62 GB), F16 (6,79 GB) |
| Idiomas soportados | no disponible (no aplica, modelo de vídeo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Componente adicional | VAE F16 GGUF separado (501 MB) |
| Tamano del repo | 13,8 GB |
| Pipeline | video-to-video |

## Arquitectura y entrenamiento

El modelo base SeedVR2-3B es un transformer de difusión de resolución nativa (NaDiT) desarrollado por ByteDance Seed para restauración generativa de vídeo y superresolución. La arquitectura procesa fotogramas de vídeo en el espacio latente mediante un VAE dedicado, aplicando un proceso de difusión para reconstruir detalle y eliminar artefactos de compresión. El paper asociado es arXiv:2506.05301.

Esta publicación concreta no incluye reentrenamiento, fine-tuning ni modificación arquitectónica alguna: es una conversión de los pesos originales a GGUF en tres precisiones. Por tanto, los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) corresponden al modelo base de ByteDance y no se detallan en la información proporcionada. La innovación destacable es el propio enfoque NaDiT de resolución nativa, que evita el reescalado previo del material de entrada.

## Capacidades

- Restauración generativa de vídeo: reconstrucción de detalle y eliminación de artefactos de compresión.
- Superresolución de vídeo (upscaling) a resolución nativa sin reescalado forzado.
- Procesamiento video-to-video en el espacio latente mediante VAE dedicado.
- Tres niveles de precisión para ajustar el equilibrio entre calidad numérica, tamano y memoria.
- Integración con el motor Sydral de la aplicación Chromastering.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Restauración de archivo audiovisual: recuperar metraje antiguo o degradado eliminando artefactos de compresión y reconstruyendo detalle, aprovechando el enfoque de resolución nativa del NaDiT.
- Remasterización de contenido para streaming: mejorar material de baja calidad antes de su publicación, con la variante F16 para máxima fidelidad.
- Superresolución en pipelines de postproducción: integrar el modelo como etapa de upscaling dentro de flujos de trabajo de edición de vídeo.
- Despliegue en hardware de consumo: usar la variante Q6_K (2,86 GB) en equipos con VRAM limitada para restauración de vídeo a menor escala.
- Evaluación de calidad perceptual: combinarlo con las herramientas de análisis de Chromastering para medir la mejora objetiva tras la restauración.
- Procesamiento por lotes de bibliotecas de vídeo: restaurar colecciones completas usando Q8_0 como compromiso entre calidad y velocidad.
- Investigación en restauración generativa: servir como referencia cuantizada reproducible del SeedVR2-3B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB con Q6_K, 4 GB con Q8_0 y 7-8 GB con F16, sumando el VAE F16 (501 MB) y los buffers de activación.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, incluso las variantes Q6_K y Q8_0 en tarjetas de 8 GB o más.
- Opciones de despliegue: el autor indica que los pesos están preparados para el motor Sydral dentro de Chromastering; no se documentan otros runners (llama.cpp, vLLM, etc.) para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| SeedVR2-3B-Chromastering (esta ficha) | ~3,39 B | GGUF (Q6_K, Q8_0, F16) | Apache 2.0 | Cuantización comunitaria para Sydral/Chromastering |
| ByteDance-Seed/SeedVR2-3B | ~3,39 B | safetensors (original) | Apache 2.0 | Modelo base original, sin cuantizar |
| SeedVR2-7B (Chromastering) | ~7 B | GGUF | Apache 2.0 | Variante mayor, comparte VAE con esta |
| SeedVR2-7B Sharp (Chromastering) | ~7 B | GGUF | Apache 2.0 | Variante orientada a nitidez, comparte VAE |

## Limitaciones y advertencias

- Es una cuantización: las variantes Q6_K y Q8_0 pueden introducir pérdida de fidelidad numérica frente al F16 y al modelo original.
- No se ha reentrenado ni ajustado; hereda cualquier sesgo o limitación del SeedVR2-3B de ByteDance.
- Riesgo de artefactos generados o detalle inventado en la restauración, inherente a los modelos de difusión.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y del VAE.
- Depende de un VAE separado que debe descargarse aparte; no funciona solo con los pesos NaDiT.
- No es un modelo de texto ni multimodal en el sentido lingüístico: no admite prompts de lenguaje natural ni tool calling.
- El ecosistema de despliegue documentado se limita a Sydral/Chromastering; no hay garantías de compatibilidad con otros runners GGUF.
- Modelo con pocas descargas (673) y sin likes; soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/RhoCassiopeiae/SeedVR2-3B-Chromastering
- Modelo base: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Aplicación Chromastering: https://www.chromastering.app
- Paper (arXiv:2506.05301): https://arxiv.org/abs/2506.05301
- Pesos Q6_K: https://huggingface.co/RhoCassiopeiae/SeedVR2-3B-Chromastering/resolve/main/seedvr2_3b_q6_K.gguf
- Pesos Q8_0: https://huggingface.co/RhoCassiopeiae/SeedVR2-3B-Chromastering/resolve/main/seedvr2_3b_q8_0.gguf
- Pesos F16: https://huggingface.co/RhoCassiopeiae/SeedVR2-3B-Chromastering/resolve/main/seedvr2_3b_f16.gguf
- VAE F16: https://huggingface.co/RhoCassiopeiae/SeedVR2-3B-Chromastering/resolve/main/seedvr2_3b_vae_f16.gguf
