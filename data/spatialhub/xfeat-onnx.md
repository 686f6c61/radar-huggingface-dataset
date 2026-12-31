# SpatialHub/xfeat-onnx

## Resumen

XFeat ONNX es un paquete de pesos en formato ONNX de XFeat (*Accelerated Features*), un modelo convolucional ligero para deteccion de puntos clave locales dispersos, extraccion de descriptores de 64 dimensiones y correspondencia visual entre imagenes. Lo desarrolla SpatialHub como exportacion optimizada del modelo original publicado en CVPR 2024 por Potje, Cadar, Araujo, Martins y Nascimento.

El problema que resuelve es la extraccion de caracteristicas locales en entornos sin PyTorch en tiempo de ejecucion: el modelo exportado en opset 17 con lote y dimensiones espaciales dinamicas (multiplos de 32) permite ejecutar deteccion y matching en CPU o GPU usando unicamente un runtime ONNX. El repositorio contiene un unico fichero de aproximadamente 2,66 MB en FP32, lo que lo hace especialmente adecuado para aplicaciones de vision por computador con presupuesto de memoria y computo muy reducido.

Su relevancia actual radica en que ofrece un pipeline completo de matching local (puntos clave, descriptores y mapa de fiabilidad) con huella de memoria minima y licencia Apache-2.0, lo que facilita su integracion en SLAM, reconstruccion 3D, registro de imagenes y sistemas de navegacion visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional ligera (dense head de XFeat) para extraccion de caracteristicas locales |
| Parametros totales | No disponible (tamano del fichero ONNX FP32: aproximadamente 2,66 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada `(B, 3, H, W)` con `H, W >= 32` y divisibles por 32) |
| Tipos de cuantizacion | No disponible; el repositorio solo incluye exportacion FP32 |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, lote y dimensiones espaciales dinamicas) |

## Arquitectura y entrenamiento

XFeat es una red convolucional disenada para deteccion y descripcion de caracteristicas locales con coste computacional bajo. Esta exportacion corresponde a la dense head: recibe tensores de imagen normalizados en el rango `[0, 1]` de forma `(B, 3, H, W)` con `H` y `W` mayores o iguales que 32 y divisibles por 32, y produce tres salidas. `descriptors` tiene forma `(B, 64, H/8, W/8)` con descriptores locales densos normalizados en L2; `keypoints` tiene forma `(B, 1, H, W)` como mapa de calor desplegado de probabilidad de punto clave; y `reliability` tiene forma `(B, 1, H/8, W/8)` como mapa de confianza espacial.

La exportacion se realizo en ONNX opset 17 con dimensiones de lote y espaciales dinamicas, lo que permite procesar imagenes de distinto tamano sin reexportar el modelo y ejecutar inferencia sin PyTorch en tiempo de ejecucion. Los datos de entrenamiento originales (numero de imagenes o tokens, composicion del dataset, uso de tecnicas de ajuste por refuerzo) no se detallan en la informacion disponible. La publicacion original de XFeat aparece en las actas de CVPR 2024, paginas 2682-2691, con DOI 10.1109/CVPR52733.2024.00259.

## Capacidades

- Deteccion de puntos clave locales dispersos mediante el mapa de calor `keypoints`.
- Extraccion de descriptores locales densos de 64 dimensiones, normalizados en L2.
- Estimacion de fiabilidad espacial por region mediante el mapa `reliability`.
- Correspondencia visual entre imagenes, con seleccion top-k de puntos clave, supresion no maxima (NMS) e interpolacion de descriptores segun la libreria `spatialhub`.
- Matching por vecino mas cercano mutuo, con umbral de similitud coseno configurable (`min_cossim`).
- Inferencia en CPU y GPU mediante runtime ONNX, sin dependencia de PyTorch.
- Procesamiento por lotes dinamicos y admitir resoluciones espaciales variables en multiplos de 32.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, audio ni atencion conversacional.

## Casos de uso

