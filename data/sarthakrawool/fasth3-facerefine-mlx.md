# SarthakRawool/FastH3-FaceRefine-MLX

## Resumen

FastH3 FaceRefine-MLX es un adaptador de refinado facial para el modelo de generacion de video-audio MiniMax H3, empaquetado para Apple Silicon mediante la libreria MLX. Lo desarrolla SarthakRawool y se apoya en su modelo base FastH3-8-Step-V2-MLX-4bit-LowMem, una destilacion de 8 pasos de MiniMax H3. El problema que resuelve es concreto: FastH3 genera caras pequenas (una persona en plano medio, con la cara ocupando aproximadamente un quinto del alto del fotograma) con ojos y dientes borrosos o deformados. Este adaptador redibuja unicamente la region facial a 512x512 usando el propio modelo y la recompone sobre el mismo clip.

Tecnicamente no es un modelo generativo independiente, sino una rutina de inferencia que combina deteccion facial con Apple Vision, recorte estabilizado, codificacion con el VAE de video de MiniMax H3 y un paso de denoising parcial reinyectando ruido sobre un paso tardio de FastH3. El audio del clip permanece fijo, de modo que la sincronizacion labial se conserva. El resultado es una mejora de detalle facial local sin alterar el resto del fotograma.

Es relevante para desarrolladores que trabajan con generacion de video local en Mac: demuestra una tecnica de refinado por regiones sobre un modelo de difusion de video ya destilado, con cifras de tiempo y memoria medidas, y con una restriccion territorial de licencia que condiciona fuertemente su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de refinado facial sobre modelo de difusion de video MiniMax H3 (destilado a 8 pasos); no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana temporal de 17 fotogramas por chunk, clips de 17n+5 fotogramas, por defecto 124) |
| Tipos de cuantizacion | 4-bit (modelo base); VAE en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-community (licencia "other"); restringida fuera de UE, Reino Unido, Corea del Sur y EE. UU. |
| Formato de pesos | MLX (libreria mlx); repo de 0.0 GB, el codigo se ejecuta contra el modelo base |
| Resolucion de trabajo | Recorte facial 512x512 (por defecto) o 768x768; clip de salida 640x352 o 1280x704 con `--x2` |
| Duracion de clip | 17n+5 fotogramas (por defecto 124, unos 5,2 s) |
| Pasos de refinado | 1 (nivel de ruido 0,59), 2 (0,77) o 3 (0,86, no ofrecido) |
| Dependencias | Apple Silicon, Python 3.11+, ffmpeg, Xcode command line tools, Shuttrr engine (MIT) 0.4.1+ |

## Arquitectura y entrenamiento

El adaptador no entrena pesos nuevos de generacion: es una pipeline de inferencia sobre FastH3, la version destilada a 8 pasos de MiniMax H3 en 4-bit para MLX. El flujo tiene cuatro etapas. Primero localiza la cara en cada fotograma con Apple Vision y suaviza su posicion en el tiempo para extraer un recorte cuadrado estable de 2,5 veces la altura de la cara. Despues redimensiona el clip recortado a 512x512 y lo codifica con el VAE de video de MiniMax H3 en bfloat16, con teselas de 128 px y un chunk de 17 fotogramas cada vez para mantener baja la memoria. A continuacion reinyecta ruido sobre uno de los pasos tardios de FastH3 y hace denoising desde ahi con el mismo prompt, manteniendo fijos los latentes de audio para que la boca siga siguiendo las mismas palabras. Por ultimo decodifica, iguala el color dentro de la cara y la pega de vuelta bajo un ovalo suave que cubre solo la region facial.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO. La innovacion destacable es el refinado por regiones sobre un modelo ya destilado: en lugar de regenerar el clip completo, se reutiliza un paso tardio del propio sampler para recuperar detalle local. El autor documenta que un LoRA de realismo (MiniMax-H3 Realism-People de fal, fuerza 0,8, trigger `r34l1sm`) no aporto mejora en este tamano de cara, con 121 s frente a 119 s del trigger solo, porque fue entrenado sobre MiniMax H3 completo y no sobre el FastH3 de 8 pasos. El paso de refinado se omite automaticamente si no se detecta cara en suficientes fotogramas, si la cara ya es grande o si no hay memoria libre.

## Capacidades

