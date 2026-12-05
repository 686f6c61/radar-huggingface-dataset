# Ray1239/clipwright-0.8b

## Resumen

Clipwright 0.8B (V2) es un modelo de lenguaje especializado en la ejecución de tareas de procesamiento multimedia de principio a fin. Lo desarrolla el usuario Ray1239 y se construye como un adaptador LoRA sobre el modelo base Qwen3.5-0.8B, con un total de 772.845.888 parámetros. Su función es traducir peticiones en lenguaje natural a comandos reales de ffmpeg, ffprobe, ImageMagick, SoX y ExifTool, ejecutarlos en un entorno aislado, leer los resultados y devolver los ficheros generados.

La relevancia del modelo reside en su enfoque de entrenamiento: los 8.728 ejemplos del dataset (7.154 de un solo paso y 1.574 de varios pasos) fueron ejecutados sobre ficheros reales y su salida se verificó antes de incorporarlos. Esto lo diferencia de aproximaciones puramente sintácticas y le permite alcanzar un 91% de acierto en tareas de un solo paso según la evaluación del autor, frente al 35% de un modelo de control con la misma receta pero datos públicos.

El modelo se distribuye con pesos en formato GGUF (Q8_0, 834 MB) y como adaptador PEFT en safetensors, e incluye el prompt de sistema y el esquema de la herramienta `run` en formato de función de OpenAI. Está pensado para integrarse en pipelines de automatización de medios mediante llama.cpp, con una ventana de contexto de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B) con adaptador LoRA (r32, alpha 64, todas las capas lineales) |
| Parametros totales | 772.845.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en llama.cpp con `-c 32768`) |
| Tipos de cuantizacion | Q8_0 (GGUF publicado); el adaptador permite otras cuantizaciones al fusionarse con el base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF (Q8_0 fusionado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. El adaptador emplea rango 32, alpha 64 y se aplica a todas las capas lineales, lo que representa el 2,8% de los pesos. El entrenamiento consistió en una época sobre 8.728 ejemplos (7.154 de un solo paso y 1.574 de varios pasos), ejecutado en una GPU Colab L4 durante 2 horas y 12 minutos. La innovación principal no está en la arquitectura, sino en la metodología de datos: cada ejemplo fue ejecutado sobre ficheros reales y su salida se comprobó antes de conservarlo, lo que produce un corpus verificado funcionalmente.

El modelo opera con un bucle de agente: recibe una petición y una lista de ficheros de entrada, emite llamadas a la herramienta `run(cmd, foreach)`, el orquestador las ejecuta en un sandbox con entradas en `in/` (solo lectura) y salidas en `out/`, y devuelve el resultado como mensaje de herramienta en JSON con `exit_code`, `stdout` o `error`. El bucle continúa hasta que el modelo deja de invocar la herramienta. Está entrenado con la sintaxis de ffmpeg 8.

## Capacidades

- Generación de comandos de ffmpeg y ffprobe para transcodificación, recorte, cambio de resolución, extracción de audio y generación de miniaturas o GIFs.
- Procesamiento de imágenes con ImageMagick (redimensionado, conversión de formato, composición).
- Procesamiento de audio con SoX (normalización, conversión de frecuencia de muestreo, ajuste de volumen).
- Manipulación de metadatos con ExifTool (lectura y escritura de etiquetas EXIF).
- Ejecución de tareas de varios pasos encadenando llamadas a la herramienta `run`.
- Tool calling en formato de función de OpenAI, con esquema publicado en `tool.json`.
- Razonamiento multi-paso dentro de un bucle de agente con verificación mediante ffprobe.
- Capacidad multilingüe: no disponible.
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Generación automática de miniaturas y previews: el modelo recibe la descripción de un vídeo y produce el comando ffmpeg para extraer un fotograma o crear un GIF de duración concreta, verificando dimensiones y códec de salida.
- Normalización de audio en lote: a partir de una lista de ficheros con sus propiedades (frecuencia, canales, duración), genera comandos SoX y ffmpeg para igualar loudness y formato de salida en un pipeline de publicación.
- Conversión de formatos para distribución: transcodificación de vídeo H.264 a otros códecs o resoluciones con parámetros de calidad controlados, adecuado para plataformas que exigen especificaciones concretas.
- Limpieza y estandarización de metadatos: uso de ExifTool para eliminar o reescribir etiquetas EXIF en lotes de imágenes antes de publicarlas, con verificación posterior de los cambios.
- Automatización de tareas de accesibilidad: extracción de pistas de subtítulos o generación de versiones con pista de audio alternativa mediante comandos encadenados.
- Integración en pipelines de CI/CD de medios: el modelo actúa como capa de traducción entre una interfaz conversacional y comandos de shell verificables, lo que permite automatizar tareas repetitivas de postproducción con validación de salida.
- Asistente para operadores noveles: dado que devuelve comandos reales y sus resultados, sirve como herramienta de aprendizaje y borrador de comandos que el operador puede revisar antes de ejecutar en producción.

## Benchmarks y rendimiento

Evaluación del autor con decodificación greedy, una ejecución por tarea e intervalos de Wilson al 95% entre corchetes. Las puntuaciones se obtienen ejecutando los comandos del modelo y comprobando los ficheros de salida (duración, dimensiones, códecs, loudness, tamaño y metadatos).

| Modelo | Un solo paso (850) | Solo ffmpeg (542) | Varios pasos (100) | Escritas a mano (45) |
|---|---|---|---|---|
| Qwen3.5-0.8B base | 3%* | 2%* | 0% | 4% |
| V1: Qwen2.5-Coder-7B + datos públicos burak29 | 46% [43–50] | 54% | 14% [9–22] | 69% [54–80] |
| Control: Qwen3.5-0.8B + datos burak29, misma receta | 35% [32–38] | 34% | 2% [1–7] | 47% [33–61] |
| **Clipwright 0.8B (V2)** | **91%** [88–92] | **87%** | **46%** [37–56] | 67% [52–79] |

\* Muestra aleatoria de 100 de las 850 tareas. La mejora del modelo frente al control es significativa en un solo paso y varios pasos (test exacto pareado, p < 1e-11).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con la cuantización Q8_0 (834 MB de pesos más overhead de contexto); en fp16 el modelo base ronda los 1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q8_0; A100, H100 o RTX 4090 no son necesarias y ofrecen margen sobrado para contextos largos o lotes.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de plantilla Jinja (`--jinja`); el adaptador PEFT puede cargarse sobre Qwen3.5-0.8B con las librerías de Hugging Face. vLLM, TGI y Ollama no están documentados en la información disponible.
- Latencia y throughput: no disponibles. El entrenamiento en una L4 requirió 2 h 12 min para una época, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Un solo paso | Varios pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Clipwright 0.8B (V2) | 772.845.888 | 32.768 | 91% | 46% | Apache 2.0 | Hugging Face (GGUF y PEFT) |
| V1: Qwen2.5-Coder-7B + burak29 | 7B | No disponible | 46% | 14% | No disponible | Hugging Face (mohammed-usmani/ffmpeg-model) |
| Control: Qwen3.5-0.8B + burak29 | 0,8B | No disponible | 35% | 2% | No disponible | No disponible |
| Qwen3.5-0.8B base | 0,8B | No disponible | 3% | 0% | No disponible | Hugging Face (Qwen/Qwen3.5-0.8B) |

La comparativa se limita a los modelos incluidos en la evaluación del autor; no se dispone de datos de otros especialistas en ffmpeg o automatización de medios.

## Limitaciones y advertencias

- Los conjuntos de test de un solo paso y varios pasos son filas reservadas de los mismos generadores que los datos de entrenamiento, lo que favorece al modelo. En 45 peticiones escritas a mano que ningún modelo vio, empata con el V1 de 7B (67% frente a 69%) y resuelve 0 de las 5 tareas que piden varias salidas.
- Las peticiones poco frecuentes son débiles: ante una petición de acelerar un vídeo y subir el tono de voz a la vez, mantuvo el tono sin cambios, rompió la tasa de fotogramas e informó de éxito.
- La autocomprobación ejecuta ffprobe pero no compara de forma fiable el resultado con la petición; es necesario verificar las salidas manualmente.
- Está entrenado con la sintaxis de ffmpeg 8; versiones anteriores pueden producir comandos incompatibles.
- Ejecuta comandos de shell reales: debe desplegarse en un sandbox con `in/` de solo lectura y `out/` como único destino de escritura.
- No se dispone de información sobre sesgos, cobertura idiomática ni comportamiento fuera del dominio multimedia.
- Licencia Apache 2.0, que permite uso comercial; sin embargo, el modelo base Qwen3.5-0.8B debe verificarse por separado para confirmar la compatibilidad de licencias en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ray1239/clipwright-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- V1 del autor (ffmpeg-model): https://huggingface.co/mohammed-usmani/ffmpeg-model
