# nvidia/Cosmos3-Super-Text2Image

## Resumen

Cosmos3-Super-Text2Image es un modelo de generacion de imagen a partir de texto desarrollado por NVIDIA, presentado como una variante post-entrenada del modelo base Cosmos3-Super. Forma parte de la plataforma Cosmos 3, una familia de "world models" omnimodales orientada a Physical AI: robotica, conduccion autonoma y entornos industriales o de fabrica. El modelo recibe texto (y, segun la documentacion de la familia, tambien imagen, video, audio y trayectorias de accion) y genera imagenes de alta fidelidad coherentes con la descripcion.

La arquitectura se basa en un Mixture-of-Transformers (MoT) con dos torres complementarias: una torre autorregresiva para generacion de tokens discretos y una torre de difusion para generacion multimodal continua. En inferencia, el texto se decodifica de forma autorregresiva estandar y las modalidades no textuales se sintetizan mediante denoising iterativo. El checkpoint cuenta con 64B parametros entrenables y una ventana de texto de 4096 tokens.

Su relevancia actual radica en que NVIDIA lo publica bajo la licencia OpenMDW 1.1, lista para uso comercial y no comercial, e integrado en el ecosistema Cosmos Framework, con soporte declarado para vLLM-omni, SGLang y SGLang-Diffusion, lo que facilita su despliegue en pipelines de generacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT): torre autorregresiva + torre de difusion |
| Parametros totales | 64B (parametros entrenables, segun model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (entrada de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (uso comercial y no comercial permitido) |
| Formato de pesos | safetensors (libreria `cosmos`, integracion con `diffusers`) |

## Arquitectura y entrenamiento

Cosmos3 emplea una arquitectura Mixture-of-Transformers (MoT) compuesta por dos torres: una torre autorregresiva que genera tokens discretos mediante decodificacion next-token, y una torre de difusion que sintetiza modalidades continuas (imagen, video, audio y acciones) mediante denoising iterativo. Este diseno unificado permite modelar modalidades heterogeneas dentro de un mismo marco conservando el mecanismo de generacion mas adecuado para cada una. El modelo se construye sobre el Cosmos Framework de NVIDIA.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La informacion disponible indica que Cosmos3-Super-Text2Image es un checkpoint post-entrenado del modelo base Cosmos3-Super, especializado en generacion de imagen condicionada por texto. Para entradas de video se aceptan resoluciones de 256p, 480p y 720p con relaciones de aspecto 16:9, 4:3, 1:1, 3:4 y 9:16, un maximo de 5 fotogramas y audio muxado en MP4 con 2 canales a 48 kHz; las entradas de accion admiten entre 16 y 400 fotogramas y un conjunto limitado de "embodiments" (camara 9D, vehiculo autonomo 9D, movimiento egocentrico 57D, brazo Franka Panda 10D, doble Franka Panda 20D, Agibot 29D, UR 10D, Google robot 10D, WidowX 250 10D y UMI 9D).

## Capacidades

- Generacion de imagen de alta fidelidad a partir de texto, con resoluciones de 256p, 480p y 720p y relaciones de aspecto 16:9, 4:3, 1:1, 3:4 y 9:16.
- Generacion multimodal dentro de la familia Cosmos3: imagen, video, audio y comandos de accion a partir de combinaciones de texto, imagen, video y trayectorias de accion.
- Salida en formatos JPG (imagen), MP4 (video, con audio AAC muxado), JSON (acciones) y texto.
- Soporte de entradas de video con y sin audio, con audio estéreo a 48 kHz.
- Soporte de trayectorias de accion para un conjunto especifico de robots y plataformas (Franka Panda, Agibot, UR, Google robot, WidowX 250, UMI, camara general, vehiculo autonomo y movimiento egocentrico).
- Orientado a Physical AI: comprension, simulacion e interaccion con el mundo fisico en robotica, conduccion autonoma y entornos smart space.
- Integracion declarada con vLLM-omni, SGLang, SGLang-Diffusion y diffusers.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de imagenes sinteticas para entrenamiento de modelos de vision en robotica: el modelo produce imagenes condicionadas por texto a resoluciones de hasta 720p, utiles para aumentar datasets de percepcion en escenarios industriales o de conduccion autonoma.
- Simulacion de escenarios para Physical AI: combinado con las capacidades multimodales de la familia Cosmos3, permite generar imagenes y videos de entornos fisicos (fabrica, carretera, espacio inteligente) para probar politicas de control antes de desplegarlas en hardware real.
- Prototipado rapido de conceptos visuales en diseno de producto industrial: la ventana de texto de 4096 tokens permite descripciones detalladas de componentes, materiales e iluminacion en una sola pasada.
- Generacion de activos visuales para documentacion tecnica y manuales: imagenes coherentes con descripciones tecnicas en relaciones de aspecto 16:9 o 4:3, listas para insertar en guias de montaje o fichas de producto.
- Investigacion en world models: el checkpoint sirve como bloque base para estudiar la generacion condicionada por texto dentro de la arquitectura MoT y comparar el comportamiento de la torre de difusion frente a la autorregresiva.
- Creacion de contenido para entornos de simulacion smart space: imagenes de espacios industriales o de oficina generadas a partir de texto para poblar escenarios de simulacion y evaluacion de agentes.
- Generacion de datos sinteticos para aumento de datasets de conduccion autonoma: imagenes de escenas viales condicionadas por texto, con relaciones de aspecto panoramicas (16:9) adecuadas para camaras de vehiculo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint declara 64B parametros entrenables y un tamano de repositorio de 198,1 GB, pero la model card no especifica requisitos de VRAM ni cuantizaciones soportadas.
- GPU recomendadas: no disponible. Por el tamano del checkpoint (198,1 GB en el repositorio), el despliegue en precision completa excede con holgura la memoria de GPUs consumer; se requeririan aceleradores de centro de datos (A100, H100 o superiores) o sharding multi-GPU, aunque este dato no esta confirmado en la documentacion.
- Cabe en GPU consumer: no disponible; el tamano del repositorio sugiere que no en configuracion estandar, pero no hay confirmacion oficial.
- Opciones de despliegue: vLLM-omni, SGLang, SGLang-Diffusion, diffusers y el paquete `cosmos` de NVIDIA (segun los tags y la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la informacion proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoria. La model card no incluye tablas comparativas frente a otros modelos de generacion texto-a-imagen.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cosmos3-Super-Text2Image | 64B (entrenables) | 4096 tokens (texto) | OpenMDW 1.1 | Hugging Face, GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado por NVIDIA para Physical AI, cabe esperar sesgos propios de los datasets de entrenamiento, pero no se detallan.
- Riesgo de alucinacion: no cuantificado en la model card; como modelo generativo de imagenes, puede producir contenido visual que no se corresponda fielmente con la descripcion textual.
- Limitaciones de contexto e idioma: la entrada de texto esta limitada a 4096 tokens y no se especifican los idiomas soportados.
- Restricciones de licencia: OpenMDW 1.1 permite uso comercial y no comercial segun la model card, pero conviene revisar los terminos completos en el enlace oficial de la licencia antes de integrarlo en produccion.
- Restricciones de entrada: las imagenes y videos deben ser RGB de 8 bits por canal en espacio sRGB; no se soportan entradas en escala de grises. Los videos admiten como maximo 5 fotogramas y el audio muxado debe ser estéreo a 48 kHz con una duracion maxima de 0,5 segundos.
- Restricciones de accion: las trayectorias de accion solo son compatibles con los "embodiments" listados explicitamente (camara 9D, vehiculo autonomo 9D, movimiento egocentrico 57D, Franka Panda 10D/20D, Agibot 29D, UR 10D, Google robot 10D, WidowX 250 10D, UMI 9D).
- Caveat de produccion: el checkpoint es un post-entrenamiento del modelo base Cosmos3-Super y la documentacion no detalla el proceso de ajuste, los datos utilizados ni metricas de calidad; se recomienda evaluacion propia antes de desplegarlo en pipelines criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Cosmos3-Super-Text2Image
- Coleccion Cosmos3 en Hugging Face: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3 en Hugging Face: https://huggingface.co/collections/nvidia/cosmos3-examples
- Codigo en GitHub: https://github.com/nvidia/cosmos
- Cosmos Framework: https://github.com/nvidia/cosmos-framework
- White Paper (technical report): https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf
- Web oficial de Cosmos3: https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
