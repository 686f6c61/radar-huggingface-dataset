# software-mansion/runntime-hands

## Resumen

runntime-hands es un paquete de pesos en formato safetensors que contiene dos redes neuronales de vision por computador de Google MediaPipe Hands: un detector de palmas y un modelo de puntos clave (landmarks) de la mano. No es un modelo de lenguaje ni un modelo generativo: es un modelo de inferencia visual especializado en localizar manos y estimar 21 puntos clave tridimensionales sobre ellas. Lo publica Software Mansion como parte del ecosistema runntime, un runtime de inferencia propio.

El interes de esta publicacion es practico: Google distribuye estos modelos como archivos TFLite empaquetados dentro de un contenedor .task, lo que dificulta su uso fuera del ecosistema MediaPipe. Software Mansion ha extraido las dos redes, ha renombrado los tensores a la nomenclatura de su runtime y ha reordenado los pesos de convolucion del layout de TFLite a `[out, in, height, width]`, todo sin reentrenar ni ajustar valores. El resultado es un unico archivo safetensors en f16 que contiene ambas redes.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica) ni los idiomas soportados (no aplica). El repositorio tiene un tamano declarado de 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes convolucionales (detector de palmas y modelo de landmarks) empaquetadas en un unico archivo; arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | f16 (precision unica publicada) |
| Idiomas soportados | no aplica |
| Licencia | apache-2.0 (heredada de Google MediaPipe Hands) |
| Formato de pesos | safetensors, layout `<size>/<precision>/model.safetensors`; unica combinacion publicada: `full/f16` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de identificar dos redes: el detector de palmas (prefijo `palm.`) y el modelo de landmarks de la mano (prefijo `landmarks.`). Ambos se distribuyen originalmente por Google como modelos TFLite dentro del archivo `hand_landmarker.task` (variante Full, float16). No se especifican capas, operaciones, resolucion de entrada ni numero de parametros.

El entrenamiento es el original de Google MediaPipe Hands; Software Mansion no ha reentrenado ni ajustado los pesos. La unica transformacion aplicada es de empaquetado: conversion de los dos TFLite a un safetensors unico, renombrado de tensores a la nomenclatura de modulos de runntime y reordenacion de los pesos de convolucion de TFLite a `[out, in, height, width]`. Se conserva la precision f16 del archivo upstream. La model card upstream citada (Hand Tracking Lite/Full con evaluacion de equidad de octubre de 2021) es la referencia para detalles de entrenamiento y evaluacion por subgrupos.

## Capacidades

- Deteccion de palmas de mano en imagenes o fotogramas de video.
- Estimacion de 21 puntos clave (landmarks) de la mano, con coordenadas tridimensionales segun la especificacion de MediaPipe Hands.
- Seguimiento de manos en tiempo real, adecuado para flujos de video.
- Base para reconocimiento de gestos y control por mano.
- Integracion con el runtime runntime de Software Mansion mediante su cargador de modelos.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling ni capacidades de agente.

## Casos de uso

- Realidad aumentada: superponer objetos virtuales anclados a la posicion de la mano usando los 21 landmarks como referencia espacial; el modelo esta pensado explicitamente para AR segun la model card upstream.
- Reconocimiento de gestos: clasificar gestos estaticos o dinamicos a partir de la geometria de los landmarks para interfaces sin contacto.
- Control por gestos de aplicaciones de escritorio o web: sustituir raton o teclado en presentaciones, visores o entornos de accesibilidad.
- Interaccion en instalaciones interactivas: deteccion de manos en camaras de exposiciones o museos para activar contenido, con la salvedad de que el modelo no esta disenado para contar manos en multitudes.
- Prototipado rapido en el ecosistema runntime: cargar el safetensors con el loader de runntime y validar pipelines de vision antes de integrar el modelo en producto.
- Investigacion en vision por computador: usar los pesos repackeados como referencia para comparar implementaciones de inferencia o para portar el modelo a otros runtimes.
- Demos educativas de vision artificial: ejemplos de deteccion y seguimiento de manos en cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card upstream de Google incluye una evaluacion de equidad (Fairness, octubre de 2021) que no se reproduce aqui por no disponer de sus cifras.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio declara 0.0 GB y el modelo es de vision ligera en f16, por lo que la huella deberia ser muy reducida, pero no hay cifras confirmadas.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por el tipo de modelo (vision en f16) es probable que quepa en GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: el cargador de runntime (libreria declarada `runntime`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| runntime-hands (este) | Deteccion de palmas + landmarks de mano | no disponible | no aplica | apache-2.0 | safetensors (f16) |
| MediaPipe Hands upstream (Google) | Deteccion de palmas + landmarks de mano | no disponible | no aplica | apache-2.0 | TFLite dentro de `.task` |
| MediaPipe Hand Landmarker Lite | Deteccion de palmas + landmarks de mano (variante ligera) | no disponible | no aplica | apache-2.0 | TFLite dentro de `.task` |

La comparativa se limita a las variantes del mismo modelo original, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No esta pensado para contar manos en multitudes.
- Rendimiento degradado con manos con guantes u oclusiones, segun la model card upstream.
- Prohibido su uso para vigilancia o reconocimiento de identidad, segun la model card upstream.
- No es un modelo de lenguaje: no procesa texto, no tiene contexto conversacional ni capacidades de agente.
- Solo se publica la variante `full` en f16; no hay variantes lite ni otras precisiones en este repositorio.
- Los pesos no han sido reentrenados ni ajustados; cualquier sesgo del modelo original de Google se mantiene.
- La licencia apache-2.0 se hereda de Google MediaPipe Hands; conviene revisar el texto completo en el archivo LICENSE del repositorio antes de un uso comercial.
- El repositorio no registra descargas ni likes, y su tamano declarado es 0.0 GB, lo que puede indicar que los pesos no estan efectivamente alojados o que la metadata no refleja el contenido real; verificar antes de depender de el en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/runntime-hands
- Repositorio runntime: https://github.com/software-mansion/runntime
- Documentacion upstream de MediaPipe Hand Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker
- Archivo upstream `.task`: https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task
- Model card upstream (Hand Tracking Lite/Full con evaluacion de equidad, octubre 2021): https://storage.googleapis.com/mediapipe-assets/Model%20Card%20Hand%20Tracking%20(Lite_Full)%20with%20Fairness%20Oct%202021.pdf
