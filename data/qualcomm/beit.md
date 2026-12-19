# qualcomm/Beit

## Resumen

Beit es un modelo de visión por computador de tipo backbone para clasificación de imágenes, publicado por Qualcomm en su repositorio oficial de Hugging Face (qualcomm/Beit). No es un modelo entrenado desde cero por Qualcomm, sino una exportación optimizada del modelo BEiT original de Microsoft (repositorio microsoft/unilm), preparada específicamente para su despliegue en dispositivos Qualcomm mediante los runtimes QNN_DLC, ONNX Runtime y TFLite.

El modelo clasifica imágenes del dataset ImageNet y también puede emplearse como backbone para construir modelos más complejos en tareas específicas. Qualcomm distribuye pesos pre-exportados en precisión float y cuantización w8a16 (pesos de 8 bits, activaciones de 16 bits), junto con la librería Qualcomm AI Hub Models para exportar configuraciones personalizadas con pesos fine-tuneados y formas de entrada propias.

Su relevancia actual radica en que permite ejecutar un backbone de visión de 92 millones de parámetros en la NPU de chipsets Snapdragon y Dragonwing con latencias de entre 2 y 18 milisegundos, lo que lo convierte en una pieza útil para aplicaciones de visión en el borde (edge) con requisitos de tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer (BEiT, Vision Transformer con preentrenamiento enmascarado) |
| Parametros totales | 92,0 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (repositorio en PyTorch) |

## Arquitectura y entrenamiento

Beit se basa en la implementación de BEiT (Bidirectional Encoder representation from Image Transformers) de Microsoft, referenciada en el repositorio microsoft/unilm y asociada al paper arXiv:2106.08254. La arquitectura es un transformer de visión que divide la imagen en parches y aplica preentrenamiento enmascarado, de forma análoga a BERT pero en el dominio visual. El checkpoint distribuido en este repositorio está entrenado sobre ImageNet y tiene 92,0 millones de parámetros, con una resolución de entrada de 224x224 y un tamaño en precisión float de 351 MB.

Qualcomm no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste fino adicionales. La contribución de este repositorio es de despliegue: los pesos se han compilado y perfilado con Qualcomm AI Hub Workbench para ejecutarse en la NPU de los chipsets Qualcomm, con variantes float y w8a16 para distintos runtimes (QAIRT 2.51, ONNX Runtime 1.30.0 y TFLite).

## Capacidades

- Clasificación de imágenes del dataset ImageNet.
- Uso como backbone para modelos de visión más complejos (detección, segmentación, clasificación personalizada) mediante fine-tuning.
- Exportación con configuraciones personalizadas: pesos fine-tuneados, formas de entrada propias y configuraciones de dispositivo y runtime.
- Ejecución acelerada en NPU de chipsets Qualcomm (Snapdragon y Dragonwing).
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de visión.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles: el modelo se ejecuta en la NPU de un Snapdragon 8 Elite en 8,4 ms en float y 3,9 ms en w8a16, lo que permite clasificar fotogramas de cámara en tiempo real sin salir del dispositivo.
- Control de calidad industrial en el borde: con chipsets Dragonwing como el IQ-8275 (18,3 ms en float, 6,0 ms en w8a16), el modelo puede inspeccionar piezas en líneas de producción y descartar defectos con latencia inferior a 20 ms.
- Backbone para fine-tuning en tareas específicas: al ser un backbone de 92 M de parámetros, se puede reentrenar la cabeza de clasificación para dominios concretos (por ejemplo, reconocimiento de especies o categorías de producto) y exportar los pesos personalizados con la librería Qualcomm AI Hub Models.
- Sistemas de visión embebidos en automoción o robótica: la variante QNN_DLC permite integrar la clasificación en pipelines con QAIRT 2.51 sobre NPU, con consumo de memoria moderado (entre 95 y 420 MB según chipset y precisión).
- Aplicaciones de accesibilidad en móvil: clasificación de escenas o objetos para describir el entorno al usuario, aprovechando la latencia de 2 a 8 ms en los Snapdragon más recientes.
- Prototipado y evaluación en Qualcomm AI Hub: el modelo sirve como referencia para medir el rendimiento de la NPU de un chipset concreto antes de decidir el despliegue de un modelo de visión propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1, top-5) en la información disponible. La model card sí incluye métricas de rendimiento de inferencia por chipset y precisión:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 4,679 | 0 - 187 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 6,798 | 0 - 302 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 7,489 | 0 - 304 | NPU |
| Snapdragon X2 Elite | ONNX | float | 7,398 | 2 - 2 | NPU |
| Snapdragon X Elite | ONNX | float | 15,258 | 184 - 184 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | w8a16 | 2,136 | 0 - 213 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | w8a16 | 2,52 | 0 - 306 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 2,285 | 0 - 214 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16 | 2,549 | 1 - 1 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 6,702 | 95 - 95 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a16 | 6,011 | 1 - 5 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a16 | 6,535 | 0 - 98 | NPU |
| Dragonwing Q-6690 | ONNX | w8a16 | 115,71 | 1 - 413 | NPU |