- Generacion de video texto-a-video con audio sincronizado (pipeline text-to-video / text-to-audio-video) a traves del modelo base FastH3.
- Refinado facial selectivo: redibuja ojos, dientes e iris en caras pequenas sin tocar el resto del fotograma.
- Preservacion de audio y sincronizacion labial: los latentes de audio se mantienen fijos durante el refinado.
- Deteccion y seguimiento facial con Apple Vision, con suavizado temporal de la posicion.
- Ajuste de color local dentro de la cara para integrar el recorte con el fotograma original.
- Control de intensidad del refinado mediante pasos (1 o 2) y tamano de recorte (512 o 768).
- Decodificador de detalle 2x opcional (`--x2`) que sube el clip de 640x352 a 1280x704.
- Escritura opcional del clip sin refinar (`--keep-before`) para comparacion.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM; es una herramienta de postproceso de video.

## Casos de uso

- Produccion de video generativo con personas en plano medio: el modelo base tiende a dibujar caras borrosas cuando ocupan un quinto del fotograma; este adaptador recupera ojos y dientes en esos planos sin regenerar el clip completo, lo que permite publicar tomas que de otro modo se descartarian.
- Doblaje y contenido con sincronizacion labial: al mantener fijos los latentes de audio, el refinado respeta la boca siguiendo las mismas palabras, util para clips con voz generada o locucion.
- Iteracion rapida en local sobre Apple Silicon: un Mac de 16 GB puede generar y refinar un clip de 640x352 en unos 71 s de refinado con pico de 4,6 GB, lo que permite probar prompts y semillas sin depender de GPU en la nube.
- Postproceso por lotes de bibliotecas de clips: el script hace el clip y lo refina en una sola ejecucion, con opcion de conservar la version sin refinar, adecuado para pipelines que generan varias tomas y eligen la mejor.
- Prototipado de tecnicas de refinado por regiones: sirve como referencia para implementar inpainting local sobre modelos de difusion de video destilados, reutilizando pasos tardios del sampler.
- Demos y presentaciones en hardware de consumo: con un Mac Studio M5 Max de 64 GB y el modelo 4-bit streameado desde SSD, el clip completo con refinado se produce en 207 s con pico de 4,5 GB, viable para demostraciones en directo.
- Integracion en la app Shuttrr: el autor anuncia Face fix como ajuste integrado (activado por defecto donde cabe, con opcion "Stronger" en Advanced) en la siguiente version.

## Benchmarks y rendimiento

El autor publica mediciones de tiempo y memoria, no de calidad objetiva. Medidas en un Mac Studio M5 Max (64 GB), FastH3 4-bit streameado desde SSD, clip de 124 fotogramas (5,2 s), cara de unos 133 px de alto en fotograma de 1280x704, con otra aplicacion (servidor LLM) ocupando unos 51 GB durante toda la prueba.

| Configuracion de refinado | Tiempo extra | Memoria pico (MLX) |
|---|---|---|
| Recorte 512, 1 paso (por defecto) | 79 s (72-86 s en 4 ejecuciones) | 4,5 GB |
| Recorte 512, 2 pasos ("stronger") | 84 s | 4,7 GB |
| Recorte 768, 1 paso | 168 s | 8,1 GB |
| Recorte 768, 2 pasos | 198 s | 8,5 GB |

Desglose del tiempo con recorte 512 y 1 paso: deteccion facial 2 s, codificacion del recorte 38-46 s, paso de redibujado 11-14 s, decodificacion 19-26 s. El clip completo con refinado mediante `fasth3_face_refine.py` tarda 207 s con pico de 4,5 GB; el refinado no eleva el pico propio del clip. El swap se mantuvo plano en todas las ejecuciones. En Macs de 16 GB, simulado limitando MLX a 10,5 GB, un clip de 640x352 (cara de 67 px) se refino en 71 s con pico de 4,6 GB y swap plano; en un MacBook M5 de 10 nucleos el autor estima unos minutos, sin medicion real.

No se han publicado resultados de benchmarks de calidad (FVD, CLIP score, metricas faciales) en la informacion disponible.

## Requisitos de hardware

