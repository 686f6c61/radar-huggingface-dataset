# wang410922/ComfyUI-FPS-Converter

## Resumen

FPS Converter (RIFE) es un nodo personalizado para ComfyUI que permite convertir la tasa de fotogramas de vídeos o secuencias de imágenes desde cualquier FPS de origen a un FPS objetivo, con un preset por defecto de 24 a 30 FPS. Lo desarrolla el usuario wang410922 y se distribuye con licencia MIT. No se trata de un modelo de lenguaje, sino de una herramienta de interpolación de fotogramas basada en la arquitectura RIFE (Real-time Intermediate Flow Estimation).

El problema que resuelve es la conversión de FPS con factores no enteros (como 1,25x en el caso 24 a 30), un escenario en el que la duplicación simple de fotogramas produce saltos y artefactos. La herramienta combina una reasignación de marcas temporales con interpolación RIFE en timesteps arbitrarios, generando fotogramas intermedios reales en posiciones no enteras y manteniendo la duración original del clip.

Es relevante para flujos de posproducción y generación de vídeo con IA dentro de ComfyUI, donde es habitual partir de material a 24 FPS y necesitar entregables a 30 o 60 FPS. Incluye además un nodo de procesamiento secuencial por lotes que lee varios clips de una carpeta, los interpola de forma independiente y los concatena en una sola secuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RIFE (Real-time Intermediate Flow Estimation), versiones 4.7 y 4.17 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (herramienta de interpolacion de video) |
| Tipos de cuantizacion | no disponible; el nodo expone dtype float16, bfloat16 y float32 |
| Idiomas soportados | zh, en (documentacion e interfaz) |
| Licencia | MIT |
| Formato de pesos | .pth (checkpoints de PyTorch) |

## Arquitectura y entrenamiento

El componente central es RIFE, una red neuronal diseñada para estimar flujos intermedios entre dos fotogramas consecutivos y sintetizar el fotograma intermedio a partir de ellos. El nodo utiliza las variantes rife49.pth (4.7, opcion por defecto por su equilibrio entre velocidad y calidad), rife47.pth (4.7, version anterior) y rife417.pth (4.17, rama alternativa). Los pesos se descargan automaticamente en el primer uso desde los GitHub Releases de Fannovel16/ComfyUI-Frame-Interpolation hacia ComfyUI/models/rife/.

La innovacion del nodo no reside en el modelo de interpolacion, sino en la capa de orquestacion temporal: en lugar de duplicar fotogramas para alcanzar un multiplo entero, calcula la posicion de cada fotograma objetivo en la linea temporal de origen mediante pos = j / 1,25 y, cuando esa posicion cae en un instante no entero, invoca a RIFE para generar un fotograma intermedio real. El numero de fotogramas de salida se calcula como (N-1)*1,25+1, alineando primero y ultimo fotograma para preservar la duracion. No se dispone de informacion sobre el dataset de entrenamiento de los pesos RIFE en la documentacion proporcionada.

## Capacidades

- Conversion de FPS con factores no enteros (por ejemplo 24 a 30, factor 1,25), con fotogramas intermedios generados por RIFE en lugar de duplicados.
- Conversion a factores enteros y otros valores mediante el nodo de FPS arbitrario (30 a 60, 24 a 60, etc.).
- Entrada unificada como batch de tipo IMAGE, lo que permite usar tanto archivos de video (via VHS_LoadVideo) como secuencias de imagenes.
- Salida de un puerto output_fps (entero) para conectar directamente al frame_rate de Video Combine y garantizar la reproduccion correcta.
- Procesamiento secuencial por lotes de varios clips desde una carpeta, con ordenacion natural por nombre de archivo, limite de clips y limite de segundos por clip.
- Unificacion automatica de resolucion cuando los clips del lote tienen dimensiones distintas.
- Opciones de calidad y rendimiento: ensemble (activado por defecto), fast_mode, batch_size, scale_factor y limpieza de cache cada N fotogramas.
- Soporte de precision float16, bfloat16 y float32 segun la GPU disponible.

## Casos de uso

