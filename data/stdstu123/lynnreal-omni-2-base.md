# stdstu123/LynnReal-Omni-2-base

## Resumen

LynnReal-Omni-2-base es un modelo de difusión de vídeo audiovisual desarrollado por el usuario stdstu123 (organización LynnReal-AI) y construido sobre la arquitectura MiniMax H3. Se trata de un diffusion transformer (DiT) nativo que unifica en un único conjunto de pesos la generación texto-a-audiovisual, el acondicionamiento multimodal (múltiples imágenes, vídeos y referencias de audio o voz), el control de pose corporal y de manos, el renderizado 3D de malla sin textura (white-box), la edición de vídeo por instrucciones, la restauración (superresolución, denoising y deblurring) y la generación en streaming bidireccional.

El modelo cuenta con 33.122.992.896 parámetros (aproximadamente 33,1 mil millones) almacenados en BF16, con un repositorio de 144 GB. Trabaja sobre un lienzo nativo de 1344×768 a 24 fps con audio estéreo, y puede alcanzar 1920×1080 mediante un bundle hermano de regeneración. Su ventana de streaming mantiene 136 fotogramas con un solapamiento de 34, lo que permite generar clips largos manteniendo la coherencia entre fragmentos.

Es relevante porque concentra en un solo modelo tareas que habitualmente requieren pipelines separados (generación, edición, restauración y control de movimiento), y porque está diseñado para producción cinematográfica a 1080p y para interacción con mundos. La versión base se muestrea con 30 pasos del denoiser en BF16 y sirve de tronco para adaptadores de destilación de 8 pasos, variantes cuantizadas W8A8 y el bundle de regeneración a 1080p.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) audiovisual nativo sobre arquitectura MiniMax H3 |
| Parámetros totales | 33.122.992.896 (33,1 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de streaming de 136 fotogramas con solapamiento de 34) |
| Tipos de cuantización | BF16 (esta versión base); W8A8 en la variante flash |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

LynnReal-Omni-2-base es un diffusion transformer audiovisual que genera vídeo y banda sonora estéreo en la misma pasada de muestreo. La arquitectura se apoya en MiniMax H3 e incorpora un condicionador Qwen, según se menciona en la model card. Un único conjunto de pesos cubre todas las tareas mediante el mismo sampler, seleccionando la tarea a través de nombres de tarea específicos (`t2v`, `ti2v`, `ref2v`, `audio-ref`, `body-pose`, `hand-pose`, `white-without-image`, `white-with-image`, `image-edit`, `video-edit`, `stream`).

El modelo se distribuye en BF16 y se muestrea con 30 pasos del denoiser. La familia incluye un adaptador de destilación LoRA de 8 pasos, una variante flash en W8A8 a 30 pasos, una variante flash con destilación a 3 pasos y un bundle de regeneración a 1080p que realiza una pasada de reconstrucción más tres pasos de regeneración. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La generación en streaming mantiene latentes y audio entre fragmentos solapados, lo que constituye una innovación técnica destacable para vídeo largo.

## Capacidades

- Generación texto-a-audiovisual: produce vídeo y pista de audio estéreo en una sola pasada de muestreo.
- Condicionamiento por primer fotograma o por pareja de primer y último fotograma (`ti2v`).
- Multi-referencia: mezcla varias imágenes de apariencia, vídeos de referencia y referencias de audio en un mismo prompt.
- Referencia de voz o audio: toma la voz o el paisaje sonoro de un clip de referencia.
- Control de pose corporal: dirige el movimiento a partir de una secuencia de pose, opcionalmente con imagen de apariencia.
- Control de pose de manos: dirige interacciones finas a partir de una secuencia de pose de manos.
- Control 3D white-box: convierte el render de una malla sin textura en una toma sombreada y texturizada conservando geometría, cámara y movimiento.
- Edición de vídeo e imagen guiada por instrucciones sobre metraje existente.
- Restauración nativa: superresolución, denoising y deblurring con los mismos pesos.
- Streaming bidireccional: continúa un clip fragmento a fragmento, una pasada de muestreo por fragmento, transportando latentes y audio entre solapamientos.
- Salida a 1080p (1920×1080) mediante el bundle de regeneración.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (la model card menciona un Director LLM en el paper, pero no se detalla su integración en este bundle).