- Apple Silicon obligatorio (MLX). No hay soporte para CUDA ni ROCm.
- Memoria recomendada: 16 GB o mas. El recorte 512 necesita unos 4,8 GB mas margen; el recorte 768 sube a 8,1-8,5 GB.
- El decodificador 2x (`--x2`) anade unos 3 GB adicionales para salida a 1280x704.
- Medicion de referencia en Mac Studio M5 Max de 64 GB; en Macs de 16 GB el autor simulo el limite capando MLX a 10,5 GB.
- Otros chips de la serie M deberian funcionar segun el autor, pero no se han cronometrado.
- Despliegue: script `fasth3_face_refine.py` del repo, con el motor Shuttrr (`shutter-engine[mlx]`, MIT, version 0.4.1 o superior, instalable desde git en la version v0.4.2). Requiere Python 3.11+, ffmpeg y las command line tools de Xcode para el helper de seguimiento facial.
- No aplica vLLM, llama.cpp, Ollama ni TGI: es un pipeline de difusion de video sobre MLX.
- Throughput medido: clip de 5,2 s con refinado en 207 s totales; el refinado anade 79 s en la configuracion por defecto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastH3 FaceRefine-MLX (este) | Adaptador de refinado facial sobre difusion de video, MLX | no disponible | Clips de 17n+5 fotogramas (124 por defecto, 5,2 s) | minimax-h3-community, restringida fuera de UE/UK/Corea del Sur/EE. UU. | Hugging Face, Apple Silicon |
| FastH3-8-Step-V2-MLX-4bit-LowMem | Modelo base de video-audio destilado a 8 pasos, 4-bit, MLX | no disponible | Clips de 17n+5 fotogramas | minimax-h3-community | Hugging Face, Apple Silicon |
| MiniMax H3 (completo) | Modelo de difusion de video-audio | no disponible | no disponible | minimax-h3-community | No disponible en este contexto |
| MiniMax-H3 Realism-People LoRA (fal) | LoRA de realismo sobre MiniMax H3 | no disponible | no disponible | no disponible | fal; probado sin mejora en caras pequenas segun el autor |

No se dispone de datos de parametros ni de rendimiento comparativo de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion territorial de licencia: MiniMax H3 solo esta licenciado fuera de la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos. No se deben descargar ni usar los trabajos de MiniMax H3, incluidos los pesos de FastH3 que ejecuta este codigo, en esos territorios. Esto afecta directamente a Espana (UE).
- Disenado para caras pequenas: si la cara ya es grande para el recorte, el refinado se omite; no mejora primeros planos.
- Solo procesa una cara, la mas grande del fotograma; caras muy giradas respecto a la camara pueden no detectarse en suficientes fotogramas y provocar que se omita el paso.
- Con 2 pasos la cara puede cambiar ligeramente (anade maquillaje y contraste); con 3 pasos el sujeto empieza a transformarse en otra persona, por lo que no se ofrece.
- El refinado no puede aplicarse a un clip generado en otro sitio: necesita los latentes de audio del propio clip, por lo que debe ejecutarse en la misma pasada que la generacion.
- Probado en un solo Mac (M5 Max) y con limites de 16 GB simulados; otros chips M no estan cronometrados y el rendimiento en MacBook de 10 nucleos es una estimacion, no una medicion.
- Riesgo de artefactos o cambios de identidad en la region facial si se fuerza la intensidad; el autor recomienda 1 paso por defecto.
- No hay informacion sobre sesgos demograficos del modelo base ni sobre su comportamiento con distintos tonos de piel, edades o generos.
- No hay datos publicados de calidad objetiva; las cifras disponibles son solo de tiempo y memoria.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB: es codigo que depende del modelo base descargado aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SarthakRawool/FastH3-FaceRefine-MLX
- Modelo base: https://huggingface.co/SarthakRawool/FastH3-8-Step-V2-MLX-4bit-LowMem
- Repositorio del motor Shuttrr: https://github.com/sarthakrawool/shuttrr
- Version del motor usada: https://github.com/sarthakrawool/shuttrr/tree/v0.4.2
- Video comparativo (antes/despues): https://huggingface.co/SarthakRawool/FastH3-FaceRefine-MLX/resolve/main/media/side_by_side.mp4
- Video de primer plano facial: https://huggingface.co/SarthakRawool/FastH3-FaceRefine-MLX/resolve/main/media/face_closeup.mp4
- Imagen de caras antes/despues: https://huggingface.co/SarthakRawool/FastH3-FaceRefine-MLX/blob/main/media/faces.jpg
- Licencia: https://huggingface.co/SarthakRawool/FastH3-FaceRefine-MLX/blob/main/LICENSE
