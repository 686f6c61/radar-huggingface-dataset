# sreekar12/truewatch-yolo11s

## Resumen

TRUEWATCH detector (final) es un modelo de deteccion de objetos basado en YOLO11-s, exportado a ONNX en FP32 y publicado por el autor sreekar12. Forma parte del canal de apariencia de la pila de vigilancia fronteriza TRUEWATCH y ha sido ajustado (fine-tuning) sobre un conjunto de datasets publicos de investigacion, principalmente escenas de carretera, vigilancia fija y video aereo termico. El modelo no se distribuye como pesos PyTorch, sino como un unico fichero `final.onnx` (opset 17) pensado para inferencia directa.

La relevancia de este modelo es acotada: no es un modelo de proposito general, sino un detector de cinco clases (persona, vehiculo de dos ruedas, coche, camion y carro) con una interfaz de entrada y salida muy concreta y sin NMS integrado en el grafo. Su utilidad practica depende de integrarlo en un pipeline que gestione el post-procesado (NMS) y el letterboxing de la imagen de entrada.

El aspecto mas importante de la ficha es la licencia: aunque el codigo derivado de Ultralytics YOLO11 esta bajo AGPL-3.0, los datos de entrenamiento incluyen datasets de uso exclusivamente academico o de investigacion (VisDrone2019-DET con CC BY-NC-SA 3.0, IDD bajo acuerdo de registro), por lo que el autor restringe explicitamente el uso a evaluacion no comercial. El repositorio de Hugging Face tiene 0 descargas y 0 likes, y no publica cifras de precision en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11-s (detector de una etapa, CNN), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (el fichero publicado es FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0, con restriccion adicional de uso solo para investigacion y evaluacion no comercial derivada de los terminos de los datasets de entrenamiento |
| Formato de pesos | ONNX (opset 17, FP32, fichero `final.onnx`) |

Otros datos de interfaz relevantes:

| Parametro | Valor |
|---|---|
| Entrada | `images`, float32, forma (batch, 3, 640, 640), RGB escalado a 0-1, letterbox sobre relleno gris 114; eje de batch dinamico, alto y ancho fijos |
| Salida | `output0`, float32, forma (batch, 9, anchors); filas 0-3 = cx, cy, w, h en pixeles de entrada; filas restantes = puntuaciones por clase tras sigmoid |
| NMS | no incluido en el grafo |
| Clases | 0 persona, 1 two_wheeler, 2 coche, 3 camion, 4 carro |
| Metadatos embebidos | nombres de clase y tamano de entrada como `metadata_props` ONNX |
| SHA-256 pesos fuente | `9c84ced99b63825061f2d7ae33a10a101acf62e5ff37eb64423c952d96ee9e67` |
| SHA-256 del fichero | `dd63db0a7b4e5ef6b22687f54953742b6d5012c31b4b6f432656fc7c5f39921b` |
| Tamano del repo | 0.0 GB (segun la ficha de Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO11-s, un detector de objetos de una etapa de la familia Ultralytics, caracterizado por un backbone convolucional con bloques C3k2 y C2PSA, y una cabeza de deteccion que produce predicciones densas por ancla. El modelo publicado es unicamente la exportacion ONNX del detector ajustado, sin NMS en el grafo, lo que traslada el post-procesado al consumidor. La entrada esta fijada a 640x640 con letterboxing sobre relleno gris 114 y normalizacion a rango 0-1 en RGB.

El ajuste fino (version v2) se realizo sobre siete datasets publicos de investigacion: IDD Detection (IIIT Hyderabad, escenas de carretera indias), Teledyne FLIR ADAS Thermal v2 (RGB y termico vehicular, dia y noche), LLVIP (pares visible/infrarrojo de peatones), VisDrone2019-DET (fotogramas aereos visibles), HIT-UAV (fotogramas termicos de UAV), AAU-PD-T (camaras termicas fijas de vigilancia) y BIRDSAI (video aereo termico nocturno). KAIST se evaluo como fuente pero no se uso. No se documenta el numero de tokens ni el volumen exacto de imagenes, ni si hubo etapas de RLHF/DPO (no aplicables a un detector). Tampoco se detalla el esquema de aumentacion de datos ni la configuracion de entrenamiento en la model card.

## Capacidades

- Deteccion de objetos en imagenes RGB con cinco clases: persona, vehiculo de dos ruedas, coche, camion y carro.
- Inferencia por lotes con eje de batch dinamico (alto y ancho fijos a 640x640).
- Exportacion ONNX opset 17 lista para ejecucion con ONNX Runtime u otros motores compatibles.
- Metadatos de clase y tamano de entrada embebidos en el fichero, lo que facilita la integracion sin ficheros auxiliares.
- Entrenado sobre escenas visibles y termicas, incluyendo imagenes nocturnas y aereas, aunque la entrada del modelo publicado es RGB de tres canales.
- No incluye NMS en el grafo: el consumidor debe aplicar supresion de no maximos sobre las 9 filas de salida.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector de vision puro.

## Casos de uso

- Vigilancia fronteriza y perimetral: el modelo se integra en el canal de apariencia de TRUEWATCH para detectar personas y vehiculos en fotogramas de camaras fijas; su entrenamiento con AAU-PD-T y escenas termicas lo hace adecuado para entornos de vigilancia continua.
- Monitorizacion de trafico en carretera: con clases especificas para coche, camion, vehiculo de dos ruedas y carro, permite contar y clasificar flujo vehicular en escenas de carretera tipo IDD o FLIR.
- Analisis de video aereo con drones: el ajuste sobre VisDrone2019-DET y HIT-UAV lo orienta a deteccion de peatones y vehiculos desde UAV, util para inspeccion de infraestructuras o busqueda y rescate.
- Deteccion nocturna con camaras termicas: el entrenamiento con LLVIP, FLIR Thermal y BIRDSAI permite su uso en pipelines que convierten imagenes termicas a representaciones RGB de tres canales para deteccion de personas en condiciones de baja visibilidad.
- Prototipado de sistemas de vision en investigacion: al ser un ONNX autocontenido con metadatos, se puede desplegar rapidamente en cuadernos o scripts de evaluacion academica sin dependencias de PyTorch.
- Integracion en pipelines de video en tiempo real: al ser un modelo YOLO11-s (variante pequena) y aceptar batch dinamico, es adecuado para procesamiento por lotes de fotogramas en servidores con GPU modesta, siempre que se anada NMS externo.
- Evaluacion comparativa de detectores en entornos academicos: sirve como linea base para comparar con otros detectores sobre los mismos datasets, dado que el autor publica las metricas en el repositorio fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no incluye cifras de precision y remite a `METRICS.md` en el repositorio fuente para resultados medidos con su split y host de ejecucion. No se deben asumir valores de mAP, latencia ni throughput sin consultar esa fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un YOLO11-s en FP32 con entrada 640x640, la huella es moderada, pero no se aportan cifras.
- GPU recomendadas: no disponible. Por el tamano de la variante "s", es esperable que quepa en GPU de consumo, pero el autor no lo documenta.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: al ser un fichero ONNX opset 17, es compatible con ONNX Runtime, TensorRT (previa conversion), OpenVINO y otros motores que acepten ONNX. No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRUEWATCH detector (final) | no disponible (YOLO11-s) | imagen 640x640, batch dinamico | sin cifras publicadas en la model card | AGPL-3.0 + restriccion no comercial por datasets | ONNX en Hugging Face, 0 descargas |
| YOLO11-s original (Ultralytics) | no disponible en la informacion | imagen 640x640 | no disponible en la informacion | AGPL-3.0 | pesos PyTorch y exportaciones oficiales |
| Otros detectores de la familia YOLO | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas. La comparacion con YOLO11-s original es la mas directa por derivacion, pero no se aportan metricas de ninguno de los dos.

## Limitaciones y advertencias

- Restriccion de uso comercial: el autor indica explicitamente que los pesos solo deben usarse para investigacion y evaluacion no comercial, porque los datasets de entrenamiento incluyen terminos academicos (VisDrone2019-DET, CC BY-NC-SA 3.0) o de registro (IDD) y otros con terminos no resueltos. La licencia AGPL-3.0 no anula esas condiciones.
- Obligacion AGPL-3.0: si el modelo o una version modificada se ofrece como servicio accesible por red, la seccion 13 exige ofrecer a los usuarios el codigo fuente correspondiente del servicio.
- Sin NMS en el grafo: el consumidor debe implementar la supresion de no maximos; de lo contrario obtendra detecciones duplicadas.
- Entrada fija en alto y ancho: no admite resoluciones distintas de 640x640 sin reexportacion; solo el eje de batch es dinamico.
- Ausencia de metricas en la model card: no hay mAP, precision ni recall publicados en la ficha; cualquier evaluacion debe hacerse contra `METRICS.md` o mediante pruebas propias.
- Riesgo de sesgo por dominio: el entrenamiento se concentra en escenas de carretera india, vigilancia fija y video aereo/termico; el rendimiento en otros dominios (interiores, escenas urbanas europeas, camaras con opticas distintas) no esta documentado.
- Riesgo de falsos positivos y negativos no cuantificado: sin cifras publicadas, no es posible estimar la tasa de error en produccion.
- Clases limitadas: solo cinco clases; no detecta senales, bicicletas estaticas, animales ni otras categorias fuera de persona, two_wheeler, coche, camion y carro.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa.
- Modelo de vision sin capacidades de lenguaje: no admite prompts, tool calling ni razonamiento; no debe evaluarse como un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sreekar12/truewatch-yolo11s
- Repositorio fuente TRUEWATCH: https://github.com/0XSreekar/True-Watch-AI
- Ficha de datasets: https://github.com/0XSreekar/True-Watch-AI/blob/main/docs/DATASET_CARD.md
- Metricas publicadas: https://github.com/0XSreekar/True-Watch-AI/blob/main/training/results/METRICS.md
- Texto de la licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
