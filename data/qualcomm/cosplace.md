# qualcomm/CosPlace

## Resumen

CosPlace es un modelo de visión por computador especializado en reconocimiento visual de lugares (visual place recognition, VPR). Extrae un descriptor compacto de 512 dimensiones a partir de una imagen a pie de calle, que después se compara contra una base de datos de imágenes georreferenciadas para estimar dónde se tomó la fotografía. El modelo original fue desarrollado por el grupo de investigación de Berton y colaboradores, y esta ficha corresponde a la versión optimizada y empaquetada por Qualcomm para dispositivos con aceleración NPU.

La arquitectura es una red ResNet18 con 11,6 millones de parámetros y una resolución de entrada de 512x512 píxeles. El repositorio de Qualcomm no distribuye los pesos en formato estándar de Hugging Face, sino artefactos pre-exportados en ONNX, QNN_DLC y TFLITE, listos para desplegar en chipsets Snapdragon y Dragonwing. Se ofrece una variante cuantizada w8a8_mixed_fp16 que mantiene las operaciones de potencia de la capa GeM en fp16 para preservar la precisión.

Su relevancia actual radica en que permite ejecutar localización visual en el propio dispositivo (edge) con latencias inferiores a 2 ms en chipsets de gama alta, sin depender de la nube, lo que resulta crítico en robótica, navegación asistida y aplicaciones móviles de geolocalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (backbone CNN) con capa de agregación GeM |
| Parametros totales | 11,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | float; w8a8_mixed_fp16 |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE; checkpoint original ResNet18_512_cosplace.pth |

## Arquitectura y entrenamiento

CosPlace emplea una ResNet18 como extractor de características, seguida de una capa de agregación GeM (generalized mean pooling) que produce un descriptor de 512 dimensiones. La imagen de entrada se redimensiona a 512x512 píxeles. El tamaño del modelo en precisión float es de 43,6 MB.

Según la información disponible, el entrenamiento se basa en el enfoque de clasificación por particiones que da nombre al modelo (CosPlace), aunque los detalles concretos sobre volumen de tokens, composición del dataset o uso de técnicas de refuerzo no están disponibles en la información proporcionada. La innovación destacable en la versión de Qualcomm es la cuantización w8a8_mixed_fp16, que mantiene las operaciones Pow de la capa GeM en fp16 para evitar pérdida de precisión, mientras el resto de la red se ejecuta en enteros de 8 bits.

## Capacidades

- Extracción de descriptores visuales de 512 dimensiones a partir de imágenes a pie de calle.
- Reconocimiento visual de lugares a gran escala mediante comparación contra bases de datos georreferenciadas.
- Estimación de la ubicación de una fotografía a partir de su contenido visual.
- Ejecución optimizada en NPU de chipsets Qualcomm (Snapdragon y Dragonwing).
- Inferencia de baja latencia (entre 0,625 ms y 7,7 ms según chipset y precisión).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un modelo puramente de visión.

## Casos de uso

- Localización en interiores y exteriores para robótica móvil: el modelo permite que un robot autónomo estime su posición comparando la imagen de su cámara contra un mapa de referencias georreferenciadas, con latencias inferiores a 2 ms en NPU.
- Navegación asistida en dispositivos móviles: aplicaciones Android pueden ejecutar la extracción de descriptores en el NPU del propio teléfono, sin enviar imágenes a la nube, reduciendo latencia y preservando la privacidad.
- Reconocimiento de lugares para realidad aumentada: anclaje de contenido virtual a ubicaciones físicas mediante la coincidencia del descriptor extraído con una base de datos de puntos de interés.
- Vehículos autónomos y drones: localización visual como complemento al GPS en entornos urbanos o con señal degradada, aprovechando el bajo consumo energético de la inferencia en NPU.
- Sistemas de vigilancia y análisis de imágenes: agrupación y búsqueda de imágenes por similitud de ubicación en grandes volúmenes de capturas.
- Aplicaciones de accesibilidad: asistencia a personas con discapacidad visual mediante la identificación del entorno a partir de una imagen capturada por la cámara del dispositivo.
- Verificación de integridad de datos geoespaciales: comprobación de que las coordenadas declaradas de una imagen coinciden con su contenido visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (como recall@N en datasets de VPR) en la información disponible. La model card sí incluye métricas de rendimiento de inferencia por chipset:

