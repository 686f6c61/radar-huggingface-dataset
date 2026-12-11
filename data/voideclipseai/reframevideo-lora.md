# VoidEclipseAI/ReFrameVideo-LoRA

## Resumen

ReFrameVideo H3 LoRA es un adaptador de bajo rango (LoRA) desarrollado por VoidEclipseAI sobre el modelo de vídeo MiniMax H3, en su variante Ref2VA (referencia a vídeo/audio). Su funcion es convertir un montaje aproximado de un clip —con sujetos recolocados, escalados o eliminados y con las zonas vacias pintadas de gris RGB 128— en un vídeo final coherente, rellenando esos huecos con contenido de fondo que encaje con el plano y fundiendo los bordes de los sujetos movidos con su nuevo entorno.

El adaptador resuelve un problema concreto de los flujos de edicion de vídeo generativo: sin el, H3 tiende a interpretar el gris 128 como parte de la imagen y lo conserva o lo copia. El LoRA ensena al modelo base que ese gris significa "vacio, rellename", habilitando tareas de inpainting y outpainting de vídeo, cambios de relacion de aspecto y edicion por capas con linea de tiempo independiente por capa.

Es relevante ahora porque forma parte de ReFrameVideo, un proyecto personal de codigo abierto que combina este LoRA con un editor de vídeo por capas al estilo Photoshop e integracion directa con ComfyUI, y porque permite generar clips de unos 5 segundos en aproximadamente 4-5 minutos en una RTX 4090 usando solo 6 pasos con un LoRA de aceleracion. El repositorio acumula 2641 descargas y 45 likes desde su publicacion en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax H3 Ref2VA, modelo de difusion video-to-video |
| Parametros totales | no disponible (el repo pesa 0,8 GB en safetensors) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el modelo base se distribuye en int8 (`minimax_h3_ref2va_int8_convrot.safetensors`); el LoRA se distribuye en safetensors (precision no especificada) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (`license: other`) |
| Formato de pesos | safetensors (`ReFrameVideo-H3-LoRA-v1.safetensors`) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre MiniMax H3 en su variante Ref2VA, un modelo de generacion y edicion de video que acepta referencias visuales (`<Picture N>`) y video de referencia (`<Video 1>`) ademas de un prompt en formato de seis secciones propio de H3. El adaptador modifica los pesos del modelo base para que aprenda la convencion de enmascarado: las regiones pintadas de gris RGB 128 se tratan como areas a regenerar, no como contenido a preservar.

El entrenamiento se realizo sobre pares de entrada y salida preparados de la misma forma en que los genera la herramienta ReFrameVideo: un montaje aproximado como video base ruidoso, una mascara de redibujado por pixel (que cubre las zonas vacias mas una banda fina de mezcla) convertida a la rejilla latente de H3 mediante el nodo `ReframeH3InpaintMask`, y opcionalmente una imagen de primer fotograma o referencias de personaje. La model card no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La innovacion principal es la convencion de gris 128 como senal de relleno, junto con la capacidad de edicion por capa y por linea de tiempo que permite reescenificar un mismo plano con distintas interpretaciones (funcion denominada AI Reenact).

## Capacidades

- Edicion de video por inpainting: rellena las zonas vacias de un montaje con fondo o contenido de escena coherente con el plano circundante.
- Recolocacion y escalado de sujetos: mantiene a los sujetos movidos y funde sus bordes con el nuevo entorno.
- Cambio de relacion de aspecto (reframing) con regeneracion del contenido faltante.
- Edicion por capas con linea de tiempo independiente: cortar, mover, cambiar velocidad, congelar o invertir cada capa, rellenando lo eliminado.
- AI Reenact: generar varias interpretaciones de un mismo plano y personaje.
- Acepta imagen de primer fotograma de referencia opcional para estabilizar el fondo durante el clip.
- Acepta referencias de personaje y placas de fondo mediante `<Picture N>`.
- Integracion con ComfyUI mediante el node pack `ComfyUI-Reframe` y exportacion del grafo `workflow_api.json`.
- No dispone de comprension 3D real (limitacion declarada por el autor).

## Casos de uso

