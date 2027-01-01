# Svithjod/LoFT

## Resumen
LoFT (Looped Foundation Transformer for Video Geometry) es un modelo de vision por computador desarrollado por Horizon Robotics (publicado en el repositorio Svithjod/LoFT en Hugging Face) que reconstruye geometria 3D a partir de video RGB ordenado. Resuelve el problema de estimacion conjunta de profundidad y pose de camara en secuencias de video, tarea clave para reconstruccion 3D, robotica y percepcion visual. El modelo se distribuye como checkpoint de PyTorch (`checkpoint.pt` + `config.json`) bajo licencia Apache 2.0, con un tamano de repositorio de 4,1 GB, lo que sugiere un modelo de cientos de millones o miles de millones de parametros (el dato exacto no esta disponible en la informacion proporcionada). Su relevancia radica en que unifica profundidad, pose y reconstruccion geometrica en un unico transformer con mecanismo de "looping" (reaplicacion iterativa de bloques), una arquitectura compacta y eficiente para tareas de geometria de video.

La ficha se basa exclusivamente en la model card (muy escueta) y en los metadatos del repositorio; la mayoria de especificaciones finas (parametros, contexto, dataset, benchmarks) no estan publicadas en la informacion disponible y se marcan como "no disponible". Para detalles de inferencia se remite al repositorio de codigo del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mecanismo de bloques en bucle ("looped Foundation Transformer"); detalles especificos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa video RGB ordenado; numero de frames maximo no publicado) |
| Tipos de cuantizacion | no disponible (se distribuye checkpoint PyTorch en `checkpoint.pt`) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`checkpoint.pt`) con `config.json` |
| Pipeline | image-to-3d |
| Tamano del repositorio | 4,1 GB |
| Descargas | 5 |
| Likes | 1 |
| Fecha de creacion | 2026-12-09 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento
LoFT es un transformer de vision que procesa secuencias ordenadas de imagenes RGB y estima conjuntamente profundidad y pose de camara para reconstruir geometria 3D. Su rasgo distintivo es el diseno "looped": los bloques del transformer se reaplican iterativamente sobre las representaciones, lo que permite aumentar la profundidad efectiva del modelo sin multiplicar los parametros. El nombre "Foundation Transformer" indica que el backbone es un transformer de proposito general entrenado para geometria de video, no una combinacion de redes especializadas por tarea.

Los datos de entrenamiento (numero de tokens/muestras de video, composicion del dataset, uso de RLHF/DPO) no estan detallados en la informacion proporcionada. Tampoco se describen innovaciones adicionales mas alla del mecanismo de bucle, ni datos de preentrenamiento especificos. Para informacion completa del entrenamiento se remite al paper (arXiv 2612.12494) y al repositorio de codigo.

## Capacidades
- Estimacion de profundidad a partir de video RGB ordenado.
- Estimacion de pose de camara (pose estimation) sobre secuencias de video.
- Reconstruccion 3D de geometria de escena (pipeline image-to-3d).
- Procesamiento de video (secuencias de frames, no imagenes aisladas).
- Modelo de vision puro: no genera texto, codigo ni matematicas.
- Soporte de tool calling / function calling: no disponible (no aplica a modelo de vision).
- Soporte de agentes y razonamiento multietapa: no disponible.
- Capacidades multilingues: no disponibles (sin componente de lenguaje).
- Capacidades especiales: mecanismo de bloques en bucle (looped) como innovacion arquitectonica.

## Casos de uso
- Reconstruccion 3D de escenas para robotica: el modelo reconstruye geometria y trayectoria de camara desde video RGB, lo que sirve para construir mapas y planificar movimiento en robots moviles.
- Digitalizacion de espacios interiores: grabar un video de una habitacion y obtener malla/profundidad para visores 3D y estimacion de espacios; adecuado por su unificacion de profundidad y pose en un solo modelo.
- Vehiculos autonomos / ADAS: inferencia de profundidad y pose sobre video de camara para percepcion geometrica del entorno, al estar orientado a geometria de video.
- Efectos visuales y postproduccion: obtener profundidad y pose para composicion (compositing) y elementos virtuales a partir de metraje grabado.
- Inspeccion industrial: reconstruccion de entornos de planta a partir de video para gemelos digitales y control de calidad.
- Realidad aumentada: alineacion de elementos virtuales con la escena real mediante pose de camara y profundidad estimadas del video.
- Analisis de video para oclusiones: el mapa de profundidad por frame ayuda en tareas de seguimiento y segmentacion sensible a oclusiones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas ni metricas (por ejemplo, de reconstructon 3D, profundidad o pose). Para resultados de evaluacion se remite al paper arXiv 2612.12494.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 4,1 GB, por lo que en fp32 se necesita, como minimo, alrededor de 4 GB de VRAM solo para pesos, mas memoria de activaciones para procesar video (mayor que para una sola imagen).
- GPU recomendadas: no disponibles en la informacion; por tamano de checkpoint, GPU de datacenter (A100, H100) o consumer de gama alta (RTX 4090) serian plausibles, aunque no se declara soporte.
- Cabe en consumer GPU: probablemente si en GPUs con mas de ~8-16 GB de VRAM segun cuantizacion/optimizacion, pero no esta confirmado en la informacion disponible.
- Opciones de despliegue: PyTorch (por `pytorch` y checkpoint `.pt`); vLLM, llama.cpp, Ollama o TGI no aplican (no es un modelo de lenguaje). Opciones adicionales no disponibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos comparativos en la informacion proporcionada; el modelo es un "foundation model" de geometria de video de reciente publicacion (arxiv 2612.12494) y no se listan alternativas ni metricas comparadas.

| Modelo | Tipo | Parametros | Contexto/secuencia | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| LoFT (Svithjod/LoFT) | Transformer en bucle, video-to-3D | no disponible | no disponible | Apache-2.0 | Hugging Face (5 descargas) | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Model card extremadamente escueta: falta informacion sobre parametros, contexto maximo de frames, entrenamiento y evaluacion.
- Modelo puro de vision: no entiende ni genera lenguaje; no sirve para tareas textuales.
- Riesgo de alucinacion geometrica: como todo modelo de reconstruccion, puede producir profundidades/poses plausibles pero incorrectas en escenas con iluminacion pobre, movimiento o texturas repetitivas; no cuantificado.
- Dependencia de video RGB ordenado: entrada fuera de ese formato (imagenes sueltas, video desordenado) puede no estar soportada.
- Licencia Apache-2.0: permite uso comercial con atribucion; sin embargo, no hay detalle de posibles restricciones sobre datos de entrenamiento (no disponible).
- Numero de descargas (5) y likes (1) muy bajos: modelo reciente y poco validado por la comunidad; falta evidencia de produccion.
- No se han publicado benchmarks; no debe asumirse un nivel de rendimiento sin evaluar en proprio.
- Fecha de actualizacion 2026-12-30: puede haber cambios recientes no documentados en la model card.
- Requisitos de hardware no publicados; la inferencia sobre video requiere mas memoria que la simple carga del checkpoint de 4,1 GB.

## Enlaces
- Hugging Face: https://huggingface.co/Svithjod/LoFT
- Paper: https://arxiv.org/abs/2612.12494
- Codigo: https://github.com/HorizonRobotics/LoFT
- Project page: https://horizonrobotics.github.io/robot_lab/loft/
- Licencia: https://huggingface.co/Svithjod/LoFT/blob/main/LICENSE
