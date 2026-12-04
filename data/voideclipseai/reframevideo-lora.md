# VoidEclipseAI/ReFrameVideo-LoRA

## Resumen

ReFrameVideo H3 LoRA es un adaptador LoRA de edicion de video desarrollado por VoidEclipseAI sobre el modelo base MiniMax H3 (variante Ref2VA). Su funcion es convertir un montaje aproximado de video —en el que los sujetos se han movido, escalado o eliminado como capas en un editor— en un clip final coherente, rellenando las zonas vacias con contenido de fondo que encaje con la escena. El adaptador ensena al modelo base que el gris neutro (RGB 128) significa "vacio, rellename", resolviendo un problema conocido de H3: sin el LoRA, el modelo tiende a tratar esas areas grises como parte de la imagen y las conserva o replica.

El proyecto ReFrameVideo es un proyecto personal de codigo abierto compuesto por este LoRA y un editor de video complementario que prepara las entradas necesarias: un rough cut con los sujetos reposicionados, una mascara de redibujado por pixel y, opcionalmente, imagenes de referencia. El LoRA se integra en ComfyUI y esta pensado para flujos de video-to-video con inpainting temporal.

Se trata de un adaptador pequeno (0,7 GB de repositorio) con licencia comunitaria de MiniMax H3, publicado en noviembre de 2026 y con unas 1089 descargas. Es relevante para desarrolladores que trabajan en postproduccion asistida, reencuadre de plano y edicion generativa de video, aunque sigue siendo experimental (v1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax H3 Ref2VA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (modelo base recomendado `minimax_h3_ref2va_int8_convrot.safetensors`); LoRA en safetensors |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement |
| Formato de pesos | safetensors (`ReFrameVideo-H3-LoRA-v1.safetensors`) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre MiniMax H3 en su variante Ref2VA, un modelo de generacion y edicion de video que acepta video de referencia, imagenes de referencia y prompts en un formato de seis secciones. El adaptador fue entrenado especificamente para interpretar el gris RGB 128 como region vacia a rellenar, con una mascara de redibujado por pixel que cubre las areas vacias mas una banda fina de mezcla en los bordes. El entrenamiento se realizo exclusivamente con metraje de accion real (live-action), sin contenido generado por IA.

La innovacion principal no esta en la arquitectura del LoRA en si, sino en el protocolo de entradas que define: rough cut como video base ruidoso, mascara convertida a la rejilla latente de H3 mediante el nodo `ReframeH3InpaintMask` del paquete `ComfyUI-Reframe`, y una referencia de primer fotograma opcional que estabiliza el fondo. El LoRA esta pensado para combinarse con un LoRA de aceleracion (Pika H3 Flex) que reduce la generacion a 6 pasos. No se han publicado detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Edicion de video por capas: reposiciona, escala o elimina sujetos y regenera el fondo de las zonas vacias.
- Inpainting de video con mascara por pixel y banda de mezcla en bordes.
- Cambio de relacion de aspecto (reencuadre) con relleno generativo del area nueva.
- Control mediante imagenes de referencia (primer fotograma, placa de fondo, referencias de personaje).
- Compatibilidad con prompts en el formato Ref2VA de seis secciones de H3.
- Integracion en ComfyUI mediante el nodo pack `ComfyUI-Reframe` y el editor ReFrameVideo.
- Exportacion de grafos `workflow_api.json` listos para cargar en ComfyUI.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de video, no un LLM.

## Casos de uso

- Reencuadre de plano para redes sociales: cambiar de 16:9 a vertical u otra relacion de aspecto y rellenar el area nueva con contenido coherente, usando el LoRA con mascara y primer fotograma de referencia.
- Reposicionamiento de sujetos en postproduccion: mover a un actor dentro del plano y regenerar el hueco que deja, manteniendo la coherencia temporal del fondo.
- Eliminacion de objetos o personas: borrar un elemento no deseado y pedir al LoRA que rellene la zona con el fondo circundante.
- Prototipado rapido de ediciones: usar el editor ReFrameVideo para probar variaciones de encuadre antes de un render final de mayor calidad.
- Composicion de capas estilo Photoshop en video: tratar elementos del clip como capas movibles y regenerar las transiciones entre ellas.
- Generacion de plates de fondo: a partir de un primer fotograma limpio, producir fondos estables para integrar en pipelines de VFX.
- Automatizacion en ComfyUI: encadenar el LoRA en flujos de video-to-video con el LoRA de aceleracion Pika H3 Flex para iteraciones rapidas a 6 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta un dato de rendimiento practico: en una RTX 4090, un clip de unos 5 segundos a 768p (lado corto 768, por ejemplo 1344x768 en 16:9) tarda aproximadamente 4-5 minutos con 6 pasos y el LoRA de aceleracion activado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base recomendado es la variante int8 (`minimax_h3_ref2va_int8_convrot.safetensors`), lo que sugiere que el flujo esta pensado para GPUs de consumo alto.
- GPU recomendada segun la model card: RTX 4090 (referencia de tiempo: 4-5 minutos por clip de ~5 s a 768p).
- Cabe en GPU de consumo: si, al menos en RTX 4090 con el modelo base int8.
- Opciones de despliegue: ComfyUI (flujo principal), con el nodo pack `ComfyUI-Reframe`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de video).
- Latencia y throughput: ~4-5 minutos por clip de 5 s en RTX 4090 con 6 pasos y LoRA de aceleracion; sin el LoRA de aceleracion el tiempo seria mayor (no cuantificado).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, este LoRA depende del modelo base MiniMax H3 (Ref2VA) y se combina con el LoRA de aceleracion Pika H3 Flex; no se han facilitado comparaciones con otros adaptadores de edicion de video.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ReFrameVideo H3 LoRA | no disponible | no disponible | MiniMax H3 Community License | Hugging Face, ModelScope |
| MiniMax H3 Ref2VA (base) | no disponible | no disponible | MiniMax H3 Community License | Hugging Face |
| Pika H3 Flex (LoRA aceleracion) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sin comprension 3D real: con movimiento de camara fuerte, la profundidad, oclusion y contacto pueden ser incorrectos (por ejemplo, un objeto que deberia pasar delante de una persona movida queda detras).
- Entrenado solo con metraje de accion real; puede generalizar peor a material estilizado como animacion, dibujos o renders 3D.
- Los huecos grandes con forma de persona pueden rellenarse con una persona nueva; las manos y detalles finos pueden degradarse.
- El fondo puede derivar a lo largo del clip si no se proporciona un primer fotograma de referencia limpio.
- El video final es la salida completa del modelo, por lo que las areas fuera de la mascara pueden diferir ligeramente del original.
- Es la v1 de un proyecto personal y sigue siendo experimental.
- Licencia MiniMax H3 Community License Agreement: es necesario revisar sus terminos para uso comercial y cumplir el aviso NOTICE exigido para derivados de MiniMax H3.
- Riesgo de alucinacion visual en las regiones regeneradas: el contenido rellenado es plausible pero no verificado contra la realidad de la escena.

## Enlaces

- Hugging Face: https://huggingface.co/VoidEclipseAI/ReFrameVideo-LoRA
- ModelScope (mirror): https://modelscope.cn/models/VoidEclipseAI/ReFrameVideo-LoRA
- Repositorio ReFrameVideo: https://github.com/VoidEclipseAI/ReFrameVideo
- Guia de instalacion: https://github.com/VoidEclipseAI/ReFrameVideo/blob/main/docs/安装.md
- README del proyecto: https://github.com/VoidEclipseAI/ReFrameVideo#readme
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LoRA de aceleracion Pika H3 Flex: https://huggingface.co/Pika-Labs/Pika-H3-Flex
- Copia ComfyUI de MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
