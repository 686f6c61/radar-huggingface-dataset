# qualcomm/MobileFaceNet

## Resumen

MobileFaceNet es una red neuronal convolucional (CNN) compacta especializada en verificación facial, publicada por Qualcomm en su repositorio Qualcomm AI Hub Models. El modelo recibe una imagen de rostro de 112x112 píxeles y la proyecta en un embedding de 128 dimensiones; la comparación entre dos embeddings mediante similitud coseno determina si pertenecen a la misma persona. Su diseño prioriza la eficiencia: convoluciones depthwise-separables y bloques residuales invertidos de estilo MobileNetV2 mantienen el cómputo por debajo del millón de parámetros, con un peso en coma flotante de aproximadamente 4 MB.

El modelo se distribuye como una receta de dos etapas: un detector RetinaFace a 640x640 localiza el rostro y MobileFaceNet a 112x112 calcula la representación. Ambos componentes se compilan y perfilan conjuntamente para el hardware objetivo, de modo que las cifras de latencia publicadas cubren el pipeline completo. La precisión reportada es del 99,48 % en el benchmark LFW, medida con los landmarks propios del dataset y por tanto independiente del detector.

La relevancia actual de esta ficha reside en su orientación a despliegue en el borde: Qualcomm proporciona artefactos preexportados en ONNX, QNN_DLC y TFLite, con variantes en coma flotante y cuantización w8a16, además de la librería ai-hub-models para recompilar con pesos o formas de entrada personalizados. Está pensado para ejecutarse sobre la NPU de chipsets Snapdragon y Dragonwing, con latencias inferiores al milisegundo en varios de ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con convoluciones depthwise-separables y bloques residuales invertidos (estilo MobileNetV2) |
| Parametros totales | 1 M (aproximadamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 112x112 píxeles) |
| Tipos de cuantizacion | float y w8a16 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLite; checkpoint original mobilefacenet.pt (PyTorch) |

## Arquitectura y entrenamiento

MobileFaceNet es una CNN de tipo feed-forward diseñada para extracción de características faciales. Emplea convoluciones depthwise-separables y bloques residuales invertidos inspirados en MobileNetV2, lo que reduce el coste computacional y el número de parámetros hasta aproximadamente 1 M. La salida es un vector de 128 dimensiones que actúa como firma biométrica del rostro; la verificación se realiza comparando dos vectores con similitud coseno.

El entrenamiento se llevó a cabo con la función de pérdida ArcFace sobre el dataset MS-Celeb-1M, según indica la model card. No se especifican en la información disponible el número de tokens (no aplica), la composición detallada del dataset ni si hubo etapas adicionales de ajuste fino. La implementación de referencia procede del repositorio de foamliu en GitHub. En el pipeline de Qualcomm, el modelo se combina con un detector RetinaFace de 640x640 que recorta y alinea el rostro antes de la etapa de embedding.

## Capacidades

- Extracción de embeddings faciales de 128 dimensiones a partir de imágenes de 112x112 píxeles.
- Verificación de identidad uno a uno mediante similitud coseno entre dos embeddings.
- Reconocimiento facial uno a muchos mediante comparación contra una galería de embeddings precalculados.
- Detección de rostros previa mediante el componente RetinaFace integrado en la receta de dos etapas.
- Ejecución en tiempo real sobre NPU de chipsets Qualcomm, con latencias por debajo de 1 ms en varios modelos.
- Soporte de cuantización w8a16 para reducir el coste de memoria y cómputo en el dispositivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de propósito específico.

## Casos de uso