## Casos de uso

- Producción cinematográfica a 1080p: el modelo genera tomas audiovisuales nativas a 1344×768 y 24 fps, y mediante el bundle de regeneración entrega 1920×1080, lo que permite integrarlo en flujos de previsualización y posproducción de planos.
- Generación de vídeo con sonido sincronizado: al producir vídeo y audio estéreo en la misma pasada, resulta adecuado para crear clips promocionales o secuencias narrativas con banda sonora coherente sin pipelines separados.
- Control de movimiento por pose: con secuencias de pose corporal o de manos se pueden dirigir animaciones o doblajes de personajes manteniendo la apariencia de una imagen de referencia, útil en animación y efectos visuales.
- Renderizado 3D white-box: a partir de un render de malla sin textura, el modelo genera una toma sombreada y texturizada conservando geometría, cámara y movimiento, lo que sirve para previsualización de assets 3D y sustitución de materiales.
- Edición y restauración de metraje: la edición guiada por instrucciones y las capacidades de superresolución, denoising y deblurring permiten reparar y actualizar material de archivo o footage de baja calidad con los mismos pesos.
- Vídeo largo en streaming: la ventana de 136 fotogramas con solapamiento de 34 permite generar clips extensos manteniendo la coherencia entre fragmentos, adecuado para secuencias continuas o retransmisiones generadas.
- Publicidad y contenido multi-referencia: la mezcla de imágenes de apariencia, vídeos y referencias de audio en un solo prompt facilita crear piezas donde varios elementos visuales y sonoros deben convivir de forma consistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 33,1 mil millones de parámetros en BF16, los pesos ocupan aproximadamente 66 GB, a los que hay que sumar latentes, condicionador y kernels, por lo que se requiere una GPU de gran capacidad.
- GPU recomendadas: la model card exige una única GPU de clase Hopper (H100 o H200).
- Cabe en GPU de consumo: no disponible; por el tamaño en BF16 y los requisitos declarados, no se indica compatibilidad con GPU de consumo.
- Opciones de despliegue: la inferencia se realiza con el repositorio LynnReal-AI/LynnReal, con PyTorch compilado para CUDA 12.6 y FlashAttention 3; la librería declarada es diffusers.
- Latencia y throughput estimados: no disponibles; la versión base emplea 30 pasos del denoiser, frente a los 8 pasos de la variante destilada y los 3 pasos de la variante flash destilada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; al ser un modelo generativo de vídeo, existe riesgo de artefactos y de inconsistencias visuales o sonoras, aunque no se documenta de forma específica.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; la ventana de streaming está limitada a 136 fotogramas con solapamiento de 34.
- Restricciones de licencia: se distribuye bajo la MiniMax H3 Community License Agreement; los pesos H3, el condicionador Qwen, Diffusers y los kernels incluidos conservan sus licencias y avisos originales, por lo que debe revisarse el uso comercial antes de desplegarlo en producción.
- Requisitos de hardware estrictos: exige una GPU Hopper (H100/H200), BF16, CUDA 12.6 y FlashAttention 3, lo que limita su despliegue a infraestructura de gama alta.
- Dependencia de bundles: la salida a 1080p requiere el bundle hermano de regeneración, y las variantes rápidas requieren adaptadores de destilación o cuantización W8A8.
- Madurez: el repositorio tiene pocas descargas y likes, y la información pública sobre entrenamiento y evaluación es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdstu123/LynnReal-Omni-2-base
- Paper: https://huggingface.co/papers/2612.11071
- Repositorio de inferencia: https://github.com/LynnReal-AI/LynnReal
