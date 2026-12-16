# PedroMarinhoDev/Kandinsky-SR-ComfyUI

## Resumen

Kandinsky-SR-ComfyUI es un repositorio de conversion de pesos que empaqueta los modelos de superresolucion de imagen y video de Kandinsky (Kandinsky 6.0 Video Super-Resolution 2.0 y Kandinsky ImageSR 2.0, ambos de kandinskylab) en ficheros safetensors individuales listos para los nodos nativos de ComfyUI que proporciona el nodo externo ComfyUI-KandinskySR. No es un modelo entrenado por PedroMarinhoDev: el autor repaqueta los pesos publicados por kandinskylab, manteniendo el dtype de referencia y anadiendo variantes cuantizadas en int8 con el metodo convrot.

El objetivo practico es facilitar el despliegue en ComfyUI: cada fichero lleva su arquitectura y ajustes en los metadatos, de modo que no hacen falta ficheros de configuracion ni una estructura de carpetas concreta. El repositorio ofrece reescalado de video x2, x2.25 y x4, y de imagen x2 y x4, con un pipeline de video-to-video para el caso de video.

Es relevante ahora porque la superresolucion generativa de video de alta fidelidad (hasta 4K a partir de 480p en 100 fotogramas) se ha vuelto viable en hardware de consumo con modelos destilados de dos pasos, y este paquete elimina la friccion de integrar los pesos en un flujo de trabajo de ComfyUI. El repositorio ocupa 27,4 GB y cuenta con 113 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo generativo de difusion para superresolucion; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | bf16 (dtype de referencia) e int8 mediante convrot (ficheros `int8_convrot`) |
| Idiomas soportados | no disponible (modelo de imagen y video, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (un fichero por modelo, con metadatos de arquitectura y ajustes) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna de los modelos de base. Se sabe que provienen de kandinskylab: Kandinsky 6.0 Video Super-Resolution 2.0 (variante destilada a dos pasos, en formato Diffusers) y Kandinsky ImageSR 2.0. La variante de video se distribuye como modelo destilado de dos pasos, lo que reduce el numero de evaluaciones del modelo por fotograma y permite procesar secuencias de cientos de fotogramas en tiempos razonables.

El trabajo de este repositorio es de empaquetado y cuantizacion, no de entrenamiento. Los pesos se mantienen en el dtype en que la referencia calcula (bf16) y se anaden variantes `int8_convrot` cuantizadas a int8. Cada fichero safetensors incorpora en sus metadatos la arquitectura y los ajustes necesarios, de modo que los nodos de ComfyUI-KandinskySR los cargan sin ficheros de configuracion externos. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre si hubo fases de ajuste fino con preferencias.

## Capacidades

- Superresolucion de video con factores de reescalado x2, x2.25 y x4, con preservacion de todos los fotogramas de origen cuando se introducen como frames (la entrada de video adelgaza fuentes por encima de 24 fps a 24 fps).
- Superresolucion de imagen con factores x2 y x4.
- Control de "creatividad" en el caso de imagen (valor 4 en los ejemplos de la model card), que regula el grado de sintesis de detalle.
- Modo `fast` en los ejemplos de video e imagen, que reduce el coste computacional.
- Modo de union de fotogramas `stitch` en pixeles para video, pensado para evitar costuras entre bloques procesados.
- Integracion nativa con ComfyUI mediante nodos del repositorio ComfyUI-KandinskySR, tambien disponible en Comfy Registry como `kandinsky-sr-native`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo de vision generative para reescalado.

## Casos de uso

- Restauracion de archivo audiovisual: reescalar material de baja resolucion (por ejemplo 480x270 a 1920x1080) manteniendo los 100 fotogramas de una secuencia a 25 fps; en el ejemplo de la model card se procesa en 69,1 s con una RTX 4090 y una RTX 3090.
- Mejora de video para redes sociales y publicacion: subir clips de 360x360 a 1440x1440 a 30 fps (180 fotogramas en 133,2 s en la configuracion citada) para contenido vertical de alta resolucion.
- Escalado de material rodado en camaras de baja resolucion para produccion 1440p o 4K: el ejemplo de 640x360 a 2560x1440 a 30 fps sobre 409 fotogramas se completa en 658,3 s con dos GPU.
- Ampliacion de fotografia de producto: reescalar una imagen de 1024x768 a 4096x3072 en 12,8 s en una RTX 4090, util para etiquetas y texto pequeno en packaging.
- Preparacion de imagenes para impresion o catalogos: ampliacion x4 de retratos y fotografia de moda (por ejemplo 800x1200 a 3200x4800 en 15,1 s) donde el detalle de tejidos y rostro es critico.
- Flujos de trabajo dentro de ComfyUI para artistas tecnicos: al cargar los safetensors directamente en la carpeta `models` de ComfyUI y usar los nodos de ComfyUI-KandinskySR, se pueden encadenar etapas de superresolucion con otros nodos del grafo sin scripts externos.
- Procesado por lotes en pipelines de postproduccion: la disponibilidad de variantes int8 convrot permite reducir huella de memoria en entornos con VRAM limitada, a costa de la fidelidad respecto a bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son tiempos de ejecucion medidos en los ejemplos de la model card, resumidos a continuacion:

| Caso | Entrada | Salida | Fotogramas / fps | Configuracion | Tiempo | Hardware |
|---|---|---|---|---|---|---|
| Video | 480x270 | 1920x1080 (x4) | 100 / 25 fps | `kandinsky6_vsr_2.0_distilled2steps_bf16`, `fast`, `stitch`, seed 42 | 69,1 s | RTX 4090 + RTX 3090 |
| Video | 360x360 | 1440x1440 (x4) | 180 / 30 fps | misma configuracion | 133,2 s | RTX 4090 + RTX 3090 |
| Video | 640x360 | 2560x1440 (x4) | 409 / 30 fps | misma configuracion | 658,3 s | RTX 4090 + RTX 3090 |
| Imagen | 800x1200 | 3200x4800 (x4) | n/a | `kandinsky_image_sr_2.0_bf16`, creatividad 4, `fast` | 15,1 s | RTX 4090 |
| Imagen | 1080x1480 | 4320x5920 (x4) | n/a | misma configuracion | 29,6 s | RTX 4090 |
| Imagen | 1024x768 | 4096x3072 (x4) | n/a | misma configuracion | 12,8 s | RTX 4090 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 27,4 GB y contiene varias variantes (bf16 e int8 convrot) para video e imagen; la variante int8 reduce la huella frente a bf16.
- GPU recomendadas: los ejemplos se han ejecutado con una RTX 4090 y una RTX 3090 en configuracion `second_gpu` para video. Para imagen, los tiempos citados corresponden a una unica RTX 4090.
- Cabe en GPU de consumo: si, segun los ejemplos publicados (RTX 4090 y RTX 3090). No se especifica si cabe en GPU con menos VRAM.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-KandinskySR (instalable con `comfy node install kandinsky-sr-native` o clonando el repositorio en `custom_nodes`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: derivados de los ejemplos anteriores. Para video, aproximadamente 0,69 s por fotograma en 480x270 a 1080p (100 fotogramas en 69,1 s), 0,74 s por fotograma en 360x360 a 1440p (180 fotogramas en 133,2 s) y 1,61 s por fotograma en 640x360 a 1440p (409 fotogramas en 658,3 s), siempre con RTX 4090 + RTX 3090. Para imagen, entre 12,8 s y 29,6 s por imagen x4 en RTX 4090 segun resolucion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio repositorio se compara visualmente con un reescalado bicubico (no generativo), que es la linea base usada en todos los ejemplos de la model card. No se han encontrado en la informacion disponible alternativas concretas de superresolucion generativa de video con las que establecer una comparativa numerica.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de fidelidad frente a la fuente; al ser un modelo generativo de superresolucion, puede sintetizar detalle inexistente en la imagen original (rostros, texto, texturas), lo que es especialmente relevante en contextos forenses o documentales.
- En video, la entrada de video del nodo adelgaza fuentes por encima de 24 fps a 24 fps; para conservar todos los fotogramas hay que introducirlos como frames en la entrada `images`.
- Los tiempos de video publicados requieren dos GPU (RTX 4090 + RTX 3090); no se documenta el rendimiento con una sola GPU.
- La cuantizacion int8 convrot puede degradar la calidad respecto a bf16; no se publican metricas comparativas entre ambas variantes.
- El repositorio es un empaquetado de terceros: la licencia MIT del paquete no sustituye a las condiciones de los modelos base de kandinskylab, que deben verificarse antes de uso comercial.
- No se especifican los idiomas ni el tratamiento de texto en imagen; el modelo no es de proposito general y no debe usarse para tareas de lenguaje.
- El repositorio ocupa 27,4 GB, por lo que la descarga y el almacenamiento requieren planificacion; la instruccion de descarga filtra solo por `*.safetensors`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PedroMarinhoDev/Kandinsky-SR-ComfyUI
- Nodos de ComfyUI: https://github.com/PedroMarinhoDev/ComfyUI-KandinskySR
- Modelo base de video: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Modelo base de imagen: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Organizacion kandinskylab: https://huggingface.co/kandinskylab
- Comfy Registry (paquete `kandinsky-sr-native`): no disponible como URL directa en la informacion proporcionada