- Desbloqueo de dispositivos por reconocimiento facial: el modelo calcula el embedding del rostro capturado y lo compara con el enrolado en el dispositivo; su latencia sub-milisegundo en NPU Snapdragon lo hace adecuado para autenticación continua en móviles.
- Control de acceso físico en edificios: integrado en terminales con cámara y SoC Qualcomm, permite verificar empleados contra una galería local sin enviar imágenes a la nube.
- Verificación de identidad en aplicaciones financieras (KYC): la etapa RetinaFace detecta y alinea el rostro en una foto de documento o selfie, y MobileFaceNet genera el embedding que se compara con la referencia almacenada.
- Asistencia en eventos y aforos: cámaras en el borde con el pipeline completo pueden contar personas únicas o detectar reincidencias sin transmitir vídeo a un servidor central.
- Automoción y flotas: en plataformas como SA8650P o SA8255P, el modelo puede formar parte de sistemas de personalización del puesto de conducción o de monitorización del conductor.
- Domótica y electrodomésticos inteligentes: perfiles de usuario activados por rostro en cámaras para el hogar o paneles de control, aprovechando el bajo consumo de la NPU.
- Investigación en biometría: sirve como línea base ligera para experimentos de verificación facial en entornos con recursos limitados, gracias a su licencia Apache 2.0 y a los artefactos ONNX/TFLite listos para usar.

## Benchmarks y rendimiento

Precisión reportada en la model card:

| Benchmark | Metrica | Resultado |
|---|---|---|
| LFW | Exactitud de verificación | 99,48 % |

Latencias del pipeline completo (detector RetinaFace 640x640 + MobileFaceNet 112x112) sobre NPU:

| Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Gen 3 Mobile | 0,704 | 0 - 57 |
| ONNX | float | Qualcomm QCS8450 | 1,45 | 0 - 59 |
| ONNX | float | Qualcomm Dragonwing IQ-X7181 | 1,023 | 0 - 0 |
| ONNX | float | Qualcomm Dragonwing Q-8750 | 0,541 | 0 - 40 |
| ONNX | w8a16 | Snapdragon 8 Gen 3 Mobile | 0,564 | 0 - 60 |
| ONNX | w8a16 | Qualcomm QCS8450 | 1,034 | 0 - 64 |
| ONNX | w8a16 | Qualcomm Dragonwing IQ-X7181 | 0,801 | 0 - 0 |
| ONNX | w8a16 | Qualcomm Dragonwing Q-7790 | 0,924 | 0 - 48 |
| ONNX | w8a16 | Qualcomm Dragonwing Q-8750 | 0,446 | 0 - 52 |
| QNN_DLC | float | Snapdragon 8 Gen 3 Mobile | 0,779 | 0 - 52 |
| QNN_DLC | float | Qualcomm SA8650P | 1,482 | 0 - 36 |
| QNN_DLC | float | Qualcomm SA8255P | 1,482 | 0 - 36 |
| QNN_DLC | float | Qualcomm QCS8450 | 1,443 | 0 - 56 |
| QNN_DLC | float | Qualcomm Dragonwing IQ-X7181 | 1,129 | 0 - 0 |
| QNN_DLC | float | Qualcomm Dragonwing Q-8750 | 0,538 | 0 - 39 |
| QNN_DLC | w8a16 | Snapdragon 8 Gen 3 Mobile | 0,679 | 0 - 53 |
| QNN_DLC | w8a16 | Qualcomm SA8650P | 1,201 | 0 - 43 |
| QNN_DLC | w8a16 | Qualcomm SA8255P | 1,201 | 0 - 43 |
| QNN_DLC | w8a16 | Qualcomm QCS8450 | 1,026 | 0 - 57 |