| Modelo | Runtime | Precisión | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|---|
| CosPlace | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 1,892 | 0-155 | NPU |
| CosPlace | ONNX | float | Snapdragon 8 Elite For Galaxy | 2,254 | 0-149 | NPU |
| CosPlace | ONNX | float | Snapdragon X2 Elite | 2,22 | 3-3 | NPU |
| CosPlace | ONNX | float | Snapdragon X Elite | 4,094 | 20-20 | NPU |
| CosPlace | ONNX | float | Snapdragon 8 Gen 1 | 7,079 | 3-165 | NPU |
| CosPlace | ONNX | w8a8_mixed_fp16 | Snapdragon 8 Elite Gen 5 For Galaxy | 0,625 | 3-47 | NPU |
| CosPlace | ONNX | w8a8_mixed_fp16 | Snapdragon 8 Elite For Galaxy | 0,756 | 0-43 | NPU |
| CosPlace | ONNX | w8a8_mixed_fp16 | Snapdragon X2 Elite | 0,667 | 1-1 | NPU |
| CosPlace | ONNX | w8a8_mixed_fp16 | Snapdragon X Elite | 1,511 | 9-9 | NPU |
| CosPlace | ONNX | w8a8_mixed_fp16 | Snapdragon 8 Gen 1 | 1,691 | 1-70 | NPU |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en float ocupa 43,6 MB de pesos; la memoria pico medida en dispositivo varía entre 1 MB y 165 MB según chipset y precisión.
- GPU recomendadas: el modelo está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275, IQ-9075, QCS8550, QCS8450, entre otros). No se proporcionan requisitos para GPU de escritorio.
- Cabe en dispositivos móviles y de borde (edge) con NPU Qualcomm; no se especifican requisitos para GPU de consumo como RTX 4090.
- Opciones de despliegue: artefactos pre-exportados en ONNX (con ONNX Runtime 1.30.0 y QAIRT 2.51), QNN_DLC y TFLITE; exportación personalizada mediante la librería Qualcomm AI Hub Models (v0.70.0).
- Latencia y throughput estimados: entre 0,625 ms y 7,696 ms por inferencia en los chipsets listados, con la variante cuantizada w8a8_mixed_fp16 aproximadamente 2-3 veces más rápida que la versión float.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precisión en la información proporcionada para comparar con alternativas de la misma categoría (como NetVLAD, MixVPR o EigenPlaces). A continuación se comparan únicamente los aspectos estructurales conocidos:

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| CosPlace (Qualcomm) | 11,6 M | Imagen 512x512 | MIT | Pesos ONNX, QNN_DLC y TFLITE en Hugging Face |
| NetVLAD | no disponible | no disponible | no disponible | no disponible |
| MixVPR | no disponible | no disponible | no disponible | no disponible |
| EigenPlaces | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para reconocimiento visual de lugares; no genera texto ni responde a instrucciones.
- Los descriptores están entrenados para imágenes a pie de calle; su rendimiento puede degradarse en entornos interiores, condiciones nocturnas o cambios estacionales severos.
- El riesgo de emparejamiento erróneo existe en escenarios con apariencia visual repetitiva (fachadas similares, paisajes homogéneos).
- La variante cuantizada w8a8_mixed_fp16 puede introducir una ligera pérdida de precisión respecto a la versión float, aunque el mantenimiento de las operaciones Pow en fp16 mitiga este efecto.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las condiciones de los artefactos pre-exportados y de la librería Qualcomm AI Hub Models.
- La información sobre el dataset de entrenamiento y los benchmarks de precisión no está disponible en la model card, lo que dificulta evaluar su rendimiento frente a alternativas.
- El despliegue está orientado a chipsets Qualcomm; en otras plataformas habría que usar la exportación ONNX genérica, sin las optimizaciones de NPU.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/CosPlace
- Implementación original de CosPlace: https://github.com/gmberton/CosPlace
- Librería Qualcomm AI Hub Models (CosPlace): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/cosplace
- Qualcomm AI Hub (modelo CosPlace): https://aihub.qualcomm.com/models/cosplace
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia: https://arxiv.org/abs/2204.02287