- Estandarizacion de entregables a 30 FPS: material generado o descargado a 24 FPS se convierte con el preset 24 a 30 sin alterar la duracion, usando el puerto output_fps para fijar el frame_rate de exportacion.
- Generacion de video con IA en ComfyUI: los pipelines que producen animaciones a 24 FPS pueden elevarse a 30 o 60 FPS antes del montaje final, mejorando la fluidez percibida sin regenerar el material.
- Conversion a 60 FPS para contenido de movimiento rapido: con el nodo de FPS arbitrario se interpola de 30 a 60 o de 24 a 60, util en clips de deporte, gameplay o animacion.
- Procesamiento por lotes de una carpeta de clips: el nodo SequentialVideoBatch lee varios videos, los interpola de forma independiente y los concatena en una secuencia larga, reutilizando el modelo cargado una sola vez.
- Restauracion de fluidez en material de archivo: secuencias antiguas o de baja cadencia se interpolan a una tasa moderna manteniendo la duracion original, util para remasterizaciones.
- Previsualizacion y prototipado de animacion: animadores que trabajan a 24 FPS pueden revisar como se comporta el movimiento a 30 FPS antes de comprometerse con la produccion final.
- Integracion en flujos de posproduccion dentro de ComfyUI: al ser un nodo nativo del grafo, la conversion puede encadenarse con otros nodos de imagen y video sin salir de la interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica; la documentacion indica que float16 es la opcion que menos memoria consume y que batch_size=1 es la configuracion mas estable.
- GPU recomendadas: NVIDIA Ampere (serie 30) o superior para usar bfloat16; para float32 se recomienda hardware mas antiguo o busqueda de maxima calidad.
- Cabe en GPU de consumo: si, segun la propia guia de solucion de problemas, que sugiere reducir batch_size, desactivar ensemble y bajar scale_factor a 0,5 en escenarios de poca VRAM.
- Opciones de despliegue: exclusivamente como nodo de ComfyUI dentro de custom_nodes, con dependencias de torch, torchvision, numpy y einops.
- Latencia y throughput: no disponibles; dependen del numero de fotogramas, la resolucion, el dtype y el estado de ensemble y fast_mode.

## Comparativa con modelos similares

| Herramienta | Tipo | Factores no enteros | Licencia | Integracion |
|---|---|---|---|---|
| FPS Converter (RIFE) | Nodo ComfyUI sobre RIFE | Si (24 a 30, 1,25x) | MIT | Nativa en ComfyUI |
| ComfyUI-Frame-Interpolation (Fannovel16) | Paquete de nodos ComfyUI con varios modelos (RIFE, FILM, GMFSS) | Depende del nodo | Segun componente | Nativa en ComfyUI |
| FFmpeg minterpolate | Filtro de linea de comandos con interpolacion por movimiento | Si | LGPL/GPL segun build | Fuera de ComfyUI, via CLI |

## Limitaciones y advertencias

- La calidad de la interpolacion depende del modelo RIFE subyacente; en movimientos muy rapidos o con oclusiones pueden aparecer artefactos, y la documentacion recomienda desactivar fast_mode en esos casos.
- El nodo no genera audio; solo manipula la secuencia de fotogramas, por lo que la sincronizacion con pistas de audio debe gestionarse en otra parte del flujo.
- La descarga automatica de pesos puede fallar; en ese caso es necesario colocar manualmente los archivos .pth en ComfyUI/models/rife/.
- El procesamiento secuencial por lotes limita por defecto a 3 clips y 5 segundos por clip, valores que hay que ajustar para material mas largo.
- La interfaz y la documentacion estan en chino e ingles; no hay traduccion oficial al castellano.
- No se dispone de informacion sobre sesgos, tasas de error o evaluaciones cuantitativas de calidad de la interpolacion en la documentacion proporcionada.
- La licencia MIT permite uso comercial, pero conviene verificar por separado la licencia de los pesos RIFE descargados desde el repositorio de Fannovel16.

## Enlaces

- Hugging Face: https://huggingface.co/wang410922/ComfyUI-FPS-Converter
- Repositorio de origen de los pesos RIFE: https://github.com/Fannovel16/ComfyUI-Frame-Interpolation
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
