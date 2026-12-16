# nvidia/Cosmos3-Super

## Resumen

Cosmos3-Super es un modelo fundacional omnimodal de NVIDIA disenado para Physical AI: robótica, conducción autónoma y entornos industriales o de fábrica. A diferencia de los modelos de lenguaje al uso, Cosmos3 genera y comprende de forma conjunta texto, imagen, vídeo, audio y trayectorias de acción, sirviendo como bloque base para simulación del mundo, predicción de futuros y aprendizaje de políticas encarnadas.

El modelo se construye sobre una arquitectura Mixture-of-Transformers (MoT) con dos torres complementarias: una torre autorregresiva para generación de tokens discretos (texto) y una torre de difusión para generación multimodal continua (imagen, vídeo, audio y acciones). Cuenta con 64.000 millones de parámetros entrenables y una ventana de contexto de 4096 tokens para entrada de texto, con límites específicos para el resto de modalidades (vídeo de hasta 5 fotogramas, audio de hasta 0,5 segundos y trayectorias de acción de 16 a 400 fotogramas).

Su relevancia actual radica en que unifica en un solo marco la comprensión y la generación de múltiples modalidades con mecanismos de generación adaptados a cada una, algo poco habitual en modelos open source, y se distribuye bajo licencia OpenMDW 1.1 con permiso explícito para uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, Mixture-of-Transformers (MoT) con torre autorregresiva y torre de difusión |
| Parametros totales | 64B (parámetros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (texto); vídeo hasta 5 fotogramas; audio hasta 0,5 s; acción 16-400 fotogramas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (repo de 202,2 GB) |

## Arquitectura y entrenamiento

Cosmos3-Super emplea una arquitectura Mixture-of-Transformers (MoT) compuesta por dos torres: una torre autorregresiva que genera tokens discretos mediante decodificación estándar next-token (texto) y una torre de difusión que sintetiza las modalidades no textuales (imagen, vídeo, audio y acciones) mediante denoising iterativo. Esta separación permite modelar modalidades heterogéneas dentro de un único marco preservando el mecanismo de generación más adecuado para cada una. El modelo se desarrolló sobre el Cosmos Framework de NVIDIA.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal. Las entradas de acción se restringen a encarnaciones compatibles con dimensionalidades concretas: movimiento de cámara general (9D), vehículo autónomo (9D), movimiento egocéntrico (57D), brazo Franka Panda único con pinza RobotiQ (10D), doble Franka Panda (20D), Agibot (29D), UR (10D), Google robot (10D), WidowX 250 (10D) y UMI (9D).

## Capacidades

- Generación de texto autorregresiva con ventana de 4096 tokens.
- Generación de imagen en resoluciones 256p, 480p y 720p con relaciones de aspecto 16:9, 4:3, 1:1, 3:4 y 9:16.
- Generación de vídeo en las mismas resoluciones y relaciones de aspecto, con un máximo de 5 fotogramas de entrada.
- Generación de audio AAC estéreo a 48 kHz, muxado dentro del MP4 de salida.
- Generación y razonamiento sobre trayectorias de acción para robótica y conducción autónoma (16 a 400 fotogramas).
- Comprensión multimodal combinando texto, imagen, vídeo (con o sin audio) y acciones como entrada.
- Simulación del mundo y predicción de futuros físicos.
- Aprendizaje de políticas encarnadas (embodied policy learning).
- Soporte de despliegue mediante vLLM, vLLM-Omni, SGLang y SGLang-Diffusion, además de la librería cosmos y diffusers.
- Etiquetas think: no mencionadas en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- **Simulación de entornos para robótica**: generar vídeos y trayectorias de acción coherentes a partir de una instrucción textual y una imagen inicial, permitiendo entrenar políticas en entornos sintéticos antes de desplegarlas en robots reales como Franka Panda o Agibot.
- **Generación de datos sintéticos para conducción autónoma**: producir secuencias de vídeo con audio y trayectorias de vehículo (entrada 9D) para aumentar datasets de percepción y planificación en condiciones poco frecuentes.
- **Predicción de futuros físicos**: dado un fotograma y una acción, predecir la evolución visual y sonora de la escena, útil en planificación basada en modelos (model-based planning) y control predictivo.
- **Aprendizaje de políticas encarnadas**: utilizar el modelo como generador de demostraciones o como modelo del mundo en algoritmos de reinforcement learning para brazos manipuladores con pinza RobotiQ.
- **Generación de vídeo con audio sincronizado**: crear clips MP4 con audio AAC estéreo a 48 kHz para prototipado de contenidos industriales, formación o demostraciones de producto.
- **Gemelos digitales de espacios inteligentes**: simular entornos de fábrica o almacén con interacción multimodal (texto, imagen, audio, acción) para evaluar configuraciones antes de su implantación física.
- **Investigación en modelos del mundo**: servir como base para experimentos de comprensión del mundo físico, generación condicionada por acción y evaluación de coherencia multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. El repositorio ocupa 202,2 GB en safetensors, lo que da una cota inferior del espacio en disco necesario; el modelo declara 64B parámetros entrenables, pero no se especifica el desglose por torre ni el coste de inferencia.
- **GPU recomendadas**: no disponible. Por el tamaño del repositorio y el perfil de NVIDIA, se espera despliegue en GPU de centro de datos (A100, H100), pero no se confirma en la documentación.
- **Consumer GPU**: no disponible; no se indica que quepa en GPU de consumo.
- **Opciones de despliegue**: vLLM, vLLM-Omni, SGLang, SGLang-Diffusion, librería cosmos y diffusers. También aparece listado para Azure y SageMaker.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, Cosmos3-Super se posiciona como modelo omnimodal (texto, imagen, vídeo, audio y acción) de 64B parámetros bajo licencia OpenMDW 1.1, una combinación poco común frente a modelos centrados solo en texto o solo en vídeo.

| Modelo | Parametros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| Cosmos3-Super | 64B | 4096 tokens (texto) | Texto, imagen, vídeo, audio, acción | OpenMDW 1.1 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos conocidos en la información disponible.
- **Alucinación**: al ser un modelo generativo multimodal, existe riesgo de generar contenido visual, sonoro o trayectorias físicamente inconsistentes; no se aportan métricas de fidelidad.
- **Límites de contexto y modalidad**: la entrada de texto está limitada a 4096 tokens, el vídeo a 5 fotogramas, el audio a 0,5 segundos y la acción a 16-400 fotogramas. Las imágenes y vídeos deben ser RGB de 8 bits en sRGB; no se admite escala de grises.
- **Encarnaciones restringidas**: las entradas de acción solo son válidas para el conjunto cerrado de encarnaciones listado (cámara, vehículo autónomo, egocéntrico, Franka Panda simple y doble, Agibot, UR, Google robot, WidowX 250, UMI).
- **Licencia**: OpenMDW 1.1 permite uso comercial y no comercial según la model card, pero conviene revisar los términos completos del enlace de licencia antes de integrarlo en producción.
- **Caveats de producción**: no se publican cifras de latencia, throughput, cuantizaciones soportadas ni requisitos de VRAM, lo que dificulta dimensionar infraestructura. El tamaño del repositorio (202,2 GB) implica requisitos de almacenamiento y ancho de banda considerables.
- **Idiomas**: no se especifican los idiomas soportados, por lo que no se garantiza cobertura multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Cosmos3-Super
- Colección Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Código en GitHub: https://github.com/nvidia/cosmos
- Cosmos Framework: https://github.com/nvidia/cosmos-framework
- White Paper: https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf
- Web del proyecto: https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
