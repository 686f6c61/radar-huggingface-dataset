# Xylolabs/convnextv2-femto-1k-224-QC

## Resumen

`Xylolabs/convnextv2-femto-1k-224-QC` es una compilación cuantizada del modelo de clasificación de imágenes `facebook/convnextv2-femto-1k-224` (ConvNeXt V2 en su variante "femto", entrenado sobre ImageNet-1K con entrada de 224x224 píxeles) empaquetada como binarios de contexto QNN para ejecutarse en la NPU Hexagon de Qualcomm a través de ONNX Runtime con el execution provider `onnxruntime-qnn`. Lo publica el usuario Xylolabs como proyecto comunitario independiente, no afiliado a Qualcomm.

El interés de esta ficha es que no se trata de un modelo nuevo, sino de un artefacto de despliegue en el borde: un build estático en precisión `W8A16` (pesos de 8 bits, activaciones de 16 bits) compilado específicamente para Hexagon HTP v68, orientado a placas como la QCS6490 DragonWing. El binario ocupa unos 10,16 MB y alcanza 91,72 FPS con una latencia mediana de 10,902 ms en ese hardware, con una similitud coseno de 0,992592 frente al modelo FP32 de referencia.

Es relevante para desarrolladores que necesitan inferencia de visión por computador de baja latencia y bajo consumo en dispositivos Qualcomm (cámaras inteligentes, robótica, IoT industrial) sin pasar por el proceso de compilación con el Qualcomm AI Hub o el QNN SDK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 (red convolucional pura con bloques ConvNeXt y capa de normalización GRN), variante femto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 (pesos INT8, activaciones FP16), build estático |
| Idiomas soportados | no disponible (clasificación de imágenes; etiquetas de ImageNet-1K en inglés) |
| Licencia | Apache-2.0 (heredada de facebook/convnextv2-femto-1k-224) |
| Formato de pesos | ONNX de contexto QNN (`.onnx` compilado para Hexagon HTP v68); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es ConvNeXt V2 en configuración femto, una red neuronal convolucional que moderniza el diseño de ResNet incorporando kernels grandes (7x7), normalización LayerNorm en lugar de BatchNorm, activación GELU y el módulo GRN (Global Response Normalization) introducido en ConvNeXt V2 para mejorar la interacción entre canales. El sufijo `1k-224` indica que se entrenó sobre ImageNet-1K con resolución de entrada de 224x224 píxeles.

Esta versión concreta no incluye entrenamiento adicional: es una cuantización y compilación del checkpoint original de Meta (facebook) para el backend QNN de Qualcomm. El autor indica que se trata de un build estático `W8A16` compilado para Hexagon HTP v68, lo que implica que el grafo está optimizado y particionado para ejecutarse íntegramente en la NPU Hexagon en lugar de la CPU. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste fino posteriores, más allá del entrenamiento estándar de ImageNet-1K del modelo original.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K con entrada RGB de 224x224 píxeles.
- Extracción de características visuales (representaciones intermedias) si se accede a las capas internas del grafo ONNX.
- Inferencia en NPU Hexagon con el execution provider `onnxruntime-qnn`, sin necesidad de recompilar el modelo.
- Ejecución de baja latencia en hardware de borde Qualcomm (QCS6490 y plataformas con HTP v68 o compatible).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo "thinking" ni de etiquetas think, al no ser un modelo de lenguaje.

## Casos de uso

- Inspección visual en línea de producción: el modelo clasifica cada pieza capturada por una cámara a 91,72 FPS en QCS6490, suficiente para descartar defectos en cintas transportadoras sin enviar vídeo a la nube.
- Cámaras inteligentes con detección de eventos: al ejecutarse en la NPU Hexagon con un binario de 10,16 MB, cabe en dispositivos con memoria muy limitada y permite filtrar escenas localmente antes de activar la transmisión.
- Robots móviles y drones con presupuesto de cómputo reducido: la latencia mediana de 10,902 ms permite bucles de control reactivos que consumen la salida del clasificador como señal de percepción.
- Clasificación de productos en comercio minorista o logística: reconocimiento de categorías de artículos en estaciones de escaneo con hardware Qualcomm embebido.
- Preetiquetado de datasets de imagen: usar el modelo como anotador automático rápido para acelerar la curación de conjuntos de datos antes de entrenar modelos mayores.
- Aplicaciones de accesibilidad o asistencia visual en dispositivos de bajo consumo: descripción de categorías de objetos cercanos en tiempo real sin conexión.
- Prototipado de pipelines de visión en borde: servir como referencia cuantizada para comparar precisión y rendimiento frente a builds FP32 o INT8 antes de elegir un modelo definitivo.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor corresponden a una medición en QCS6490 DragonWing con Hexagon HTP v68 en modo `burst` y entrada 1x3x224x224:

