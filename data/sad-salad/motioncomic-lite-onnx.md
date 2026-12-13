# Sad-Salad/motioncomic-lite-onnx

## Resumen

Motion Comic Lite ONNX es una pareja de modelos de vision por computador en formato ONNX publicados por el usuario Sad-Salad bajo licencia Apache-2.0. No se trata de un modelo de lenguaje, sino de dos redes convolucionales ligeras pensadas para ejecutarse en CPU: `hair_seg.onnx`, que segmenta el pelo de personajes de anime (flequillos, mechones laterales, coletas y escenas con varios personajes), y `face_rig.onnx`, que aplica diez acciones faciales condicionales (parpadeos, visemas y expresiones) sobre un recorte de rostro de anime.

El objetivo del proyecto es habilitar animacion local de «motion comics» sin claves de API ni GPU dedicada. Ambos modelos suman 32,2 MB y funcionan con `onnxruntime` en cualquier portatil, lo que los hace utiles para pipelines de animacion 2D, rigging facial automatizado y preprocesado de ilustraciones. La segmentacion se destila de capas de pelo del modelo See-through (SIGGRAPH '26) y el rigging facial se destila de Talking Head Anime 3.

La relevancia actual reside en su huella minima y su latencia: alrededor de 228 ms para la segmentacion y 16,9 ms para el rigging facial en una CPU Apple M4, lo que permite animar rostros a unos 60 FPS sin acelerador. Es un componente especializado dentro de la herramienta `motion-comic`, no un modelo generativo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `hair_seg`: MobileNetV3-Large (ImageNet) + U-Net con skip connections; `face_rig`: CoordConv + U-Net con BatchNorm condicionada por FiLM y mezcla residual con compuertas |
| Parametros totales | `hair_seg`: 5,24 M; `face_rig`: 2,68 M (7,92 M en conjunto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, sin contexto textual) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles y chino (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`hair_seg.onnx`, `face_rig.onnx`) para `onnxruntime` |

## Arquitectura y entrenamiento

`hair_seg.onnx` es una U-Net con codificador MobileNetV3-Large preentrenado en ImageNet y conexiones de salto, con 5,24 M de parametros. Recibe una imagen RGB de 512x512 en float32 normalizada a 0..1 y devuelve un tensor de logits de 512x512 al que se aplica una sigmoide para obtener la mascara binaria. Se entreno por destilacion a partir de las capas de pelo del modelo See-through (`24yearsold/l2d_sam_iter2`, Apache-2.0) sobre ilustraciones de anime con fondo transparente, compuestas dinamicamente sobre escenas de anime diversas, con grupos de varios personajes, rotaciones y recortes de primer plano.

`face_rig.onnx` es una U-Net de 2,68 M de parametros con CoordConv, normalizacion por lotes condicionada mediante FiLM y una mezcla residual con compuertas. Recibe un recorte de rostro RGB de 256x256 y un identificador de accion `kind_id` (entero de 0 a 9), y devuelve la imagen editada de 256x256. Se entreno por destilacion de Talking Head Anime 3 (`OktayAlpk/talking-head-anime-3`) sobre 360 personajes de anime distintos, con 3.960 pares alineados a nivel de pixel que cubren las diez acciones faciales, incluida la canonicalizacion a boca cerrada y pares inversos de boca abierta a cerrada. La supervision combina BCE sobre las compuertas, Dice suave, L1 normalizada por muestra dentro de la region editada, realce de bordes con Sobel, preservacion de pixeles fuera de la region y perdida perceptiva VGG16.

## Capacidades

- Segmentacion de pelo de personajes de anime: flequillo, mechones laterales y coletas, con separacion en escenas de hasta cuatro personajes.
- Segmentacion robusta en casos dificiles: contraluz, perfil lateral, ilustraciones invertidas y rostros ocluidos por manos.
- Rigging facial condicional con diez acciones: ojos cerrados, ojos a medio cerrar, boca abierta, boca muy abierta, boca cerrada, feliz, enfadado, triste, sorprendido y timido.
- Generacion de parpadeos y visemas para sincronizacion labial basica en animacion 2D.
- Edicion localizada que preserva los pixeles fuera de la region facial (deriva media de 0,38/255 en validacion).
- Inferencia exclusiva en CPU mediante `onnxruntime`, sin PyTorch ni GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: son modelos puramente visuales.

## Casos de uso

- Animacion de motion comics: `face_rig.onnx` aplica parpadeos y visemas sobre los recortes de rostro de un comic para generar fotogramas animados a unos 60 FPS en CPU, integrándose en el pipeline de `motion-comic` con `--preset local-ai`.
- Sincronizacion labial en doblaje aficionado: mapear fonemas o visemas basicos (boca abierta, boca muy abierta, boca cerrada) a los `kind_id` 2, 3 y 4 para animar dialogos sobre ilustraciones estaticas.
- Rigging facial automatizado en produccion de video: generar un conjunto de expresiones (feliz, enfadado, triste, sorprendido) a partir de un unico retrato de anime para su uso en motores de animacion o VTuber.
- Preprocesado de ilustraciones para separacion de capas: `hair_seg.onnx` produce mascaras de pelo que permiten aislar el cabello del resto del personaje en flujos de trabajo de PSD o composicion.
- Herramientas de escritorio sin conexion: al no requerir API ni GPU, ambos modelos se pueden empaquetar en aplicaciones locales de edicion de comics o visores interactivos que corran en portatiles modestos.
- Prototipado rapido de pipelines de vision: servir como linea base ligera de segmentacion y edicion facial para comparar antes de escalar a modelos mayores, con una huella de solo 32,2 MB.

## Benchmarks y rendimiento

La model card reporta una validacion zero-shot sobre 14 ilustraciones de anime no vistas, de estilos diversos (contraluz, perfil, invertidas, ocluidas por manos y escenas de cuatro personajes).

| Metrica | `hair_seg.onnx` | `face_rig.onnx` |
|---|---|---|
| Latencia mediana en CPU (Mac M4) | ~228 ms | ~16,9 ms (~60 FPS) |
| Calidad reportada | Hasta 0,766 IoU frente a mascaras de pelo de un modelo multimodal grande | 18/20 (90%) de aprobados en control de calidad estricto de `motioncomic` |
| Alineacion | No disponible | 0,99-1,00 |
| Deriva fuera de region (validacion) | No disponible | 0,38/255 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros), ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU con `onnxruntime` y los pesos suman 32,2 MB en float32.
- GPU: no necesaria. El modelo esta disenado para `CPUExecutionProvider`; no se documentan aceleraciones por GPU.
- Cabe en cualquier portatil consumer: la latencia de referencia se midio en una CPU Apple M4 (228 ms y 16,9 ms).
- Opciones de despliegue: `onnxruntime` (Python) como via principal; tambien se puede integrar mediante la CLI de `motion-comic` (`pip install -e ".[models,ocr,psd,server]"`).
- Latencia y throughput: ~4,4 inferencias/s para segmentacion de pelo y ~59 inferencias/s para rigging facial en CPU M4; el throughput en otras CPUs no esta documentado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Notas |
|---|---|---|---|---|---|
| Motion Comic Lite ONNX (`hair_seg` + `face_rig`) | Segmentacion + rigging facial | 7,92 M en conjunto | 512x512 / 256x256 | Apache-2.0 | CPU, 32,2 MB, zero-shot |
| See-through (`24yearsold/l2d_sam_iter2`) | Segmentacion de capas de anime | No disponible | No disponible | Apache-2.0 | Modelo profesor de `hair_seg`; mayor coste computacional |
| Talking Head Anime 3 (`OktayAlpk/talking-head-anime-3`) | Rigging facial de anime | No disponible | No disponible | No disponible en la informacion | Modelo profesor de `face_rig`; requiere mas recursos |

