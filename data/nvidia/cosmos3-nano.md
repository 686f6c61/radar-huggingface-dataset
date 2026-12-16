# nvidia/Cosmos3-Nano

## Resumen

Cosmos3-Nano es un modelo fundacional omnimodal de NVIDIA, integrante de la familia Cosmos 3 de "world models" orientados a Physical AI (robótica, conducción autónoma y entornos industriales o de fábrica). A diferencia de un LLM convencional, acepta y genera múltiples modalidades: texto, imagen, vídeo, audio y trayectorias de acción, lo que lo convierte en un bloque base para simulación del mundo, predicción de futuro y aprendizaje de políticas encarnadas.

El modelo se apoya en una arquitectura Mixture-of-Transformers (MoT) con dos torres complementarias: una torre autorregresiva para tokens discretos (texto) y una torre de difusión para generación multimodal continua (imagen, vídeo, audio y acciones). Cuenta con 16B parámetros entrenables y una ventana de contexto de 4096 tokens para texto, con límites específicos por modalidad (vídeo de hasta 5 fotogramas, audio de hasta 0,5 s, acciones de 16 a 400 fotogramas).

Su relevancia actual radica en que unifica comprensión y generación multimodal en un único marco, con licencia OpenMDW 1.1 que permite uso comercial y no comercial, y con soporte de despliegue en vLLM (vllm-omni), SGLang (sglang-diffusion), diffusers, Azure y SageMaker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT): torre autorregresiva + torre de difusión |
| Parametros totales | 16B (parámetros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (texto); límites por modalidad: vídeo máx. 5 fotogramas, audio máx. 0,5 s, acción 16-400 fotogramas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (uso comercial y no comercial permitido) |
| Formato de pesos | safetensors (repo de 177,8 GB) |

## Arquitectura y entrenamiento

Cosmos3-Nano emplea una arquitectura Mixture-of-Transformers (MoT) compuesta por dos torres: una torre transformer autorregresiva que genera tokens discretos mediante decodificación estándar next-token (texto) y una torre transformer de difusión que sintetiza modalidades continuas (imagen, vídeo, audio y acciones) mediante denoising iterativo. Esta separación permite modelar modalidades heterogéneas dentro de un mismo marco preservando el mecanismo de generación más adecuado para cada una.

El modelo se desarrolló sobre el Cosmos Framework de NVIDIA y está diseñado para Physical AI. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autorregresiva con ventana de 4096 tokens.
- Generación de imagen en resoluciones 256p, 480p y 720p con relaciones de aspecto 16:9, 4:3, 1:1, 3:4 y 9:16.
- Generación de vídeo en 256p, 480p y 720p, hasta 5 fotogramas por entrada, con salida MP4.
- Generación de audio AAC estéreo a 48 kHz, muxado en el MP4 de vídeo, con entradas de hasta 0,5 s.
- Generación y razonamiento sobre trayectorias de acción (listas 1D en JSON) para múltiples "embodiments": cámara general (9D), vehículo autónomo (9D), movimiento egocéntrico (57D), brazo Franka Panda simple con pinza RobotiQ (10D), doble Franka Panda (20D), Agibot (29D), UR (10D), Google robot (10D), WidowX 250 (10D) y UMI (9D).
- Comprensión multimodal: acepta texto, imagen (jpg, png, jpeg, webp), vídeo (mp4 con o sin audio) y trayectorias de acción como entradas combinadas.
- Simulación del mundo, predicción de futuro y razonamiento de acciones para Physical AI.
- No se documenta soporte explícito de tool calling, function calling ni modo "thinking" en la información disponible.

## Casos de uso

- Simulación de entornos para robótica: el modelo puede generar vídeo y audio coherentes a partir de una descripción textual y una trayectoria de acción, permitiendo entrenar políticas en entornos simulados antes de desplegarlas en hardware real.
- Predicción de futuro en conducción autónoma: dada una secuencia de vídeo y una trayectoria de vehículo (embodiment AV de 9D), el modelo genera los fotogramas siguientes y las acciones asociadas, útil para planificación y validación de maniobras.
- Generación de datos sintéticos de entrenamiento: a partir de texto e imagen se producen vídeos etiquetados con audio y acciones para aumentar datasets de robótica o visión.
- Aprendizaje de políticas encarnadas: con entradas de estado del robot (por ejemplo, Franka Panda 10D o Agibot 29D) el modelo razona acciones y genera comandos compatibles con el embodiment.
- Prototipado de escenas industriales: generación de vídeo 720p de entornos de fábrica para diseño de células robotizadas y validación de layout.
- Investigación en world models: base para experimentos de comprensión y generación multimodal en un único marco, con soporte de vLLM y SGLang para servir el modelo.
- Generación de audio y vídeo sincronizados: creación de clips MP4 con pista AAC estéreo a 48 kHz para demos y datasets multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo tiene 16B parámetros entrenables y el repositorio ocupa 177,8 GB en safetensors; no se especifican tipos de cuantización oficiales.
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 16B en precisión completa (fp16/bf16) requiere del orden de 32 GB solo para pesos, más memoria para activaciones y el pipeline de difusión; no obstante, esta cifra no está confirmada por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repositorio y la naturaleza multimodal (vídeo y difusión), se espera despliegue en GPUs de centro de datos (A100, H100), pero no hay confirmación oficial.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue documentadas: vLLM (vllm-omni), SGLang (sglang-diffusion), diffusers, librería `cosmos`, y despliegue gestionado en Azure y SageMaker.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano (NVIDIA) | 16B | 4096 tokens (texto) | Texto, imagen, vídeo, audio, acción | OpenMDW 1.1 | Hugging Face, GitHub, Azure, SageMaker |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables sobre modelos comparables de la misma categoría (world models omnimodales para Physical AI).

## Limitaciones y advertencias

- Límites de entrada estrictos: vídeo de hasta 5 fotogramas, audio de hasta 0,5 s y texto de 4096 tokens; las acciones admiten entre 16 y 400 fotogramas.
- Las entradas de imagen y vídeo deben ser RGB de 8 bits en sRGB; no se admite escala de grises.
- El audio de entrada muxado en MP4 debe ser estéreo a 48 kHz.
- Las trayectorias de acción solo son compatibles con los embodiments enumerados (cámara general, AV, egocéntrico, Franka Panda simple/doble, Agibot, UR, Google robot, WidowX 250, UMI); otras morfologías no están soportadas.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, pero aplicables como en cualquier modelo generativo.
- Licencia OpenMDW 1.1: permite uso comercial y no comercial según la model card, pero conviene revisar los términos completos del enlace oficial antes de producción.
- El tamaño del repositorio (177,8 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.
- No se documentan métodos de cuantización oficiales, lo que limita las opciones de reducir huella de memoria sin recurrir a herramientas externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Cosmos3-Nano
- Colección Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Código en GitHub: https://github.com/nvidia/cosmos
- White Paper: https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf
- Sitio web: https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Cosmos Framework: https://github.com/nvidia/cosmos-framework
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