| Hardware | Precision | Binary | Throughput | Median latency | Cosine vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing | W8A16 | 10.16 MB | 91.72 FPS | 10.902 ms | 0.992592 |

No se han publicado resultados de benchmarks estándar (top-1/top-5 en ImageNet-1K, por ejemplo) en la información disponible. El autor remite a un archivo `BENCHMARKS.md` del repositorio para el desglose completo de precisión, que no se incluye en la información proporcionada.

## Requisitos de hardware

- Ejecución prevista en NPU Hexagon HTP v68 (Qualcomm QCS6490 DragonWing y plataformas compatibles). El binario está compilado para esa arquitectura concreta y no es portable a otras NPU sin recompilación.
- Tamaño del binario: 10,16 MB, lo que permite desplegarlo en dispositivos con memoria muy restringida.
- No cabe esperar ejecución funcional en GPU de consumidor (RTX 4090, etc.) ni en CPU genérica: el artefacto es un contexto QNN específico de Hexagon, no un ONNX estándar portable.
- Despliegue mediante `onnxruntime` + `onnxruntime-qnn` (Python) y el script `run_edge_vision_qc.py` incluido en el repositorio; también es posible integrarlo en aplicaciones C++/C# con el QNN EP.
- Latencia y throughput medidos: 10,902 ms de mediana y 91,72 FPS en QCS6490 en modo `burst`.
- Para ejecutar el modelo base en GPU o CPU convencionales habría que usar el checkpoint original `facebook/convnextv2-femto-1k-224` en PyTorch o exportarlo a ONNX estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/convnextv2-femto-1k-224-QC | no disponible (variante femto de ConvNeXt V2) | 1x3x224x224 | no aplica | 91,72 FPS / 10,902 ms en QCS6490 (W8A16) | Apache-2.0 | Hugging Face, binario QNN para Hexagon HTP v68 |
| facebook/convnextv2-femto-1k-224 | variante femto de ConvNeXt V2 | 1x3x224x224 | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face, pesos PyTorch |
| Otros clasificadores de borde para Hexagon (p. ej. MobileNetV3 o EfficientNet-Lite compilados con QNN) | no disponible | típicamente 224x224 | no aplica | no disponible | variable según modelo | requieren compilación propia con QNN SDK o AI Hub |

La comparación directa con alternativas cuantizadas para Hexagon no está disponible en la información proporcionada; el autor solo publica métricas frente a su propia referencia FP32 (coseno 0,992592).

## Limitaciones y advertencias

- El binario está compilado para Hexagon HTP v68; no funcionará en otras NPU Qualcomm (HTP v69, v73, etc.) ni en GPU/CPU sin recompilación desde el modelo original.
- La cuantización W8A16 introduce una pérdida de fidelidad numérica (coseno 0,992592 frente a FP32); en clases visualmente similares puede traducirse en errores de clasificación.
- El modelo solo reconoce las 1.000 clases de ImageNet-1K; no es un detector de objetos ni un modelo abierto de vocabulario, y no generaliza a categorías fuera de ese conjunto.
- No hay información sobre sesgos del modelo base (por ejemplo, sesgos de representación en ImageNet) más allá de los conocidos del checkpoint original de Meta.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de falsos positivos en clasificación cuando la imagen de entrada está fuera de distribución.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara que es un proyecto comunitario independiente no afiliado a Qualcomm; el uso de marcas Qualcomm, Dragonwing y Hexagon está sujeto a las políticas de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0,0 GB (posiblemente por redondeo o por no haberse subido aún los binarios); conviene verificar la integridad de los archivos antes de usarlo en producción.
- No se documentan requisitos de versión de `onnxruntime-qnn`, del QNN SDK ni del firmware del dispositivo, lo que puede provocar incompatibilidades en despliegues reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/convnextv2-femto-1k-224-QC
- Modelo base: https://huggingface.co/facebook/convnextv2-femto-1k-224/tree/05179f87f208
- Repositorio del autor (referenciado en la model card para assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de ONNX Runtime QNN EP: https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html
- Paper de ConvNeXt V2: https://arxiv.org/abs/2301.00808