- Reconstruccion 3D y fotogrametria: extraer puntos clave y descriptores con `XFeat.extract` en cada imagen de un conjunto y emparejarlos con `match` para estimar poses relativas y triangular nubes de puntos; el coste de memoria de 2,66 MB en FP32 permite ejecutarlo en equipos modestos.
- Registro de imagenes y estimacion de homografias: emparejar dos vistas de una misma escena con un umbral de similitud coseno (por ejemplo `min_cossim=0.82`) para calcular transformaciones geometricas en pipelines de vision clasica.
- SLAM visual y odometria: usar la salida `keypoints` y `descriptors` en cada fotograma para tracking de caracteristicas entre imagenes consecutivas, con la ventaja de ejecutarse en CPU sin GPU dedicada.
- Navegacion asistida y localizacion visual: almacenar descriptores de referencia de un entorno y consultarlos en tiempo de ejecucion para identificar la posicion de la camara mediante matching por vecino mas cercano mutuo.
- Control de calidad industrial: comparar imagenes de una pieza o superficie frente a una referencia para detectar desplazamientos o defectos mediante correspondencia de puntos clave, con latencia reducida en dispositivos de borde.
- Superposicion y *stitching* de imagenes: alinear panoramicas o imagenes aereas solapadas emparejando caracteristicas y estimando la transformacion entre pares antes de la fusion.
- Investigacion en vision por computador: servir como linea base reproducible de extraccion de caracteristicas locales para evaluar algoritmos de matching, RANSAC o cuantizacion sin depender de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se incluyen metricas de mAP, precision de pose ni tasas de correspondencia correcta para esta exportacion concreta. El unico dato objetivo de rendimiento es el tamano del artefacto (aproximadamente 2,66 MB en FP32) y el hecho de que la exportacion admite lote y dimensiones espaciales dinamicas, lo que evita recompilaciones al variar la resolucion de entrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa aproximadamente 2,66 MB en FP32 y los mapas intermedios escalan con `B`, `H` y `W`, por lo que el consumo dominado por activaciones depende de la resolucion de entrada.
- GPU recomendadas: no hay recomendaciones publicadas; al tratarse de un modelo convolucional ligero de ~2,66 MB, es viable en GPU de gama media y alta (por ejemplo, RTX 3090/4090, A100, H100) y en GPUs integradas mediante runtime ONNX.
- Cabe en GPU de consumo: si, en cualquier GPU con soporte ONNX Runtime, incluida gama baja y GPUs integradas, por el tamano minimo de los pesos.
- Ejecucion en CPU: si, es uno de los objetivos explicitos de la exportacion ONNX.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), la libreria `spatialhub` con `XFeat(top_k=4096, detection_threshold=0.05)` para NMS, seleccion top-k, interpolacion de descriptores y matching mutuo; conversiones a otros runtimes ONNX compatibles no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles; no se aportan mediciones por imagen ni comparativas frente a la version PyTorch.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del artefacto | Descriptores | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XFeat ONNX (este repositorio) | CNN ligera, exportacion ONNX | ~2,66 MB (FP32) | 64 dimensiones, L2-normalizados | Apache-2.0 | ONNX; libreria `spatialhub` |
| XFeat original (PyTorch) | CNN ligera | No disponible en esta informacion | 64 dimensiones | Apache-2.0 (upstream) | Pesos PyTorch; citado en CVPR 2024 |
| SuperPoint | CNN con deteccion y descripcion (heavy) | No disponible en esta informacion | 256 dimensiones | No disponible en esta informacion | No disponible en esta informacion |
| DISK / ALIKED | CNN de matching local | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion |

La comparativa cuantitativa de exactitud, velocidad y memoria con estos modelos alternativos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de vision por computador; no procesa texto, audio ni otros dominios. Cualquier expectativa de capacidades linguisticas o conversacionales no aplica.
- Rendimiento dependiente de la resolucion: las entradas deben cumplir `H, W >= 32` y ser divisibles por 32; resoluciones no conformes requieren recorte o reescalado previo.
- El mapa `descriptors` tiene resolucion `H/8 x W/8`, por lo que la densidad de puntos clave esta acotada por esa rejilla espacial.
- No se han publicado metricas de exactitud para esta exportacion (mAP, precision de pose, recall de correspondencias); no hay garantia documentada de que el comportamiento coincida exactamente con la version PyTorch original.
- Riesgo de falsos positivos en matching en escenas sin textura, con cambios drasticos de iluminacion, vistas ocluidas o superficies repetitivas; se recomienda aplicar verificacion geometrica posterior (RANSAC u homografia) y ajustar `min_cossim`.
- La licencia Apache-2.0 permite uso comercial con atribucion y aviso de cambios; el autor indica que son pesos preconvertidos para inferencia bajo la licencia upstream Apache-2.0.
- Solo se distribuye FP32; no hay pesos cuantizados (FP16, INT8) en el repositorio, lo que limita la reduccion de memoria y latencia a la que se logre manualmente con herramientas ONNX.
- El repositorio registra 0 descargas y 0 likes y el unico codigo de carga documentado es la libreria externa `spatialhub`, por lo que la validacion comunitaria es inexistente.
- No se documenta idioma, cobertura geografica ni sesgos en la model card; los sesgos se limitan a posibles sesgos del dataset de entrenamiento original, cuya composicion no se describe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SpatialHub/xfeat-onnx
- Libreria `spatialhub` (GitHub): https://github.com/spatialhub-ai/spatialhub
- Publicacion original XFeat en CVPR 2024 (DOI: 10.1109/CVPR52733.2024.00259): https://doi.org/10.1109/CVPR52733.2024.00259
