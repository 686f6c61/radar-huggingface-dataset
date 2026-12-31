# YiMu-VidGen/YiMu-v1

## Resumen

YiMu v1 es un adaptador LoRA para generacion de video y audio sincronizados orientado a avatares parlantes ("talking avatars"). Lo desarrolla el proyecto YiMu-VidGen y se publica como adaptador sobre el modelo base MiniMax-H3 en su variante Ref2VA (referencia a video-audio), combinado con el LoRA Pika H3 Flex Ref2VA. El modelo toma una imagen de referencia, una muestra de voz y una secuencia de instrucciones de texto, y produce un MP4 de 1344 x 768 a 24 fps con audio estereo a 32 kHz.

Su relevancia radica en el control granular y temporal: permite dirigir el dialogo, las pausas, los gestos, el movimiento corporal completo, la interaccion con objetos y la edicion de escena en tiempo real, con un coste de inferencia de cuatro pasos por fragmento de 17 fotogramas. El repositorio pesa 4,2 GB y el adaptador `adapter.safetensors` ocupa 4,15 GB. No es un modelo de lenguaje: es un adaptador multimodal de generacion audiovisual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA sobre el modelo base MiniMax-H3 Ref2VA) |
| Parametros totales | No disponible (el adaptador LoRA pesa 4,15 GB en `adapter.safetensors`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (generacion por fragmentos de 17 fotogramas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los ejemplos de la model card incluyen dialogo en mandarin) |
| Licencia | MiniMax H3 Community License Agreement (`license: other`) |
| Formato de pesos | safetensors (`adapter.safetensors`); el modelo base usa componentes Diffusers (`transformer_ref`) |

## Arquitectura y entrenamiento

YiMu v1 se distribuye como un adaptador LoRA que se carga junto al modelo base MiniMax-H3 Ref2VA y al LoRA Pika H3 Flex Ref2VA. La inferencia se ejecuta con los componentes Diffusers de MiniMax-H3 usando `transformer_ref`, y el pipeline genera cada fragmento de audio-video en cuatro pasos. El formato de trabajo es por chunks de 17 fotogramas, cada uno asociado a un prompt de texto que describe dialogo, gestos y cambios de escena en orden de reproduccion.

Las entradas del sistema son tres: una imagen PNG de referencia con relacion de aspecto entre 1:4 y 4:1, una muestra de voz WAV mono o estereo (se usan los primeros 15 segundos, o el clip completo si es mas corto, para ajustar el timbre del hablante) y las instrucciones de texto. La salida es un unico MP4 de 1344 x 768 a 24 fps con audio estereo a 32 kHz. No se dispone de datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de video y audio sincronizados a partir de una imagen de referencia y una muestra de voz.
- Control de dialogo: el texto indica que dice el avatar, cuando pausa y cuando escucha.
- Control de voz: permite alternar entre voces masculinas y femeninas linea a linea en un mismo plano.
- Movimiento corporal completo, incluido levantarse de un asiento manteniendo el cuerpo en plano.
- Interaccion con objetos: alcanzar una taza, beber, dejarla, usar el trackpad de un portatil.
- Edicion de escena en vivo: cambio de color de una prenda, modificacion de elementos del entorno.
- Estilos visuales diversos, tanto fotorrealistas como estilizados (por ejemplo, textura pictorica).
- Generacion de formato largo mediante concatenacion de fragmentos de 17 fotogramas.
- Entrada multimodal: imagen, audio y texto en un mismo pipeline.

## Casos de uso

- Asistentes digitales conversacionales: el modelo gestiona turnos de dialogo con pausas y gestos de escucha, usando la muestra de voz para fijar el timbre del avatar y las instrucciones por chunk para secuenciar cada intervencion.
- Presentadores virtuales para formacion corporativa: permite generar videos explicativos con movimiento corporal completo (levantarse, senalar, interactuar con objetos) a partir de una unica imagen del ponente.
- Doblaje y localizacion de avatares: al aceptar una muestra de voz WAV y alternar voces en el mismo plano, es adecuado para producir versiones multilingues de un mismo video manteniendo la identidad visual.
- Edicion de vestuario y escena en postproduccion: el control por prompt permite cambiar el color de una prenda o modificar el entorno sin regenerar el plano completo, util en flujos de revision creativa.
- Demostraciones de producto con interaccion fisica: el avatar puede coger un objeto, usarlo y volver a mirar a camara, lo que sirve para tutoriales de dispositivos o utensilios.
- Contenido estilizado para animacion o videojuegos: los ejemplos de la model card incluyen textura pictorica y caligrafia, por lo que el adaptador cubre avatares no fotorrealistas.
- Generacion de video largo por concatenacion de chunks: util para piezas de varios minutos donde cada fragmento de 17 fotogramas lleva su propio prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 4,15 GB, pero el pipeline completo requiere tres checkpoints: MiniMax-H3 Ref2VA, Pika H3 Flex Ref2VA LoRA y YiMu v1 LoRA. La model card indica unos 140 GiB de espacio en disco.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible. El unico requisito explicito es un controlador NVIDIA compatible con CUDA 12.6 sobre Linux con Python 3.12.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el codigo de inferencia esta en el repositorio GitHub de YiMu-VidGen; la model card no menciona vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de generacion de video).
- Latencia y throughput: no disponibles. Si se indica que cada fragmento de audio-video se genera en cuatro pasos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base sobre el que se aplica el adaptador:

| Modelo | Relacion | Parametros | Contexto | Licencia |
|---|---|---|---|---|
| YiMu v1 | Adaptador LoRA sobre MiniMax-H3 Ref2VA | No disponible (adaptador de 4,15 GB) | No disponible | MiniMax H3 Community License Agreement |
| MiniMax-H3 | Modelo base | No disponible | No disponible | MiniMax H3 Community License Agreement |
| Pika H3 Flex Ref2VA | LoRA complementario requerido en el pipeline | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia es la MiniMax H3 Community License Agreement, no una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- El pipeline exige cargar tres checkpoints (MiniMax-H3, Pika H3 Flex y YiMu v1) y unos 140 GiB de disco, lo que limita su despliegue en entornos pequenos.
- La generacion se realiza por fragmentos de 17 fotogramas con un prompt por fragmento, lo que implica trabajo adicional de secuenciacion para videos largos.
- La muestra de voz se trunca a los primeros 15 segundos, por lo que la fidelidad del timbre depende de esa ventana.
- La imagen de referencia debe tener una relacion de aspecto entre 1:4 y 4:1; fuera de ese rango no esta soportada.
- No hay informacion publicada sobre sesgos, tasas de alucinacion visual, idiomas soportados ni evaluaciones cuantitativas.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.
- Requiere Linux, Python 3.12 y un controlador NVIDIA compatible con CUDA 12.6.

## Enlaces

- Hugging Face: https://huggingface.co/YiMu-VidGen/YiMu-v1
- Repositorio GitHub: https://github.com/YiMu-VidGen/YiMu
- Pagina del proyecto: https://yimu-vidgen.github.io/v1/
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.45409
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- LoRA Pika H3 Flex Ref2VA: https://huggingface.co/Pika-Labs/Pika-H3-Flex/tree/main/ref2va
- Adaptador YiMu v1: https://huggingface.co/YiMu-VidGen/YiMu-v1/resolve/main/adapter.safetensors?download=true
