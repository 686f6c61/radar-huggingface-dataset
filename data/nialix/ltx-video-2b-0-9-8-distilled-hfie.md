# Nialix/LTX-Video-2b-0-9-8-distilled-HFIE

## Resumen

LTX-Video 2B 0.9.8 Distilled HFIE es una adaptación del modelo de generación de video LTX-Video 2B 0.9.8 destilado, desarrollado originalmente por Lightricks, modificada por Nialix para desplegarse en endpoints de Hugging Face. El modelo se usa en producción en la plataforma AiTube2 y admite tanto generación de texto a video como de imagen a video mediante una variable de entorno.

El modelo base es un transformer de difusión de 1.923 millones de parámetros (1.9B), destilado del modelo mayor ltxv-13b-0.9.8-dev, lo que permite generar video más rápido que en tiempo real a resoluciones moderadas. La versión destilada está pensada para ejecutarse en GPUs de consumo con 12 GB de VRAM o más, aunque el autor recomienda al menos una Nvidia L40S para el despliegue en producción.

La relevancia actual de este modelo radica en su capacidad para generar clips de video de alta calidad con solo 8 pasos de inferencia, lo que lo convierte en una opción práctica para aplicaciones de generación de video en tiempo real o cuasi real. Su compatibilidad con la librería diffusers y su formato safetensors facilitan su integración en pipelines existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión latente (LTX-Video, variante 2B destilada) |
| Parámetros totales | 1.923.385.472 (1.9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 disponible en variante de deAPI-ai; el repo principal usa safetensors FP16/BF16 |
| Idiomas soportados | No disponible (probablemente inglés, dado el origen del modelo base) |
| Licencia | LTXV Open Weights License 2.0 (modelo original de Lightricks); la del repo de Nialix no está especificada |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LTX-Video es un modelo de difusión latente que opera sobre un espacio latente de video comprimido. La variante 2B destilada se obtiene del modelo base 13B (ltxv-13b-0.9.8-dev) mediante destilación, lo que reduce el número de pasos de inferencia necesarios de decenas a solo 8, manteniendo una calidad visual aceptable. El modelo usa un pipeline de difusión con guía libre (guidance_scale = 1.0) y soporta generación multiescala junto con el modelo 13B original.

Los detalles exactos del entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La destilación se realizó sobre el modelo base 13B, y el resultado es un modelo de 1.9B parámetros que puede ejecutarse en hardware de consumo. El modelo requiere que el número de fotogramas sea divisible por 8 más un fotograma adicional (formato típico de LTX-Video).

## Capacidades

- Generación de video de texto a video (text-to-video) y de imagen a video (image-to-video) mediante la variable de entorno `SUPPORT_INPUT_IMAGE_PROMPT`.
- Generación de clips de hasta 168 fotogramas (se recomienda no superar esa cifra para evitar glitches).
- Soporte de resolución cinematográfica (768x480) y vertical (480x768), ambas divisibles por 32.
- Control de velocidad de fotogramas (fps) entre 24 y 60, con opción de duplicar fotogramas para efectos de cámara lenta o look de videojuego.
- Upscaling integrado con Real-ESRGAN (opcional, mediante el parámetro `super_resolution`).
- Integración con librería diffusers de Hugging Face, lo que permite usarlo con el pipeline `LTXPipeline`.
- Compatible con endpoints de Hugging Face para despliegue en producción.

## Casos de uso

- **Generación de video para redes sociales**: el modelo puede crear clips verticales de 480x768 a 60 fps, ideales para TikTok, Reels o Shorts, con una calidad visual aceptable y velocidad de generación en tiempo real.
- **Producción de contenido cinematográfico de bajo presupuesto:** con resolución 768x480 y fps de 24-30, se pueden generar tomas de ambiente o metraje de relleno para cortometrajes, documentales o vídeos corporativos.
- **Atención al cliente con vídeo generado:** integrado en un endpoint, puede producir respuestas en vídeo para tutoriales personalizados o demostraciones de productos en plataformas de soporte.
- **Creación de animaciones para presentaciones:** permite generar clips de 5-6 segundos (129 fotogramas a 24 fps) para diapositivas, pitch decks o materiales de formación.
- **Generación de metraje de archivo sintético:** para producción audiovisual, se pueden crear clips de naturaleza, ciudades o escenas abstractas sin necesidad de rodaje, con control de resolución y fps.
- **Prototipado rápido de conceptos visuales:** los equipos de dirección de arte pueden usar el modo de 8 pasos para iterar rápidamente sobre ideas de escenas antes de realizar el rodaje real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo base LTX-Video 2B 0.9.8 destilado es descrito por Lightricks como capaz de generar video más rápido que en tiempo real a resoluciones bajas, pero no se dispone de métricas comparativas formales (como FID, CLIP score o evaluaciones de movimiento) en las fuentes consultadas.

## Requisitos de hardware

- VRAM estimada: 12 GB mínimo para la variante destilada según fuentes externas; el autor recomienda una Nvidia L40S (48 GB) como mínimo para despliegue en producción con margen.
- GPU recomendadas: Nvidia L40S, A100, H100, RTX 4090 o superiores. La variante FP8 disponible en deAPI-ai está optimizada para RTX 40xx y generaciones más recientes.
- Sí cabe en GPUs de consumo (RTX 3080/3090/4090 con 12-24 GB) para uso experimental.
- Opciones de despliegue: Hugging Face Inference Endpoints, vLLM (si se adapta), llama.cpp no aplica (no es modelo de lenguaje), y el pipeline de diffusers con LTXPipeline.
- Latencia: 8 pasos de inferencia permiten generación en tiempo real a resoluciones bajas según el autor, aunque no se especifican valores concretos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| LTX-Video 2B 0.9.8 Distill (este) | 1.9B | No disponible | 8 pasos, tiempo real | LTXV Open Weights 2.0 | safetensors, diffusers |
| LTX-Video 13B 0.9.8 Dev | 13B | No disponible | Mayor calidad, más lento | LTXV Open Weights 2.0 | safetensors |
| LTX-Video 2B 0.9.8 Distill FP8 | 1.9B | No disponible | Optimizado para RTX 40xx | LTXV Open Weights 2.0 | safetensors |

No se dispone de comparaciones con otros modelos de generación de video (como Stable Video Diffusion, AnimateDiff o CogVideo) en las fuentes consultadas.

## Limitaciones y advertencias

- El autor no especifica la licencia del modelo en esta repo; se asume la licencia LTXV Open Weights 2.0 del modelo original, pero hay que verificar antes de uso comercial.
- La calidad del video destilado es inferior a la del modelo 13B; se recomienda el modelo grande para producciones de alta calidad.
- El modelo puede generar glitches si se superan los 168 fotogramas.
- La resolución debe ser divisible por 32 (por ejemplo, 768x512 o 480x768); valores incorrectos pueden producir artefactos.
- El upscaling con RealESRGAN puede generar un efecto "3D" o de "dibujo" no deseado.
- No se han documentado sesgos específicos, pero al ser un modelo de generación de video, puede reflejar sesgos visuales de los datos de entrenamiento.
- El modelo está pensado para video corto (máximo unos 7 segundos a 24 fps); no es adecuado para video de larga duración.
- El despliegue en endpoints requiere descargar el repo completo (59.1 GB), lo que implica costes de almacenamiento y ancho de banda.

## Enlaces

- Repo de Hugging Face: https://huggingface.co/Nialix/LTX-Video-2b-0-9-8-distilled-HFIE
- Modelo original de Lightricks: https://huggingface.co/Lightricks/LTX-Video
- Variante FP8: https://huggingface.co/deAPI-ai/ltxv-2b-0-9-8-distilled-fp8
- Repo de GitHub oficial: https://github.com/y2k7380/ltx-video
- Configuración del modelo: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-2b-0.9.8-distilled.yaml
- Plataforma de producción: https://aitube.at</think>## Resumen

LTX-Video 2B 0.9.8 Distilled HFIE es una adaptación del modelo de generación de vídeo LTX-Video 2B 0.9.8 destilado, desarrollado originalmente por Lightricks, modificada por Nialix para poder desplegarse en endpoints de Hugging Face. El modelo se utiliza en producción en la plataforma AiTube2 y admite tanto generación de texto a vídeo como de imagen a vídeo, controlado mediante una variable de entorno.

El modelo es un transformer de difusión latente de aproximadamente 1.9 mil millones de parámetros, destilado a partir del modelo mayor ltxv-13b-0.9.8-dev. La versión destilada permite generar vídeo más rápido que en tiempo real a resoluciones bajas con solo 8 pasos de inferencia, lo que la convierte en una opción viable para aplicaciones de generación de vídeo en tiempo real o cuasi real en hardware de consumo. Su relevancia actual radica en que ofrece una alternativa ligera y eficiente frente a los modelos de 13B, manteniendo una calidad visual aceptable para uso en producción.

El repositorio incluye el pipeline de difusión (LTXVideo) y el peso en formato safetensors, con un tamaño total de 59.1 GB. El autor recomienda al menos una GPU Nvidia L40S para el despliegue en endpoints, aunque el modelo puede ejecutarse en tarjetas de consumo con 12 GB de VRAM según las fuentes externas.