No se han publicado en la información disponible resultados de benchmarks comparativos adicionales (por ejemplo, en otros conjuntos de verificación facial) más allá de la exactitud en LFW.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo está pensado para memoria unificada y NPU. El peso en coma flotante es de unos 4 MB y la memoria pico del pipeline completo se sitúa entre 36 y 64 MB según chipset y precisión.
- GPU recomendadas: no se documentan GPU de escritorio; el objetivo son las NPU integradas en Snapdragon 8 Gen 3, QCS8450, SA8650P, SA8255P, Dragonwing IQ-X7181, Q-8750 y Q-7790.
- Cabe en hardware de consumo: sí, en dispositivos móviles y de borde con SoC Qualcomm; no se proporcionan requisitos para GPU de consumo tipo RTX.
- Opciones de despliegue: artefactos preexportados en ONNX (con ONNX Runtime 1.30.0 y QAIRT 2.51), QNN_DLC (QAIRT 2.51) y TFLite; exportación personalizada mediante la librería ai-hub-models; compilación y perfilado a través de Qualcomm AI Hub Workbench.
- Latencia y throughput: entre 0,446 ms y 1,482 ms por inferencia del pipeline completo según runtime, precisión y chipset; el mejor caso corresponde a ONNX w8a16 sobre Dragonwing Q-8750 (0,446 ms) y el peor a QNN_DLC float sobre SA8650P y SA8255P (1,482 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Embedding | Exactitud LFW | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MobileFaceNet (Qualcomm) | ~1 M | 112x112 | 128 | 99,48 % | Apache 2.0 | ONNX, QNN_DLC, TFLite |
| FaceNet | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | no disponible |
| ArcFace | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables de modelos alternativos (parámetros, contexto, rendimiento o licencia) para establecer una comparación cuantitativa rigurosa. La comparativa se limita, por tanto, a señalar la existencia de otras arquitecturas de verificación facial sin cifras confirmadas.

## Limitaciones y advertencias

- El modelo está entrenado para verificación facial; no es un modelo de lenguaje ni admite entradas de texto, audio o vídeo de forma nativa.
- La exactitud del 99,48 % en LFW se obtuvo con los landmarks propios del dataset, por lo que no refleja el rendimiento del pipeline completo con el detector RetinaFace en condiciones reales.
- No se documentan en la información disponible análisis de sesgo por etnia, género o edad; los sistemas de reconocimiento facial presentan riesgos conocidos de disparidad de rendimiento entre grupos demográficos.
- Posibles falsos positivos y negativos en condiciones de iluminación adversa, oclusión, pose extrema o baja resolución, no cuantificados en la model card.
- El uso de reconocimiento facial está sujeto a normativa de protección de datos (RGPD en la Unión Europea) y a restricciones específicas en varias jurisdicciones; la licencia Apache 2.0 no exime del cumplimiento legal.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye optimizado para hardware Qualcomm; el rendimiento en otras plataformas no está documentado.
- No se especifican limitaciones de idioma porque el modelo no procesa lenguaje, pero tampoco se detalla el rendimiento en rostros de distintas procedencias geográficas.
- El repositorio presenta cero descargas y cero likes en el momento de la consulta, lo que indica una adopción pública aún muy limitada y escasa validación externa.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/qualcomm/MobileFaceNet)
- [MobileFaceNet en Qualcomm AI Hub](https://aihub.qualcomm.com/models/mobile_facenet)
- [Librería Qualcomm AI Hub Models (GitHub)](https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/mobile_facenet)
- [Qualcomm AI Hub Workbench](https://workbench.aihub.qualcomm.com)
- [Implementación de referencia de MobileFaceNet (foamliu)](https://github.com/foamliu/MobileFaceNet)
- [Descarga ONNX float](https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobile_facenet/releases/v0.68.0/mobile_facenet-onnx-float.zip)
- [Descarga ONNX w8a16](https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobile_facenet/releases/v0.68.0/mobile_facenet-onnx-w8a16.zip)
- [Descarga QNN_DLC float](https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobile_facenet/releases/v0.68.0/mobile_facenet-qnn_dlc-float.zip)
- [Descarga QNN_DLC w8a16](https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobile_facenet/releases/v0.68.0/mobile_facenet-qnn_dlc-w8a16.zip)
- [Descarga TFLite float](https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobile_facenet/releases/v0.68.0/mobile_facenet-tflite-float.zip)
- [Qualcomm (sitio corporativo)](https://www.qualcomm.com/)
