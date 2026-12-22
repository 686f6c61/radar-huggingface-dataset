# teamsleeping/PopCorn-Excitement

## Resumen

PopCorn-Excitement es un clasificador de imagenes binario desarrollado por Sleeping AI (bajo el identificador `teamsleeping` en Hugging Face) que estima la "energia visual aparente" o el caracter dramatico de una imagen. Se presenta como un modelo experimental, autocontenido y muy pequeno: 98.177 parametros en total, incluido el codificador, lo que lo hace apto para inferencia en CPU y en dispositivos con recursos muy limitados.

El modelo se integra en la plataforma PopCorn como un topic opcional denominado "Exciting", sin modificar los datasets de Hugging Face ni las categorias originales de las fuentes. La salida es una puntuacion relativa (indice del modelo, no una probabilidad calibrada) que se compara con un umbral seleccionado en validacion (85,4 sobre 100) para decidir si una imagen se etiqueta como "excitante".

Su relevancia actual radica en que demuestra un flujo de trabajo de refinamiento con datos y validacion estrictos sobre un modelo minúsculo, con resultados medidos (AUROC 0,834, precision 66 % a un recall del 26,2 % en una muestra de test de 800 imagenes de EmoSet). No obstante, la licencia es estrictamente de investigacion no comercial y el propio autor advierte de que no mide movimiento en video ni emociones humanas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-small (primeras seis etapas de caracteristicas) + clasificador MLP 40 -> 256 -> 24 -> 1 |
| Parametros totales | 98.177 (81.488 del codificador + 16.689 del clasificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagen, sin contexto textual) |
| Tipos de cuantizacion | no disponible (se ofrece ONNX y PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | en |
| Licencia | popcorn-excitement-research-terms (uso experimental no comercial) |
| Formato de pesos | PyTorch (`model.pt`) y ONNX (`runtime.py` con ONNX Runtime en CPU) |

## Arquitectura y entrenamiento

La red de inferencia completa retiene las primeras seis etapas de caracteristicas de un MobileNetV3-small inicializado con pesos de ImageNet (81.488 parametros), aplica un pooling sobre sus 40 canales y pasa el resultado por un clasificador de 40 -> 256 -> 24 -> 1 (16.689 parametros). No requiere codificador externo, API de embeddings ni ningun modelo mayor en tiempo de inferencia. Durante el entrenamiento local se emplea un profesor binario MobileNetV3 mas grande, que no forma parte del artefacto publicado.

Las etiquetas provienen de la clase de consenso humano `excitement` del dataset EmoSet-118K frente a sus otras siete clases de emocion. El autor reconoce que es un proxy imperfecto para contenido energetico, dramatico o estimulante en general, y que algunos ejemplos de drama, miedo o ira pueden recibir etiquetas negativas. El entrenamiento se dividio en dos fases: un piloto inicial con 2.400 imagenes de entrenamiento que no supero la puerta de precision predeclarada (57,9 % de precision y 18,6 % de recall en 400 imagenes de test) y un refinamiento que anadio 1.600 negativos variados, amplio la validacion a 800 imagenes y evaluo con 800 imagenes de test nuevas. La seleccion del modelo se hizo por AP en validacion, y las hashes exactas de contenido son disjuntas entre particiones, aunque pueden permanecer imagenes perceptuales similares.

## Capacidades

- Clasificacion binaria de imagenes: estima si una imagen pertenece a la categoria "excitante" (energia visual aparente o drama) frente al resto.
- Puntuacion continua relativa (0-100) que permite ordenar imagenes por intensidad, no solo etiquetarlas.
- Procesamiento de video opcional: acepta varios fotogramas decodificados y promedia sus puntuaciones (tres fotogramas completos en la demo); no mide movimiento ni accion temporal.
- Inferencia autocontenida en CPU mediante ONNX Runtime, sin dependencia de PyTorch en produccion.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No es un modelo generativo: no produce texto, codigo ni respuestas conversacionales.

## Casos de uso

- Descubrimiento de medios en una plataforma de contenidos: ordenar un feed o galeria de imagenes por la puntuacion del modelo para destacar visualmente las piezas mas energeticas o dramaticas, usando un umbral como el 85,4 sobre 100.
- Filtrado previo en un pipeline de curacion editorial: descartar o priorizar imagenes antes de la revision humana, aprovechando que el modelo es muy ligero (98.177 parametros) y corre en CPU.
- Etiquetado automatico experimental de datasets: generar una etiqueta binaria "excitante" sobre colecciones de imagenes para analisis posterior, teniendo en cuenta que la precision medida es del 66 % a un recall del 26,2 %.
- Seleccion de miniaturas o portadas: evaluar varias imagenes candidatas de una misma pieza y elegir la de mayor puntuacion como portada, empleando la salida continua como criterio de ranking.
- Analisis de contenido en investigacion sobre emociones visuales: usar el modelo como linea base reproducible (checkpoint con SHA-256 documentado) para comparar con otros clasificadores de excitacion visual en EmoSet.
- Procesamiento en dispositivos de borde: integrar el ONNX en aplicaciones moviles o embebidas que necesiten un clasificador de imagen sin GPU ni acceso a red, gracias a su tamano minimo.
- Preprocesado de video experimental: muestrear tres fotogramas por clip y promediar sus puntuaciones para obtener una senal aproximada de energia visual, asumiendo que no se analiza el movimiento.

## Benchmarks y rendimiento

Resultados medidos sobre una muestra de test de 800 imagenes de EmoSet, con umbral seleccionado en 800 imagenes de validacion:

| Medida | Resultado |
|---|---|
| Parametros totales (incluido codificador) | 98.177 |
| AUROC | 0,834 |
| Average precision | 0,553 |
| Prevalencia de la clase positiva | 15,75 % |
| Precision en el umbral seleccionado | 66 % (33 / 50) |
| Recall | 26,2 % (33 / 126) |
| Umbral relativo de puntuacion | 85,4 / 100 |
| Tiempo de entrenamiento de refinamiento (Mac MPS) | 158 segundos |

Comparacion entre ejecuciones del propio autor (muestras de test distintas, no emparejadas):

| Ejecucion | Imagenes de test | AUROC | Precision | Recall | Puerta |
|---|---:|---:|---:|---:|---|
| Inicial | 400 | 0,813 | 57,9 % | 18,6 % | Fallida |
| Refinada | 800 | 0,834 | 66,0 % | 26,2 % | Superada |

La puerta de publicacion exige AUROC >= 0,65, AP >= 1,5 x prevalencia, precision >= 0,60 y recall >= 0,15. No se publican resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo (98.177 parametros) cabe en CPU y en memoria RAM de cualquier dispositivo.
- GPU recomendadas: no requiere GPU; el runtime ONNX esta pensado para CPU. En entrenamiento se menciona Mac MPS (158 segundos de refinamiento).
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y tambien en CPU sin aceleracion.
- Opciones de despliegue: ONNX Runtime en CPU (via `runtime.py` y `onnxruntime`), PyTorch (`model.pt` con `torch.load(path, weights_only=True)` y la clase `ExcitementNet` de `modeling_popcorn.py`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles de forma explicita; el autor solo indica el tiempo de refinamiento en Mac MPS (158 s).

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la informacion disponible. Como referencia estructural, el propio autor menciona que BRISQUE se mantiene como modelo separado de calidad tecnica, y que el profesor MobileNetV3-small inicializado en ImageNet es la base del codificador, pero no se ofrecen metricas comparativas.

| Modelo | Parametros | Contexto | AUROC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PopCorn-Excitement | 98.177 | no aplica | 0,834 (EmoSet, 800 imagenes) | Investigacion no comercial | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las puntuaciones son indices relativos del modelo, no probabilidades calibradas; no deben interpretarse como confianza.
- En el umbral seleccionado, 17 de 50 imagenes marcadas en el benchmark fueron falsos positivos y se perdieron 93 de 126 positivos reales; el modelo prioriza una categoria de descubrimiento pequena frente a una cobertura amplia.
- El rendimiento en Threads o Yappy no esta establecido: esas colecciones carecen de etiquetas humanas de excitacion en held-out.
- La etiqueta "excitement" de EmoSet es un proxy imperfecto de energia o drama; ejemplos de drama, miedo o ira pueden recibir etiquetas negativas.
- No infiere sentimientos, identidad ni preferencias de personas, ni evalua calidad tecnica, atractivo o seguridad.
- No hay comprension de accion temporal ni control de duplicados a nivel de escena; en video solo se promedian fotogramas y no se mide movimiento.
- No se ha realizado validacion humana en redes sociales ni evaluacion de equidad demografica.
- Restricciones de licencia: uso experimental no comercial; los terminos de EmoSet prohiben el uso comercial y la redistribucion del dataset o de imagenes alteradas. No debe tratarse como artefacto con licencia comercial.
- No se incluyen imagenes de entrenamiento en la release.
- El modelo es experimental y tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Checkpoint SHA-256: `9862a151f3287c8d59e689344e3a25e1fed27b931b67ff86ddb9980eb2105e86`.

## Enlaces

- Hugging Face: https://huggingface.co/teamsleeping/PopCorn-Excitement
- Demo de investigacion: https://pop-corn.sleeping-ai.com/topics/exciting
- Codigo de entrenamiento: https://github.com/sleepingcat4/popcorn/tree/main/excitement
- Paper de EmoSet (ICCV 2023): https://arxiv.org/abs/2307.07961
- Terminos de EmoSet: https://github.com/JingyuanYY/EmoSet
- Dataset EmoSet-118K: https://huggingface.co/datasets/Woleek/EmoSet-118K
