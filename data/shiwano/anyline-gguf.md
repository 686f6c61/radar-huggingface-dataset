# shiwano/anyline-gguf

## Resumen

Anyline-gguf es una conversión al formato GGUF del detector de líneas MTEED (Multi-scale Thin Edge Detector) empleado por la herramienta Anyline, orientada a la extracción de lineart y detección de bordes en imágenes. El modelo original procede de TheMistoAI/MistoLine y ha sido convertido por el usuario shiwano para su uso con el motor de inferencia imaging.cpp, una implementación en C++ pensada para ejecutar modelos de visión de forma ligera.

No se trata de un modelo de lenguaje: es un modelo de visión especializado en generar mapas de líneas (lineart) a partir de imágenes de entrada, útil como preprocesado para pipelines de ControlNet, generación de ilustraciones o vectorización. Su relevancia radica en que permite ejecutar la detección de bordes sin dependencias de PyTorch ni GPU dedicada, gracias al formato GGUF y a una arquitectura de inferencia en C++.

El modelo se distribuye con pesos en precisión F32 y una arquitectura derivada de TEED, con modificaciones en las capas de convolución transpuesta para adaptarse a imaging.cpp. No se ha realizado reentrenamiento: los pesos son una transformación estructural del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MTEED (basada en TEED), red convolucional de detección de bordes |
| Parametros totales | 64.107 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada configurable de 64 a 1280 px en el lado corto) |
| Tipos de cuantizacion | F32 (único archivo publicado: anyline-f32.gguf) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | openrail++ (con restricciones de uso en Attachment A) |
| Formato de pesos | GGUF (generado desde MTEED.pth vía script de conversión de imaging.cpp) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de detección de bordes derivada de TEED (Thin Edge Detector), desarrollada por Xavier Soria et al. y adaptada por TheMisto.ai como MTEED (Multi-scale Thin Edge Detector) para la herramienta Anyline. La arquitectura procesa la imagen de entrada a múltiples escalas y produce un mapa de líneas finas, que el CLI de imaging.cpp combina con diferencias de desenfoque gaussiano para generar una imagen en escala de grises con líneas blancas sobre fondo negro.

La conversión realizada por shiwano sustituye las convoluciones transpuestas con stride 2 por cuatro fases de PixelShuffle y almacena todos los tensores en F32. No hubo reentrenamiento ni ajuste fino: se trata exclusivamente de una reestructuración de pesos para compatibilidad con la arquitectura `anyline` de imaging.cpp. El checkpoint original MTEED.pth se obtiene de TheMistoAI/MistoLine en la revisión `1d9d0b3d48b295cf70d80a0f839a3055672f8393`, y el script de conversión (`scripts/convert/anyline.py`) requiere PyTorch y NumPy.

## Capacidades

- Detección de bordes y extracción de lineart a partir de imágenes RGB.
- Generación de mapas de líneas finas (thin edges) mediante el detector MTEED.
- Combinación con diferencias de desenfoque gaussiano para reforzar contornos.
- Resolución de entrada configurable entre 64 y 1280 px en el lado corto (por defecto 1280 px).
- Salida en imagen PNG en escala de grises con líneas blancas sobre fondo negro.
- Ejecución mediante CLI de imaging.cpp sin dependencias de PyTorch en inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Preprocesado para ControlNet: el mapa de líneas generado por Anyline puede alimentar directamente un ControlNet de tipo lineart o canny en ComfyUI, permitiendo condicionar la generación de imágenes a la estructura de contornos de una referencia.
- Vectorización de ilustraciones: a partir del lineart extraído se pueden aplicar procesos de trazado (potrace u similares) para convertir bocetos rasterizados en vectores SVG editables.
- Limpieza y extracción de bocetos: separar las líneas de un dibujo escaneado del fondo y el color, obteniendo una capa de contornos limpia para retoque o coloreado posterior.
- Pipelines de animación 2D: extraer contornos consistentes fotograma a fotograma para asistir en la interpolación o el entintado automático de secuencias.
- Despliegue en entornos sin GPU: al ejecutarse con imaging.cpp en C++ y pesos GGUF, el modelo puede correr en CPU en máquinas sin CUDA, útil para servidores ligeros o aplicaciones de escritorio.
- Procesado por lotes de imágenes: el CLI permite invocar el modelo sobre directorios de imágenes con un comando, integrándose en scripts de automatización para generar mapas de líneas masivos.
- Integración en herramientas de diseño: como paso previo a la generación de ilustraciones con modelos de difusión, el lineart sirve de guía estructural para mantener la composición original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 64.107 parámetros en F32 el modelo es extremadamente pequeño (del orden de kilobytes), por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte de inferencia en imaging.cpp; no se especifican modelos concretos en la documentación.
- Cabe en GPU consumer: sí, por el tamaño reducido de los pesos.
- Opciones de despliegue: imaging.cpp (CLI `imaging-cli`), con builds que incluyan la arquitectura `anyline`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiwano/anyline-gguf | Detector de bordes (MTEED) en GGUF | 64.107 | Entrada 64-1280 px lado corto | openrail++ | Hugging Face (91 descargas) |
| TheMistoAI/MistoLine (MTEED.pth) | Detector de bordes original en PyTorch | no disponible | no disponible | openrail++ | Hugging Face |
| TEED (xavysp/TEED) | Detector de bordes de referencia | no disponible | no disponible | no disponible | GitHub |

La comparativa se limita a la familia TEED/MTEED, ya que no se dispone de datos de otros detectores de bordes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual (es un detector de bordes, no un modelo generativo de texto); puede producir falsos positivos o negativos en texturas complejas, aunque no se documentan métricas.
- Limitaciones de resolución: la entrada está acotada a un rango de 64 a 1280 px en el lado corto; fuera de ese rango no está soportada.
- Restricciones de licencia: openrail++ con restricciones de uso recogidas en el Attachment A de la licencia upstream; es obligatorio cumplirlas y transmitirlas a usuarios posteriores mediante un acuerdo exigible. Al redistribuir hay que incluir la licencia, mantener los avisos y marcar las modificaciones.
- Modificaciones en los pesos: la conversión altera la estructura (PixelShuffle en lugar de convoluciones transpuestas stride 2) sin reentrenamiento, por lo que el comportamiento puede diferir ligeramente del checkpoint original.
- Dependencia de build específica: requiere una compilación de imaging.cpp que incluya la arquitectura `anyline`; no funciona con otras herramientas GGUF genéricas como llama.cpp.
- Uso comercial: sujeto a las restricciones del Attachment A de openrail++; conviene revisarlas antes de integrar en productos comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/shiwano/anyline-gguf
- Modelo base: https://huggingface.co/TheMistoAI/MistoLine
- Checkpoint original MTEED.pth: https://huggingface.co/TheMistoAI/MistoLine/resolve/1d9d0b3d48b295cf70d80a0f839a3055672f8393/Anyline/MTEED.pth
- Repositorio imaging.cpp: https://github.com/shiwano/imaging.cpp
- ComfyUI-Anyline: https://github.com/TheMistoAI/ComfyUI-Anyline/tree/40d7b290fe829d50e4e12e7f34498c2d30913b53
- TEED (referencia arquitectónica): https://github.com/xavysp/TEED
- comfyui_controlnet_aux: https://github.com/Fannovel16/comfyui_controlnet_aux/tree/31f5a0558a8453ba1305d5fc10b4f75ed8f82b7c
