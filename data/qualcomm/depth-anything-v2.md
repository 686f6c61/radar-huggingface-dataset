# qualcomm/Depth-Anything-V2

## Resumen

Depth-Anything-V2 es un modelo de estimacion de profundidad monocular (depth estimation) desarrollado originalmente por investigadores de la Universidad de Hong Kong y ByteDance, y redistribuido por Qualcomm en su formato optimizado para dispositivos Qualcomm. El repositorio `qualcomm/Depth-Anything-V2` contiene los ficheros pre-exportados (ONNX, QNN_DLC y TFLITE) del checkpoint DepthAnything_V2_Small, listos para ejecutarse en NPUs de chipsets Snapdragon y Dragonwing. El modelo estima un mapa de profundidad denso a partir de una unica imagen RGB de entrada con resolucion 518x518.

La relevancia de esta publicacion radica en que permite desplegar estimacion de profundidad en tiempo real en dispositivos moviles y de borde con aceleracion NPU, con tiempos de inferencia entre aproximadamente 11 ms y 85 ms segun chipset y precision, y un consumo de memoria pico que en muchos casos no supera los 500 MB. El checkpoint base tiene 24,7 millones de parametros y un tamano en float de 94,3 MB, lo que lo hace adecuado para aplicaciones de realidad aumentada, robotica o conduccion asistida en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con decoder de profundidad (Depth-Anything-V2, variante Small) |
| Parametros totales | 24,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 518x518) |
| Tipos de cuantizacion | float, w8a16 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (exportaciones precompiladas) y PyTorch (libreria) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Depth-Anything-V2 en su variante Small, basada en un backbone Vision Transformer (ViT) que extrae caracteristicas de la imagen de entrada y un cabezal de decodificacion que produce un mapa de profundidad denso. La implementacion de referencia se encuentra en la libreria `transformers` de Hugging Face. La resolucion de entrada fijada para la exportacion es de 518x518 pixeles.

Qualcomm no ha publicado en esta model card detalles sobre el dataset de entrenamiento, el numero de tokens o imagenes utilizadas, ni sobre si se emplearon tecnicas de ajuste fino especificas. La informacion disponible indica unicamente que el checkpoint corresponde a DepthAnything_V2_Small y que los ficheros han sido compilados y perfilados mediante Qualcomm AI Hub Workbench para su ejecucion en NPU. No se dispone de datos sobre innovaciones tecnicas adicionales en esta distribucion.

## Capacidades

- Estimacion de profundidad monocular densa a partir de una imagen RGB de 518x518.
- Generacion de mapas de profundidad por pixel (depth estimation).
- Ejecucion acelerada en NPU de chipsets Qualcomm Snapdragon y Dragonwing.
- Exportacion con configuraciones personalizadas (pesos ajustados, formas de entrada, dispositivo y runtime) mediante la libreria Qualcomm AI Hub Models.
- Compatibilidad con multiples runtimes: ONNX Runtime, QNN (Qualcomm Neural Network) y TFLite.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento multilingue, al ser un modelo puramente de vision.

## Casos de uso

- Realidad aumentada en movil: el modelo genera un mapa de profundidad en 11-35 ms en chipsets Snapdragon de gama alta, lo que permite ocluir objetos virtuales detras de elementos reales en tiempo real sin salir del dispositivo.
- Robotica de bajo consumo: en plataformas con Qualcomm Dragonwing (por ejemplo IQ-8275 o QCS8550) el modelo se ejecuta en NPU con tiempos de 25-52 ms, adecuado para navegacion reactiva y evitacion de obstaculos en robots moviles.
- Asistencia a la conduccion: la estimacion de profundidad a 518x518 con latencias inferiores a 50 ms permite detectar distancias relativas a peatones y vehiculos en sistemas ADAS embebidos.
- Escaneo 3D y reconstruccion: integrado en pipelines de fotogrametria movil, el modelo proporciona mapas de profundidad por fotograma que alimentan algoritmos de reconstruccion de escena.
- Segmentacion y edicion de imagen: el mapa de profundidad sirve como mascara para desenfocar fondos (efecto bokeh), separar primer plano o aplicar efectos de parallax en aplicaciones de camara.
- Automatizacion industrial y vision artificial: en inspeccion de piezas o control de calidad, la profundidad estimada permite medir alturas relativas y detectar deformaciones sin hardware estereo.
- Prototipado en PC con ONNX Runtime: la exportacion ONNX float o w8a16 puede ejecutarse en CPU/GPU de escritorio para validar el modelo antes de desplegarlo en dispositivo.

