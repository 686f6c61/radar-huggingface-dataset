# nvidia/Cosmos3-Nano-Policy-DROID

## Resumen

Cosmos3-Nano-Policy-DROID es una variante post-entrenada del modelo base Cosmos3-Nano de NVIDIA, especializada en generar trayectorias de acciones robóticas a partir de instrucciones en lenguaje natural y observaciones visuales de la plataforma robótica DROID. Forma parte de la familia Cosmos 3, una coleccion de modelos del mundo (world models) omnimodales disenados para acelerar el desarrollo de IA fisica en robotica, conduccion autonoma y entornos industriales.

El modelo se construye sobre una arquitectura Mixture-of-Transformers (MoT) que combina una torre transformer autorregresiva para la generacion de tokens discretos (texto) con una torre transformer de difusion para la generacion continua de imagenes, video, audio y acciones. Esta separacion permite modelar modalidades heterogeneas dentro de un unico marco preservando el mecanismo de generacion mas adecuado para cada una.

Con 16.000 millones de parametros (15.749.524.912 segun los pesos en safetensors) y un repositorio de 32,9 GB, el checkpoint esta pensado para su uso en pipelines de robotica de manipulacion y control, no como modelo de proposito general de texto. Su relevancia actual reside en que ofrece una politica robótica preentrenada y lista para uso comercial bajo licencia OpenMDW 1.1, lo que reduce la barrera para integrar modelos del mundo en sistemas embebidos de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT): torre autorregresiva + torre de difusion |
| Parametros totales | 16B (15.749.524.912 en safetensors) |
| Parametros activos | no disponible (no se documenta como MoE disperso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (7 shards en transformer/, mas vae/, vision_encoder/, sound_tokenizer/) |

## Arquitectura y entrenamiento

Cosmos3 emplea una arquitectura Mixture-of-Transformers con dos torres complementarias. La torre autorregresiva genera tokens discretos mediante decodificacion next-token estandar (texto), mientras que la torre de difusion sintetiza modalidades continuas (imagen, video, audio y acciones) mediante denoising iterativo. El modelo integra ademas un VAE, un vision encoder y un sound tokenizer como componentes separados dentro del repositorio, lo que refleja el caracter omnimodal del sistema.

Este checkpoint concreto es una variante post-entrenada sobre Cosmos3-Nano base, ajustada para la plataforma DROID: recibe instrucciones de lenguaje y observaciones visuales y produce trayectorias de acciones para tareas de manipulacion y control. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO especificas para esta variante. El modelo se distribuye a traves del framework Cosmos (github.com/nvidia/cosmos-framework).

## Capacidades

- Generacion de trayectorias de accion robótica a partir de instrucciones en lenguaje natural y observaciones visuales.
- Control de manipulacion para la plataforma DROID (brazo Franka Panda con pinza RobotiQ, configuraciones simple y dual).
- Soporte de entradas multimodales: texto, imagen, video (con o sin audio) y trayectorias de accion.
- Generacion omnimodal en el modelo base: video, imagen, audio y acciones desde combinaciones de texto, imagen, video y trayectorias.
- Entrada de acciones compatible con multiples embodimentos: movimiento de camara general (9D), vehiculo autonomo (9D), movimiento egocentrico (57D), Franka Panda simple (10D), Franka Panda dual (20D), Agibot (29D), UR (10D), Google robot (10D), WidowX 250 (10D) y UMI (9D).
- Acepta video de entrada en resoluciones 720p, 480p y 256p; audio estéreo a 48 kHz cuando va multiplexado en MP4.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Manipulacion robotica en laboratorio: dado un par de instruccion en lenguaje natural y observacion de camara, el modelo genera la trayectoria de acciones para que un brazo Franka Panda ejecute la tarea, lo que permite prototipar politicas sin entrenamiento desde cero.
- Investigacion en aprendizaje por imitacion: el checkpoint sirve como politica preentrenada para fine-tuning sobre datasets propios de DROID, reduciendo el coste de recoleccion de demostraciones.
- Simulacion y evaluacion de politicas: al formar parte de la familia Cosmos 3, puede integrarse en pipelines de world models para generar escenarios sinteticos y evaluar el comportamiento de la politica antes de desplegarla en hardware.
- Robotica de servicio en entornos controlados: tareas de pick-and-place y manipulacion de objetos sobre la plataforma DROID, con la ventaja de que el modelo ya esta ajustado a ese embodimento concreto.
- Generacion de datos sinteticos para entrenamiento: el modelo base Cosmos3-Nano puede producir video e imagen condicionados por acciones, util para aumentar datasets de robotica con trayectorias plausibles.
- Desarrollo de conduccion autonoma y smart spaces: aunque este checkpoint esta especializado en DROID, la familia Cosmos 3 cubre embodimentos de vehiculo autonomo (9D) y movimiento egocentrico (57D) que pueden aprovechar el mismo marco arquitectonico.
- Prototipado rapido en investigacion de IA fisica: el acceso comercial bajo OpenMDW 1.1 permite integrar el modelo en productos y publicaciones sin negociacion de licencia adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, un modelo de 16B en precision completa (fp16/bf16) requiere del orden de 32 GB solo para pesos, mas overhead de activaciones, VAE, vision encoder y sound tokenizer.
- GPU recomendadas: no especificadas. Por tamano, cabria esperar GPUs de datacenter tipo A100 80 GB o H100 para inferencia comoda en precision completa; no se confirma compatibilidad con consumer GPU.
- Cabe en consumer GPU: no confirmado. En cuantizacion agresiva (4 bits) un modelo de 16B podria aproximarse a 8-10 GB de pesos, pero no hay datos oficiales de cuantizacion para este checkpoint.
- Opciones de despliegue: la libreria indicada es `cosmos`, con pesos en safetensors y estructura diffusers (model_index.json, transformer/, vae/, vision_encoder/, sound_tokenizer/). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Policy-DROID | 16B | no disponible | World action model / politica robótica | OpenMDW 1.1 | Hugging Face (nvidia) |
| Cosmos3-Nano (base) | 16B | no disponible | World model omnimodal | OpenMDW 1.1 | Hugging Face (nvidia) |
| Alternativas de politica robótica open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de proposito general de texto; su funcion es generar trayectorias de accion para embodimentos compatibles, principalmente DROID.
- Entradas restringidas: solo se soportan imagenes y video en RGB de 8 bits (sRGB); no se admite escala de grises.
- Dimensionalidad de acciones fija por embodimento: la entrada de accion debe coincidir con las dimensiones listadas (por ejemplo, 10D para Franka Panda simple); no se documenta adaptacion automatica a otros robots.
- Riesgo de alucinacion y comportamiento inseguro en robotica: al generar trayectorias fisicas, errores del modelo pueden traducirse en movimientos peligrosos; se requiere validacion en simulacion y limites de seguridad en hardware.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse sobre datos de robotica y video, puede heredar sesgos de los datasets de origen (entornos, objetos y condiciones de iluminacion representados).
- Idiomas: no se especifican los idiomas soportados para las instrucciones de lenguaje natural.
- Licencia: OpenMDW 1.1 permite uso comercial y no comercial segun la model card, pero conviene revisar los terminos completos en el enlace oficial antes de desplegar en produccion.
- Ausencia de datos de benchmarks: no hay metricas publicadas de exito en tareas, lo que dificulta estimar el rendimiento real sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Cosmos3-Nano-Policy-DROID
- Coleccion Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Codigo: https://github.com/nvidia/cosmos
- White paper: https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf
- Web oficial: https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Framework Cosmos: https://github.com/nvidia/cosmos-framework
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