No se dispone de datos de rendimiento comparables de los modelos profesores en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada a la destilacion y a la huella de despliegue.

## Limitaciones y advertencias

- Dominio restringido: entrenados exclusivamente con ilustraciones de anime; el rendimiento en fotografia real o estilos no anime no esta documentado.
- El rigging facial asume un recorte de rostro vertical a 2,0 veces el tamano de la cara; recortes mal alineados degradan la calidad.
- `hair_seg` puede fallar en escenas muy complejas pese a la validacion zero-shot; el IoU maximo reportado (0,766) es frente a otro modelo, no una verdad de referencia.
- Posibles sesgos derivados de los datos de destilacion (personajes y estilos de los conjuntos de See-through y Talking Head Anime 3), no cuantificados.
- Riesgo de artefactos en la region editada por la mezcla residual y la preservacion fuera de region; la model card reporta una deriva media de 0,38/255, no ausencia total de cambios.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los modelos profesores y de los datos de entrenamiento originales antes de un despliegue en produccion.
- Solo soporta ingles y chino en las etiquetas declaradas; no procesa texto ni mantiene contexto conversacional.
- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de actualizacion reciente; no hay garantia de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/Sad-Salad/motioncomic-lite-onnx
- Repositorio `motion-comic`: https://github.com/Sad-Salad-12/motion-comic
- Modelo profesor de segmentacion See-through: https://huggingface.co/24yearsold/l2d_sam_iter2
- Modelo profesor de rigging Talking Head Anime 3: https://huggingface.co/OktayAlpk/talking-head-anime-3
