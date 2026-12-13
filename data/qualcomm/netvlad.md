# qualcomm/NetVLAD

## Resumen

NetVLAD es un modelo de visión por computador para reconocimiento visual de lugares (*visual place recognition*), es decir, identificar en qué ubicación física se tomó una imagen comparándola con una base de datos de referencias geolocalizadas. Lo desarrolla Qualcomm como parte de su catálogo Qualcomm AI Hub Models, que distribuye pesos preexportados y optimizados para ejecutarse en la NPU de sus chipsets (Snapdragon y Dragonwing). El modelo original procede de la implementación de referencia de Nanne van Noord sobre el trabajo académico de Arandjelovic et al. (arXiv:1511.07247).

Técnicamente no es un modelo generativo ni un transformer: es una CNN con backbone VGG-16 que agrega descriptores locales densos en un único descriptor VLAD de 32.768 dimensiones, normalizado en L2, mediante una asignación soft diferenciable a centroides aprendidos. Ese vector compacto permite recuperación por vecino más cercano entre imágenes tomadas bajo condiciones muy distintas (iluminación, estación, punto de vista).

Su relevancia actual es de despliegue: Qualcomm publica artefactos ONNX y QNN_DLC listos para inferencia en NPU con latencias de 7 a 42 ms según chipset, lo que lo hace útil para robótica, navegación asistida y localización en dispositivos de borde sin conexión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN con backbone VGG-16 y capa de agregación NetVLAD (VLAD con asignación soft diferenciable) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen) |
| Tipos de cuantización | float; w8a8_mixed_int16 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC (además de pesos PyTorch en el repositorio original) |

## Arquitectura y entrenamiento

El modelo sigue el diseño original de NetVLAD: una red convolucional VGG-16 preentrenada extrae un mapa de descriptores locales densos de la imagen; sobre ese mapa, la capa NetVLAD calcula para cada uno de los K centroides aprendidos una asignación soft (softmax sobre las distancias) y acumula los residuales, produciendo una matriz K x D que se aplana y normaliza en L2. En esta implementación el descriptor resultante tiene 32.768 dimensiones. El entrenamiento original es débilmente supervisado: se usan pares de imágenes con etiquetas de proximidad geográfica (positivos y negativos) y una pérdida de ranking tipo triplet, sin necesidad de correspondencias pixel a pixel.

Qualcomm no documenta en esta model card el número de tokens, la composición exacta del dataset ni si hubo ajuste adicional sobre los pesos originales; la ficha se limita a indicar que parte de la implementación de pytorch-NetVlad. La innovación destacable no está en el entrenamiento sino en el pipeline de despliegue: compilación con Qualcomm AI Hub Workbench (QAIRT 2.51), exportación a ONNX Runtime 1.30.0 y a QNN_DLC, y ejecución íntegra en NPU con precisión mixta w8a8/int16.

## Capacidades

- Extracción de descriptores globales de imagen para reconocimiento visual de lugares.
- Recuperación por similitud (nearest-neighbour) sobre descriptores de 32.768 dimensiones normalizados en L2.
- Imagen clasificación a nivel de pipeline, orientada a tareas de *retrieval* y localización.
- Robustez frente a cambios de iluminación, estación y punto de vista, según el diseño del NetVLAD original.
- Ejecución en NPU de chipsets Qualcomm con latencias de milisegundos de un dígito en gama alta.
- Soporte de exportación con pesos personalizados, formas de entrada personalizadas y configuraciones de dispositivo/runtime propias.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Localización de vehículos y robots: el descriptor VLAD permite consultar una base de datos de imágenes georreferenciadas y estimar la posición aproximada del vehículo; encaja en navegación autónoma por su latencia de 7-11 ms en Snapdragon 8 Elite.
- Reidentificación de lugares en drones: con 19 ms en Snapdragon X Elite, se puede ejecutar en bucle cerrado sobre vídeo para corregir deriva de odometría visual.
- Realidad aumentada anclada al entorno: reconocer la escena para superponer contenido sin GPS, usando la recuperación por vecino más cercano sobre descriptores compactos.
- Sistemas de asistencia a la conducción en plataformas SA8295P/SA8650P: Qualcomm publica artefactos QNN_DLC para estos chipsets de automoción con latencias de ~36-40 ms, adecuadas para tareas de segundo plano.
- Indexación y búsqueda de archivos fotográficos por ubicación: generar descriptores para una fototeca y agrupar imágenes del mismo sitio sin metadatos EXIF.
- Robótica de bajo consumo en Dragonwing IQ-8275/IQ-9075: con 37-42 ms y un rango de memoria pico de 3-8 MB, es viable en dispositivos embebidos con presupuesto térmico y energético ajustado.
- Detección de cambios en infraestructuras: comparar descriptores de imágenes de inspección tomadas en fechas distintas para señalar ubicaciones con alteraciones.

