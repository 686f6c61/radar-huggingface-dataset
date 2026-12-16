# nvidia/Cosmos3-Super-Image2Video

## Resumen

Cosmos3-Super-Image2Video es un modelo de generacion de video a partir de imagen (image-to-video) desarrollado por NVIDIA dentro de la familia Cosmos3, una coleccion de modelos del mundo (world models) omnimodales orientados a Physical AI: robotica, conduccion autonoma y entornos industriales. El modelo parte de una imagen y una instruccion textual y genera una secuencia de video temporalmente coherente con el contenido visual de entrada.

La arquitectura se basa en un Mixture-of-Transformers (MoT) con dos torres complementarias: una torre autorregresiva para generacion de tokens discretos (texto) y una torre de difusion para generacion multimodal continua (imagen, video, audio y acciones). El checkpoint tiene 64.000 millones de parametros entrenables y un limite de 4096 tokens para la entrada de texto, con soporte de resoluciones de 256p, 480p y 720p.

Su relevancia actual radica en que NVIDIA lo publica bajo la licencia OpenMDW 1.1, que permite uso comercial y no comercial, y en que se integra con ecosistemas de despliegue como vLLM-Omni, SGLang, SGLang-Diffusion y Diffusers, lo que facilita su adopcion en pipelines de simulacion y generacion de datos sinteticos para entrenamiento de robots y vehiculos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer; Mixture-of-Transformers (MoT) con torre autorregresiva y torre de difusion |
| Parametros totales | 64B (parametros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens de texto; hasta 5 frames de video de entrada; audio de hasta 0,5 s; acciones de 16 a 400 frames |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw1.1-license), uso comercial y no comercial |
| Formato de pesos | safetensors (libreria cosmos; compatible con diffusers) |

## Arquitectura y entrenamiento

Cosmos3 emplea un Mixture-of-Transformers (MoT) con dos torres: una autorregresiva que genera tokens discretos mediante decodificacion next-token estandar (texto) y una torre de difusion que sintetiza modalidades continuas (imagen, video, audio y acciones) mediante denoising iterativo. Esta separacion permite modelar modalidades heterogeneas en un unico marco conservando el mecanismo de generacion mas adecuado para cada una. El modelo se construye sobre el Cosmos Framework de NVIDIA y este checkpoint concreto es una variante post-entrenada del modelo base Cosmos3-Super para la tarea image-to-video.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se especifican las entradas admitidas: texto (hasta 4096 tokens), imagen (256p/480p/720p en relaciones 16:9, 4:3, 1:1, 3:4 y 9:16), video (hasta 5 frames, con audio opcional estereo a 48 kHz), y trayectorias de accion en formato JSON de 1D para diversos embodimentos (camara 9D, vehiculo autonomo 9D, movimiento egocentrico 57D, brazo Franka Panda con gripper RobotiQ 10D, doble Franka 20D, Agibot 29D, UR 10D, Google robot 10D, WidowX 250 10D, UMI 9D).

## Capacidades

- Generacion de video a partir de una imagen y una instruccion textual, con coherencia temporal respecto al contenido visual de entrada.
- Generacion multimodal: la familia Cosmos3 produce imagen, video, audio y comandos de accion a partir de combinaciones de texto, imagen, video y trayectorias de accion.
- Generacion de texto mediante decodificacion autorregresiva (torre AR del MoT).
- Soporte de entrada de audio muxado en video MP4 (estereo, 48 kHz) y de salida de audio AAC muxado en el MP4 generado.
- Soporte de trayectorias de accion para embodimentos roboticos y de conduccion autonoma, lo que habilita simulacion y policy learning.
- Salida en formatos JPG (imagen), MP4 (video), JSON (accion) y string (texto).
- Resoluciones de salida configurables segun la entrada (256p, 480p, 720p) y relaciones de aspecto 16:9, 4:3, 1:1, 3:4 y 9:16.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de datos sinteticos para entrenamiento de robots: a partir de una imagen de escena y una instruccion, el modelo produce clips de video que amplian datasets de manipulacion y navegacion, reduciendo la necesidad de capturas reales costosas.
- Simulacion de conduccion autonoma: introduciendo una imagen de camara y una trayectoria de accion 9D, se generan secuencias de video que permiten evaluar percepcion y planificacion en condiciones controladas.
- Prototipado de experiencias interactivas para smart spaces: generacion de video a partir de una imagen fija de un entorno industrial o de fabrica para validar disenos de interaccion antes de construir el gemelo digital.
- Aumento de datasets de video para investigacion en vision por computador: sintetizar variaciones de una escena (cambios de iluminacion, movimiento de camara) manteniendo la coherencia con la imagen original.
- Evaluacion de politicas encarnadas (embodied policies): usar las trayectorias de accion y el video generado como entorno de rollout para medir el comportamiento de un agente antes de desplegarlo en hardware real.
- Generacion de video publicitario o de producto a partir de una unica imagen: crear clips cortos con movimiento de camara controlado para demostraciones comerciales.
- Investigacion en world models: servir como base para estudiar la generacion conjunta de video y acciones en un marco unificado MoT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 196,2 GB, lo que da una cota inferior del espacio en disco necesario para los pesos en su formato publicado.
- GPU recomendadas: no especificadas en la model card. Por el tamano del checkpoint (64B parametros entrenables), el despliegue en precision completa excede con claridad la memoria de GPUs de consumo; se requiere hardware de centro de datos (A100, H100 o superiores) o cuantizacion agresiva.
- Cabe en GPU de consumo: no disponible; no se documentan opciones de cuantizacion para este checkpoint.
- Opciones de despliegue: vLLM-Omni, SGLang, SGLang-Diffusion, Diffusers y la libreria cosmos (library_name: cosmos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Super-Image2Video | 64B | 4096 tokens de texto; 5 frames de video | no disponible | OpenMDW 1.1 | Hugging Face (nvidia) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo entrenado con datos de video e imagen de gran escala, cabe esperar sesgos de representacion no cuantificados.
- Riesgo de alucinacion visual: como modelo generativo de difusion, puede producir contenido fisicamente inconsistente o no fiel a la imagen de entrada; no se documentan metricas de fidelidad.
- Limitaciones de contexto: la entrada de texto esta limitada a 4096 tokens; el video de entrada admite como maximo 5 frames; el audio de entrada, 0,5 s; las trayectorias de accion, entre 16 y 400 frames.
- Limitaciones de formato: no se admite entrada en escala de grises; las imagenes y videos deben ser RGB de 8 bits por canal en espacio sRGB; el audio muxado debe ser estereo a 48 kHz.
- Restricciones de licencia: OpenMDW 1.1 permite uso comercial y no comercial, pero conviene revisar los terminos completos del enlace de licencia antes de integrarlo en productos.
- Caveats para produccion: no se documentan requisitos de VRAM, latencia ni opciones de cuantizacion, lo que complica la planificacion de costes de despliegue. El modelo esta orientado a Physical AI y su uso fuera de ese dominio no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Cosmos3-Super-Image2Video
- Coleccion Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Codigo: https://github.com/nvidia/cosmos
- White Paper: https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf
- Website: https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Cosmos Framework: https://github.com/nvidia/cosmos-framework
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
