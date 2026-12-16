# nvidia/Cosmos3-Edge

## Resumen

Cosmos3-Edge es un modelo fundacional de mundo ("world model") omnimodal desarrollado por NVIDIA dentro de la familia Cosmos 3, orientada a Physical AI: robótica, conducción autónoma y entornos industriales o de "smart space". El modelo toma como entrada combinaciones de texto, imagen y trayectorias de acción, y genera texto, imágenes, vídeo y comandos de acción, cubriendo comprensión multimodal, simulación de mundo, predicción de futuro y razonamiento sobre acciones.

Arquitectura Mixture-of-Transformers (MoT) con dos torres complementarias: una torre autorregresiva para generación de tokens discretos (texto) y una torre de difusión para generación multimodal continua (imagen, vídeo, audio y acciones mediante denoising iterativo). El checkpoint Cosmos3-Edge cuenta con 4B parámetros entrenables y un límite de 4096 tokens de texto como entrada. La versión publicada en Hugging Face es la del 20 de julio de 2026, con una actualización del checkpoint, valores por defecto de runtime y benchmarks el 25 de agosto de 2026.

Es relevante ahora porque unifica en un único framework generación discreta y continua para modalidades heterogéneas, algo poco común en modelos de mundo, y porque se distribuye con licencia OpenMDW 1.1 que permite uso comercial y no comercial, además de soporte en vLLM (vllm-omni), SGLang (sglang-diffusion) y diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT): torre autorregresiva + torre de difusión |
| Parametros totales | 4B (parámetros entrenables según model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (entrada de texto); acción: 16–400 pasos de secuencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (repo de 36.3 GB) |

Especificaciones adicionales de entrada/salida:

| Parametro | Valor |
|---|---|
| Entradas | Texto (string), imagen (jpg/png/jpeg/webp, RGB 8 bits sRGB), trayectoria de acción (JSON, matriz 2D (T, D)) |
| Salidas | Texto (string), imagen (JPG), vídeo (MP4), acción (JSON) |
| Resolución de imagen | 256p y 480p; ratios 16:9, 4:3, 1:1, 3:4, 9:16 |
| Resolución de vídeo | 256p y 480p, 12–30 fps, 50–150 frames |
| Embodiments de acción soportados | Cámara general (9D), vehículo autónomo (9D), movimiento egocéntrico (57D), Franka Panda simple con RobotiQ (10D), doble Franka Panda con RobotiQ (20D), Agibot (29D), UR (10D), Google robot (10D), WidowX 250 (10D), UMI (10D) |

## Arquitectura y entrenamiento

Cosmos3-Edge se construye sobre la arquitectura Mixture-of-Transformers (MoT) de la familia Cosmos 3, compuesta por dos torres de transformer con roles diferenciados. La torre autorregresiva genera tokens discretos mediante decodificación next-token estándar (texto), mientras que la torre de difusión sintetiza modalidades continuas —imagen, vídeo, audio y acciones— mediante denoising iterativo. Esta separación permite modelar modalidades heterogéneas dentro de un mismo framework preservando el mecanismo de generación más adecuado para cada una.

El modelo se desarrolla sobre el Cosmos Framework (repositorio github.com/nvidia/cosmos-framework). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información figura como no disponible en la documentación proporcionada. Tampoco se especifican innovaciones adicionales como decodificación especulativa o attention lineal.

## Capacidades

- Generación de texto autorregresiva a partir de entradas multimodales (texto, imagen, acción).
- Generación de imágenes en JPG a 256p y 480p con múltiples ratios de aspecto (16:9, 4:3, 1:1, 3:4, 9:16).
- Generación de vídeo en MP4 a 256p y 480p, 12–30 fps y 50–150 frames, con resolución, fps y duración configurables por petición (`size`, `fps`, `num_frames`).
- Generación de comandos de acción en JSON para embodiments robóticos compatibles (cámara, vehículo autónomo, movimiento egocéntrico, Franka Panda simple y doble, Agibot, UR, Google robot, WidowX 250, UMI).
- Comprensión multimodal y simulación de mundo físico.
- Predicción de futuro y razonamiento sobre acciones (action reasoning) para Physical AI.
- Soporte de trayectorias de acción como entrada (secuencias de 16 a 400 pasos, dimensionalidad específica por embodiment).
- Integración con runtimes de inferencia: vLLM (vllm-omni), SGLang (sglang-diffusion) y diffusers.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Simulación de mundo para robótica: el modelo genera vídeo y comandos de acción coherentes a partir de una trayectoria de acción y una imagen inicial, permitiendo simular el resultado de una política robótica antes de desplegarla en hardware real, con embodiments como Franka Panda (10D/20D) o WidowX 250.
- Entrenamiento de políticas encarnadas (embodied policy learning): Cosmos3-Edge puede actuar como generador de datos sintéticos de vídeo-acción para aumentar datasets de entrenamiento en robótica, aprovechando la salida conjunta de vídeo MP4 y acción JSON.
- Conducción autónoma: con el embodiment de vehículo autónomo (9D), el modelo predice trayectorias y genera vídeo de escenas futuras a 256p/480p y 12–30 fps, útil para validación de percepción y planificación en bucle cerrado simulado.
- Predicción de futuro en entornos industriales: generación de vídeo de 50–150 frames para anticipar la evolución de una escena de fábrica a partir de una imagen y una trayectoria de acción, apoyando la planificación de tareas.
- Generación de contenido visual condicionada por texto e imagen: creación de imágenes JPG y clips de vídeo MP4 con ratios y resoluciones configurables para prototipado de escenas de Physical AI.
- Razonamiento sobre acciones (action reasoning): el modelo produce texto explicativo sobre una trayectoria de acción de entrada, útil para depuración de políticas y análisis de fallos en robots.
- Investigación en world understanding: evaluación de modelos de mundo con entradas multimodales combinadas (texto + imagen + acción) para estudiar consistencia física y coherencia temporal.

## Benchmarks y rendimiento

La model card menciona que el 25 de agosto de 2026 se actualizaron los resultados de benchmarks junto con el checkpoint, pero los valores concretos no están incluidos en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es de 36.3 GB en safetensors, pero la model card advierte explícitamente que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada. Los tags de despliegue incluyen `deploy:azure` y `deploy:sagemaker`, lo que indica soporte en plataformas cloud con GPUs NVIDIA.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: vLLM (vllm-omni), SGLang (sglang-diffusion), diffusers, y despliegue gestionado en Azure y SageMaker.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos de modelos alternativos en la información proporcionada (ni parámetros, ni contexto, ni benchmarks de terceros). La familia Cosmos 3 incluye otros checkpoints (Cosmos3 y variantes de ejemplo) referenciados en la colección de Hugging Face, pero sus especificaciones no están detalladas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cosmos3-Edge | 4B | 4096 tokens (texto) | OpenMDW 1.1 | Hugging Face, GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la documentación disponible; al ser un modelo generativo de vídeo y acción, puede producir trayectorias físicamente inconsistentes.
- Limitaciones de contexto e idioma: el texto de entrada está limitado a 4096 tokens; los idiomas soportados no están especificados. La entrada de imagen no admite escala de grises (solo RGB 8 bits sRGB).
- Restricciones de licencia: OpenMDW 1.1 permite uso comercial y no comercial según la model card; conviene revisar los términos completos en openmdw.ai/license/1-1/.
- La entrada de acción solo funciona con embodiments compatibles (lista cerrada de 10 configuraciones); embodiments fuera de esa lista no están soportados.
- El recuento de parámetros no está verificado según la metadata de Hugging Face; no debe usarse para dimensionar hardware.
- La model card indica que el checkpoint se actualizó el 25 de agosto de 2026 y que los usuarios que tiren de `main` deben refrescar su snapshot local para reproducibilidad.
- No se documentan técnicas de mitigación de sesgos ni evaluación de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Cosmos3-Edge
- Colección Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Código (GitHub): https://github.com/nvidia/cosmos
- Cosmos Framework: https://github.com/nvidia/cosmos-framework
- White Paper: https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf
- Website: https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Anuncio de actualización: https://huggingface.co/nvidia/Cosmos3-Edge/discussions/62