## Benchmarks y rendimiento

La model card no publica métricas de calidad de recuperación (Recall@N, precisión de localización). Solo incluye una tabla de rendimiento de inferencia por chipset, que se reproduce parcialmente:

| Runtime | Precisión | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 7,164 | 4 - 148 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 8,287 | 0 - 149 | NPU |
| ONNX | float | Snapdragon X2 Elite | 10,529 | 4 - 4 | NPU |
| ONNX | float | Snapdragon X Elite | 19,277 | 27 - 27 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 Mobile | 36,019 | 4 - 192 | NPU |
| QNN_DLC | float | Snapdragon 8 Elite Gen 6 Mobile | 7,415 | 0 - 143 | NPU |
| QNN_DLC | float | Snapdragon 8 Gen 1 Mobile | 35,893 | 0 - 187 | NPU |
| QNN_DLC | float | Qualcomm Dragonwing IQ-8275 | 41,795 | 0 - 3 | NPU |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- Inferencia diseñada para NPU de chipsets Qualcomm; los artefactos publicados son ONNX y QNN_DLC, no GGUF.
- VRAM estimada: no aplica en el sentido de GPU de escritorio; la memoria pico reportada oscila entre 0 y 192 MB según chipset y runtime.
- Chipsets validados: Snapdragon 8 Elite Extreme Gen 6, 8 Elite Gen 6, 8 Elite Gen 5 For Galaxy, 8 Elite For Galaxy, 8 Gen 1, X2 Elite, X Elite; Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550; QCS8450; SA8650P, SA8255P, SA8295P.
- No se documenta ejecución en GPU consumer (RTX 4090, etc.) ni en A100/H100; el modelo es de borde.
- Opciones de despliegue: ONNX Runtime 1.30.0 con QAIRT 2.51, o QNN_DLC con QAIRT 2.51; exportación personalizada mediante la librería `qai_hub_models` (v0.68.0).
- Latencia: de 7,16 ms (Snapdragon 8 Elite Extreme Gen 6) a 42,38 ms (Dragonwing IQ-8275) en los datos publicados.
- Throughput: no disponible de forma explícita; puede estimarse a partir de la latencia por imagen.

## Comparativa con modelos similares

| Modelo | Arquitectura | Dimensión del descriptor | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NetVLAD (Qualcomm) | VGG-16 + NetVLAD | 32.768 | imagen | MIT | Hugging Face + Qualcomm AI Hub |
| NetVLAD original (relja/netvlad) | VGG-16 + NetVLAD | 4.096 (configuración típica) | imagen | licencia del proyecto original | GitHub |
| pytorch-NetVlad (Nanne) | VGG-16 + NetVLAD | configurable | imagen | no disponible | GitHub |

No se dispone en la información proporcionada de datos comparativos de rendimiento (Recall@N) frente a alternativas como CosPlace o EigenPlaces, por lo que la comparación cuantitativa de calidad queda como no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling; cualquier uso conversacional es inválido.
- Dependencia de la base de datos de referencia: la calidad de la localización depende de la cobertura y actualidad de las imágenes georreferenciadas.
- Sensibilidad a cambios extremos de apariencia (nieve, obras, vegetación estacional) no cuantificada en la model card.
- No se documentan sesgos ni evaluación de equidad; al ser un modelo de recuperación visual, puede degradarse en entornos poco representados en el conjunto de referencia.
- Riesgo de falsos positivos en recuperación: lugares visualmente similares pueden confundirse; conviene validar con umbrales de distancia y verificación geométrica posterior.
- La licencia del repositorio es MIT, pero la licencia de la implementación original de NetVLAD se rige por el proyecto relja/netvlad; revisar compatibilidad antes de uso comercial.
- Los artefactos publicados están atados a versiones concretas de QAIRT (2.51) y ONNX Runtime (1.30.0); cambios de versión pueden requerir reexportación.
- No hay métricas de calidad publicadas en esta ficha; no debe asumirse un rendimiento de recuperación concreto sin evaluarlo en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/NetVLAD
- Página en Qualcomm AI Hub: https://aihub.qualcomm.com/models/netvlad
- Repositorio de exportación (v0.68.0): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/netvlad
- Workbench de Qualcomm AI Hub: https://workbench.aihub.qualcomm.com
- Implementación de referencia en PyTorch: https://github.com/Nanne/pytorch-NetVlad
- Implementación original de NetVLAD: https://github.com/relja/netvlad
- Licencia de la implementación original: https://github.com/relja/netvlad/blob/master/LICENCE
- Paper original: https://arxiv.org/abs/1511.07247