## Benchmarks y rendimiento

La model card proporciona datos de latencia y memoria pico por chipset, no benchmarks de calidad (como metricas de error de profundidad). Se reproducen los datos de rendimiento disponibles:

| Chipset | Runtime | Precision | Tiempo inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 13,812 | 5 - 379 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 22,907 | 2 - 386 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 25,833 | 12 - 389 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 24,097 | 5 - 380 | NPU |
| Snapdragon X2 Elite | ONNX | float | 20,956 | 5 - 5 | NPU |
| Snapdragon X Elite | ONNX | float | 44,98 | 48 - 48 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 34,164 | 0 - 490 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 72,863 | 0 - 507 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 11,867 | 3 - 421 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16 | 11,417 | 2 - 2 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a16 | 19,293 | 3 - 512 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a16 | 25,181 | 2 - 9 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a16 | 27,098 | 4 - 11 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 85,392 | 2 - 8 | NPU |

No se han publicado resultados de benchmarks de calidad (absRel, delta1, RMSE) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el checkpoint en float ocupa 94,3 MB; la memoria pico reportada en dispositivo oscila entre 2 MB y 514 MB segun chipset y precision.
- GPU/acceleradores recomendados: NPU de chipsets Qualcomm Snapdragon (8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X2 Elite) y Dragonwing (IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS6490, QCS8450).
- No requiere GPU de escritorio para el despliegue objetivo; para validacion en PC puede ejecutarse con ONNX Runtime en CPU o GPU convencional.
- Opciones de despliegue: ONNX Runtime (1.30.0), QAIRT 2.51, QNN_DLC, TFLite, y la libreria Qualcomm AI Hub Models para exportacion personalizada.
- Latencia estimada: entre 11,4 ms (w8a16 en Snapdragon X2 Elite) y 85,4 ms (w8a16 en Dragonwing QCS6490); en float, entre 13,8 ms y 72,9 ms.
- Throughput: no disponible de forma explicita; implicito en los tiempos de inferencia (aproximadamente 12-88 imagenes por segundo segun chipset).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Depth-Anything-V2 Small (esta ficha) | 24,7 M | 518x518 | MIT | Hugging Face (Qualcomm), AI Hub |
| Depth-Anything-V2 (variantes Base/Large) | no disponible en esta ficha | 518x518 | MIT | Hugging Face (repositorio original) |
| Depth Anything V1 | no disponible | no disponible | MIT | Hugging Face |
| MiDaS | no disponible | no disponible | MIT | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento (metricas de calidad o latencia) frente a estos modelos alternativos.

## Limitaciones y advertencias

- Modelo puramente de vision: no procesa texto ni tiene capacidades linguisticas; la ausencia de idiomas es esperada.
- La model card no documenta sesgos, dominios de entrenamiento ni condiciones de fallo (superficies reflectantes, escenas nocturnas, objetos transparentes), por lo que el comportamiento fuera de distribucion no esta caracterizado.
- Riesgo de alucinacion en profundidad: como todo estimador monocular, puede producir mapas inconsistentes en escenas ambiguas o con oclusiones severas; no se han publicado metricas de error en esta ficha.
- La resolucion de entrada esta fijada a 518x518 en las exportaciones precompiladas; para otras resoluciones es necesario reexportar con la libreria AI Hub Models.
- Los ficheros estan optimizados para chipsets Qualcomm; su ejecucion en otros aceleradores requiere usar la exportacion ONNX o recompilar.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones de los modelos base originales de Depth-Anything-V2 y de las herramientas de Qualcomm AI Hub.
- El repositorio ocupa 5,8 GB, aunque el checkpoint individual en float es de 94,3 MB; el espacio extra corresponde a los distintos formatos y precisiones exportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Depth-Anything-V2
- Modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/depth_anything_v2
- Libreria Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/depth_anything_v2
- Implementacion en transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/depth_anything
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia (arXiv:2406.09414): https://arxiv.org/abs/2406.09414