- Postproduccion de video generativo: partir de un montaje aproximado y obtener un clip final coherente, aprovechando que el LoRA rellena automaticamente los huecos dejados por los cortes y recolocaciones.
- Cambio de formato para redes sociales: adaptar un clip de 16:9 a vertical u otras relaciones de aspecto regenerando el contenido de los margenes, con resolucion de 768p en el lado corto (por ejemplo 1344x768 en 16:9).
- Edicion de planos con reescenificacion: usar AI Reenact para generar varias tomas de un mismo personaje y plano con interpretaciones distintas, util en prototipado de storyboards o pruebas de vestuario.
- Limpieza de elementos no deseados: eliminar objetos o personas de un plano pintando las zonas de gris 128 y dejando que el LoRA reconstruya el fondo.
- Flujos de trabajo en ComfyUI: integrar el adaptador en pipelines existentes mediante el nodo de mascara y el grafo exportado, con 6 pasos y un LoRA de aceleracion para iterar rapido.
- Prototipado de VFX en pequeno estudio: generar placas de fondo y rellenos de escena en una RTX 4090 en 4-5 minutos por clip de 5 segundos, sin necesidad de infraestructura de datacenter.
- Investigacion en edicion de video: estudiar convenciones de enmascarado (gris 128) y su efecto en modelos de difusion video-to-video como caso reproducible con licencia comunitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta un dato de rendimiento practico: en una RTX 4090, un clip de aproximadamente 5 segundos tarda entre 4 y 5 minutos con 6 pasos, resolucion 768p y el LoRA de aceleracion Pika H3 Flex a intensidad 1.0.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base se ofrece en int8 y el LoRA ocupa 0,8 GB, por lo que se requiere cargar MiniMax H3 completo ademas del adaptador.
- GPU recomendada segun el autor: RTX 4090, con la que un clip de ~5 s se genera en 4-5 minutos.
- Cabe en GPU de consumo: si, al menos en RTX 4090 con el modelo base en int8.
- Opciones de despliegue: ComfyUI (via ReFrameVideo o grafo propio), con el node pack `ComfyUI-Reframe` para la mascara latente.
- Configuracion recomendada: modelo base `minimax_h3_ref2va_int8_convrot.safetensors`, LoRA ReFrameVideo a 1.0, LoRA de aceleracion `pika_h3_flex_ref2va_v1_bf16.safetensors` a 1.0, 6 pasos, 768p.
- Latencia y throughput: aproximadamente 4-5 minutos por clip de 5 segundos en RTX 4090; no se dispone de datos para otras GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros adaptadores o modelos de edicion de video comparables en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no tiene comprension 3D real, lo que puede producir inconsistencias de perspectiva en movimientos de camara o cambios de punto de vista.
- Sin imagen de primer fotograma de referencia, el fondo puede derivar a lo largo del clip; se recomienda aportar un primer fotograma limpio.
- Los resultados son mejores cuando la entrada coincide exactamente con el formato de ReFrameVideo: zonas vacias en RGB 128 exacto y mascara almacenada sin perdida (por ejemplo `.mov` codificado en PNG) para que el valor 255 se preserve.
- La mascara debe convertirse a la rejilla latente de H3 con el nodo especifico; usar otra conversion puede degradar el resultado.
- Licencia MiniMax H3 Community License Agreement: es una licencia "other" con terminos propios; es obligatorio incluir el fichero `NOTICE` en las obras derivadas. Conviene revisar el texto completo antes de uso comercial.
- Riesgo de alucinacion visual: el relleno generado puede introducir elementos incoherentes con la escena original en zonas grandes o ambiguas.
- No se dispone de informacion sobre sesgos demograficos, idiomas soportados ni evaluaciones de seguridad.
- El proyecto es un proyecto personal de codigo abierto; la estabilidad y el soporte a largo plazo no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/VoidEclipseAI/ReFrameVideo-LoRA
- Repositorio GitHub de ReFrameVideo: https://github.com/VoidEclipseAI/ReFrameVideo
- Changelog: https://github.com/VoidEclipseAI/ReFrameVideo/blob/main/CHANGELOG.md
- Guia de instalacion: https://github.com/VoidEclipseAI/ReFrameVideo/blob/main/docs/安装.md
- Mirror en ModelScope: https://modelscope.cn/models/VoidEclipseAI/ReFrameVideo-LoRA
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LoRA de aceleracion Pika H3 Flex: https://huggingface.co/Pika-Labs/Pika-H3-Flex
- Copia ComfyUI de MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
