# nvidia/Cosmos3-Super-Image2Video

## Resumen

Cosmos3-Super-Image2Video es un modelo de mundo ("world model") omnimodal desarrollado por NVIDIA, publicado como un checkpoint especializado del modelo base Cosmos3-Super. Su tarea principal es la generación de vídeo a partir de una imagen y una instrucción textual (image-to-video), produciendo secuencias temporalmente coherentes y consistentes con el contenido visual de entrada. Forma parte de la plataforma Cosmos, orientada a acelerar el desarrollo de IA física en robótica, conducción autónoma y entornos industriales.

El modelo emplea una arquitectura Mixture-of-Transformers (MoT) con dos torres complementarias: una transformer autorregresiva para generación de tokens discretos (texto) y una transformer de difusión para generación multimodal continua (imagen, vídeo, audio y acciones). Cuenta con 64.593.195.440 parámetros totales según los pesos en safetensors, y el repositorio ocupa 196,2 GB.

Es relevante ahora porque unifica en un solo marco la comprensión y la generación de múltiples modalidades (texto, imagen, vídeo, audio y trayectorias de acción), lo que permite construir simuladores y políticas encarnadas sobre una única base. El modelo está publicado con licencia OpenMDW1.1 y NVIDIA lo declara apto para uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT): torre autorregresiva + torre de difusión |
| Parametros totales | 64.593.195.440 (64B) |
| Parametros activos | no disponible (no se especifica configuración MoE de expertos) |
| Longitud de contexto | 4096 tokens de texto; vídeo de entrada de hasta 5 fotogramas; audio de hasta 0,5 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors |
| Resoluciones de imagen/vídeo | 256p, 480p, 720p; ratios 16:9, 4:3, 1:1, 3:4, 9:16 |
| Formatos de entrada | Texto (string), imagen (jpg, png, jpeg, webp), vídeo (mp4 con o sin audio), acción (json, lista 1D) |
| Formatos de salida | Imagen (JPG), vídeo (MP4), audio (AAC embebido en MP4), acción (json), texto (string) |
| Audio de entrada | Estéreo, 48 kHz, máximo 0,5 s |
| Dimensiones de acción soportadas | Cámara 9D, vehículo autónomo 9D, egocéntrico 57D, Franka Panda + RobotiQ 10D, doble Franka Panda 20D, Agibot 29D, UR 10D, Google Robot 10D, WidowX 250 10D, UMI 9D |
| Librería | cosmos (tags: diffusers, vllm-omni, sglang, sglang-diffusion) |
| Fecha de publicación | 31/05/2026 |

## Arquitectura y entrenamiento

Cosmos3 se construye sobre una arquitectura Mixture-of-Transformers (MoT) que separa dos mecanismos de generación según la modalidad. La torre autorregresiva genera texto mediante decodificación estándar de siguiente token, mientras que la torre de difusión sintetiza modalidades continuas (imagen, vídeo, audio y acciones) mediante denoising iterativo. Esta separación permite modelar modalidades heterogéneas dentro de un único marco sin forzar un mecanismo de generación común.

El checkpoint Cosmos3-Super-Image2Video es una variante post-entrenada del modelo base Cosmos3-Super, especializada en la tarea image-to-video. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal. El modelo se apoya en el Cosmos Framework y admite integración con runtimes de inferencia como vLLM-Omni, SGLang y SGLang-Diffusion.

## Capacidades

- Generación de vídeo a partir de imagen y texto: produce secuencias temporalmente coherentes y consistentes con la imagen de entrada.
- Generación multimodal: el modelo base Cosmos3 puede generar imagen, vídeo, audio, acción y texto a partir de combinaciones de texto, imagen, vídeo y trayectorias de acción.
- Entrada de acción: acepta trayectorias de acción por fotograma (posiciones de articulaciones, estado de pinza, pose de cámara) para múltiples encarnaciones robóticas.
- Salida de acción: puede emitir comandos de acción en formato JSON (lista 1D).
- Generación de audio: produce flujo AAC embebido en el MP4 de salida.
- Generación de texto: la torre autorregresiva permite decodificación de texto.
- Soporte de vídeo con audio: acepta vídeo MP4 con pista de audio muxada (estéreo, 48 kHz).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Simulación de entornos robóticos: dado un fotograma inicial de una escena y una instrucción textual, el modelo genera la evolución visual del entorno, útil para entrenar políticas de manipulación sin necesidad de capturar vídeo real.
- Conducción autónoma: a partir de una imagen de cámara y una trayectoria de acción de vehículo (9D), el modelo puede generar la secuencia visual correspondiente para validar planes de movimiento en simulación.
- Gemelos digitales industriales: generar vídeo de una línea de fabricación a partir de una imagen de referencia para previsualizar cambios de configuración antes de implementarlos.
- Aumento de datos para entrenamiento: sintetizar clips de vídeo coherentes a partir de imágenes escasas para ampliar datasets de percepción en robótica.
- Previsualización de producto y diseño: generar animaciones cortas a partir de una imagen estática y una descripción textual, con resolución de hasta 720p.
- Investigación en IA física: servir como base para estudiar la transferencia entre modalidades (imagen, vídeo, acción) en un único modelo, gracias a su arquitectura MoT.
- Generación de vídeo con audio para entornos simulados: producir clips MP4 con pista AAC muxada para prototipos de simulación con sonido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 64B parámetros en safetensors, los pesos en precisión completa superan ampliamente los 100 GB; se requiere cuantización o paralelismo multi-GPU para caber en memoria.
- GPU recomendadas: no especificadas. Por tamaño, se orienta a GPU de centro de datos (A100, H100 y sucesoras) con despliegue multi-GPU.
- ¿Cabe en GPU de consumo? No disponible; con 64B parámetros no es viable en una única GPU de consumo sin cuantización agresiva y offloading.
- Opciones de despliegue: vLLM-Omni, SGLang, SGLang-Diffusion, diffusers y la librería cosmos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría (world models image-to-video).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación visual: al ser un modelo generativo de difusión, puede producir contenido inconsistente con la imagen de entrada; no se documentan métricas de fidelidad.
- Límites de entrada: texto de 4096 tokens, vídeo de entrada de hasta 5 fotogramas y audio de hasta 0,5 s; resoluciones limitadas a 256p, 480p y 720p.
- Restricciones de formato: solo se admiten entradas RGB de 8 bits en sRGB; no se soporta escala de grises.
- Acciones: solo se admiten las encarnaciones listadas (cámara, vehículo, egocéntrico, Franka Panda, Agibot, UR, Google Robot, WidowX 250, UMI); otras dimensiones no están soportadas.
- Idiomas: no se especifican los idiomas soportados para las instrucciones textuales.
- Licencia: OpenMDW1.1; aunque NVIDIA declara uso comercial permitido, conviene revisar los términos completos antes de producción.
- Despliegue: el tamaño de 64B y el repositorio de 196,2 GB exigen infraestructura de centro de datos; no es apto para entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Cosmos3-Super-Image2Video
- Colección Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Código: https://github.com/nvidia/cosmos
- White paper: https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf
- Sitio web: https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Cosmos Framework: https://github.com/nvidia/cosmos-framework
- Licencia OpenMDW1.1: https://openmdw.ai/license/1-1/