La cuantización w8a16 reduce el tiempo de inferencia entre un 40 % y un 70 % respecto a float en los chipsets más recientes, con un impacto en memoria pico que varía según el dispositivo.

## Requisitos de hardware

- Tamaño del modelo en float: 351 MB; en w8a16, aproximadamente la mitad del peso de los pesos (los archivos exactos no se detallan en la información disponible).
- Repositorio en Hugging Face: 20,7 GB, que incluye los distintos formatos exportados (ONNX, QNN_DLC, TFLite) y sus variantes de precisión.
- GPUs recomendadas: no aplica; el modelo está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Gen 1, 7 Gen 4, 8 Elite, X Elite, X2 Elite, y Dragonwing QCS6490, QCS8450, QCS8550, IQ-8275, IQ-9075, IQ-X7181, Q-6690, Q-7790, Q-8750).
- No se proporcionan requisitos para GPU de consumo (RTX 4090, A100, H100) porque el despliegue objetivo es en el borde.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC) y TFLite, con la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia: entre 2,1 ms y 115,7 ms según chipset y precisión (ver tabla de rendimiento). No se proporcionan datos de throughput.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de precisión ni de especificaciones de modelos comparables (como ViT o DeiT en sus versiones para el borde). La comparación se limita a aspectos estructurales:

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| qualcomm/Beit | 92,0 M | Imagen 224x224 | BSD-3-Clause | Hugging Face, formatos ONNX, QNN_DLC y TFLite |
| BEiT original (microsoft/unilm) | No disponible en la informacion | Imagen 224x224 | No disponible en la informacion | GitHub microsoft/unilm |
| ViT / DeiT | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- El modelo está entrenado para clasificación en ImageNet; su precisión en dominios distintos requiere fine-tuning.
- No se han publicado métricas de precisión (top-1, top-5) en la información disponible, por lo que no se puede evaluar su calidad frente a alternativas sin medirla.
- La cuantización w8a16 puede degradar la precisión de clasificación; no se documenta el impacto exacto.
- El modelo está optimizado para NPU de Qualcomm; su uso en GPU o CPU genéricas no está perfilado en esta ficha.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero conviene revisar las condiciones del modelo BEiT original de Microsoft, ya que este repositorio es una exportación de aquel.
- El tamaño del repositorio (20,7 GB) incluye múltiples formatos y variantes; descargar solo el artefacto necesario para el dispositivo objetivo.
- La información sobre sesgos del dataset ImageNet no se detalla en la model card; son conocidos los sesgos de dicha base de datos, pero no se documentan aquí.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Beit
- Qualcomm AI Hub (modelo Beit): https://aihub.qualcomm.com/models/beit
- Repositorio Qualcomm AI Hub Models (Beit): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/beit
- Implementación original BEiT (Microsoft unilm): https://github.com/microsoft/unilm/tree/master/beit
- Paper BEiT: https://arxiv.org/abs/2106.08254
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm (web corporativa): https://www.qualcomm.com/
