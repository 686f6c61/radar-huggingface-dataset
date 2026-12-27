# rawanai966/FCPE-pitch-ONNX

## Resumen

FCPE (Fast Context-based Pitch Estimation) es un modelo neuronal pequeno de estimacion de tono fundamental (F0) para audio monotonico, desarrollado por Yuxin Luo, Ruoyi Zhang, Lu-Chuan Liu, Tianyu Li y Hangyu Liu, con repositorio upstream en CNChTu/FCPE. Este repositorio, publicado por rawanai966, no contiene pesos nuevos: es una conversion del checkpoint `fcpe_c_v001.pt` (10,8 M de parametros) a ONNX, con cuatro grafos que comparten contrato de entrada y salida.

La relevancia de esta ficha esta en la cuantizacion: el build int8 estatico ocupa 11,3 MB, procesa unas 250 veces el tiempo real en un solo nucleo de CPU y se mantiene a 2,84 cents de RMVPE en voz cantada, segun los datos del autor. El modelo es util para estimacion de tono en tiempo real en dispositivos con recursos limitados, donde un tracker tipo RMVPE o CREPE resulta demasiado caro.

La arquitectura del modelo original es una red convolucional con contexto, entrenada para predecir contornos F0 sobre audio melodico. El export ONNX utiliza opset 17 y anade una operacion `nan_to_num` antes del clamp de salida para evitar NaN en tramas no sonoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional con contexto (FCPE, Fast Context-based Pitch Estimation) |
| Parametros totales | 10,8 M (checkpoint original `fcpe_c_v001.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventana de contexto interna de la red, sin dato en tokens |
| Tipos de cuantizacion | float32, float16, int8 estatico (QDQ per-channel) e int4 weight-only |
| Idiomas soportados | No aplica (modelo de audio, sin dependencia de idioma) |
| Licencia | MIT (Copyright 2023 CN_ChiTu) |
| Formato de pesos | ONNX (opset 17); checkpoint original en PyTorch `.pt` |

| Fichero ONNX | Tamano | Contenido |
|---|---|---|
| `fcpe_mel2f0_fp32.onnx` | 43.336.935 bytes | float32, referencia |
| `fcpe_mel2f0_fp16.onnx` | 21.696.508 bytes | pesos float16, E/S float32 |
| `fcpe_mel2f0_int8_static.onnx` | 11.316.952 bytes | int8 estatico, el recomendado |
| `fcpe_mel2f0_int4_weightonly.onnx` | 6.281.040 bytes | int4 weight-only, referencia de tamano |

## Arquitectura y entrenamiento

FCPE es un estimador de tono convolucional con contexto, disenado especificamente para audio monotonico (voz hablada y cantada). El export mantiene el grafo original con una modificacion: el decodificador de argmax local divide por la suma de saliencia en una ventana, y en tramas no sonoras esa suma es cero; el operador de division enmascarado de PyTorch devolvia 0 mientras la aritmetica IEEE devolvia NaN. El export anadio `nan_to_num` antes del clamp de salida; sin el, el primer clip de prueba producia 66 tramas NaN de 728.

El modelo fue entrenado por los autores en el repositorio CNChTu/FCPE (commit `6a149c1afb1c7e7821b71869dfb31ad50c95b516`). Esta ficha no dispone de datos sobre el numero de tokens, la composicion del dataset de entrenamiento ni si se aplico RLHF o DPO, por lo que se indica como no disponible. La receta de mel, el salto de trama de 10 ms y el clamp de salida a 2000 Hz se mantienen sin cambios respecto al checkpoint original.

## Capacidades

- Estimacion de frecuencia fundamental (F0) sobre audio monotonico: voz hablada y voz cantada.
- Clasificacion por trama entre audio sonoro y no sonoro (decision voiced/unvoiced).
- Salida en mel a F0: la entrada es un espectrograma mel y la salida es el contorno F0.
- Inferencia en tiempo real: 250 veces tiempo real con int8 en un solo nucleo de CPU y 77 veces con float32.
- Cuantizacion agresiva (int8 estatico e int4 weight-only) con precision de pocos cents frente al float32.
- Extraccion de pitch para tareas de afineacion, correccion tonica y control de sintesis.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision; no es un modelo de lenguaje.

## Casos de uso

- Correccion de afinacion en daos DAW: usar `fcpe_mel2f0_int8_static.onnx` para extraer el contorno F0 de la voz cantada en tiempo real y aplicar desplazamientos de semitono o de cents en el pipeline de correccion.
- Transcripcion melodica de voz cantada: alimentar la salida F0 junto con la decision voiced/unvoiced a un modulo de segmentacion para generar notas musicales por intervalos de 10 ms.
- KTV y karaoke en dispositivos moviles: estimacion de pitch en streaming con 11,3 MB de памяти y 250 veces tiempo real en un nucleo, adecuada para moviles Android sin acelerador dedicado.
- Deteccion de voz activa basada en pitch: usar las tramas marcadas como voiced/unvoiced como senal auxiliar en pipelines de VAD para filtrar ruido de fondo con componentes tonales.
- Analisis de calidad vocal en produccion broadcast: medir estabilidad y vibrato a partir del contorno F0 con latencias por debajo de la trama de 10 ms.
- Control de sintesis y hablar cantando: como condicionamiento de pitch para modelos vocales tipo DDSP o modelos neuronales de sintesis, que requieren un contorno F0 preciso por trama.
- Herramientas de analisis acustico para investigacion: biblioteca ligera que reemplaza a RMVPE en entornos sin GPU, con una diferencia de 2,84 cents en voz cantada segun el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta las siguientes metricas de fidelidad y velocidad, tratadas como datos del repositorio:

| Metrica | Valor |
|---|---|
| Velocidad int8 estatico | 250x tiempo real, un nucleo CPU |
| Velocidad float32 | 77x tiempo real, un nucleo CPU |
| Precisión int8 vs RMVPE en voz cantada | 2,84 cents |
| Precisión fp16 vs float32 (tono de prueba de 3 s) | 0,99 cents mediana; 1,67 cents en percentil 99 |
| Decision voiced/unvoiced fp16 vs float32 | Identica en todas las tramas |
| Tramas NaN en export sin `nan_to_num` | 66 de 728 |
| Tramas NaN en export publicado | 0 |

## Requisitos de hardware

- VRAM o memoria de inferencia estimada: 11,3 MB en int8 estatico, 21,7 MB en fp16, 43,3 MB en fp32 y 6,3 MB en int4 weight-only; el pico real incluye las buffers de activacion, no cuantificados aqui.
- GPU recomendadas: no se han publicado pruebas con GPU en la informacion disponible; el modelo se ha validado en CPU.
- Cabe en GPU consumer: si, cualquier GPU con soporte ONNX Runtime, incluido CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (libreria declarada para el repo), con soporte de operadores QDQ int8; el modelo int4 weight-only se ejecuta a velocidad float32, no a velocidad int8.
- Latencia y throughput: 250x tiempo real en int8 sobre un nucleo CPU y 77x en float32; la diferencia fp16 contra fp32 es de tamano, no de velocidad.

## Comparativa con modelos similares

| Modelo | Tamano de referencia | Cuantizacion / formato | Rendimiento | Licencia |
|---|---|---|---|---|
| FCPE ONNX (esta ficha) | 11,3 MB int8 | ONNX int8, fp16, fp32, int4 | 250x RT en int8; 2,84 cents de RMVPE | MIT |
| FCPE original (PyTorch) | 43,3 MB `.pt` | Solo float32 | 10,8 M parametros, referencia de precision | MIT |
| RMVPE | No disponible | No disponible | Referencia de precision en voz cantada (2,84 cents por encima de FCPE segun el autor) | No disponible |
| Paper checkpoint `DDSP_200k.pt` | No disponible | No disponible | Modelo distinto, no usado en esta conversion | CC-BY-NC-SA-4.0 |

El modelo y sus pesos siguen el checkpoint `fcpe_c_v001.pt` del paquete PyPI `torchfcpe` 0.0.4; el checkpoint del articulo `DDSP_200k.pt`, publicado en ChiTu/FCPE bajo CC-BY-NC-SA-4.0, es un modelo diferente y no se ha incluido en esta conversion.

## Limitaciones y advertencias

- Solo audio monotonico: la estimacion de F0 sobre polifonia o mezclas no esta soportada por diseno.
- En tramas no sonoras, el decodificador del grafo original produce NaN; si se re-exporta o se reimplementa el decodificador hay que conservar el `nan_to_num` previo al clamp.
- El clamp de salida a 2000 Hz limita el rango de F0 estimable.
- La ventana de contexto y el salto de trama estan fijos en 10 ms; no es configurable en este repositorio.
- El int4 weight-only es una referencia de tamano: no hay runtime Android que ejecute convoluciones de 4 bits y se ejecuta a velocidad float32.
- La cuantizacion int8 se calibro con clips reservados fuera del conjunto de prueba; no se dispone de los datos de calibracion.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre su composicion.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; el checkpoint original se distribuye dentro del paquete y el repositorio upstream bajo MIT.
- El modelo no esta pensado para tareas de generacion de lenguaje, reconocimiento de contenido ni vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rawanai966/FCPE-pitch-ONNX
- Repositorio PyTorch de los pesos: https://huggingface.co/rawanai966/FCPE-pitch-PyTorch
- Repositorio upstream: https://github.com/CNChTu/FCPE
- Checkpoint en el upstream: https://github.com/CNChTu/FCPE/blob/6a149c1afb1c7e7821b71869dfb31ad50c95b516/torchfcpe/assets/fcpe_c_v001.pt
- Licencia upstream: https://github.com/CNChTu/FCPE/blob/main/LICENSE
- Articulo: https://arxiv.org/abs/2509.15140
- Checkpoint del articulo (CC-BY-NC-SA-4.0): https://huggingface.co/ChiTu/FCPE
