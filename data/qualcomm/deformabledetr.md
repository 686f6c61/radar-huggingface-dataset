# qualcomm/DeformableDETR

## Resumen

DeformableDETR es un modelo de deteccion de objetos basado en la arquitectura Deformable Transformer, originalmente propuesto en el articulo "Deformable DETR: Deformable Transformers for End-to-End Object Detection" (arXiv:2010.04159). Esta ficha corresponde a la version exportada y optimizada por Qualcomm para ejecutarse en dispositivos con aceleracion NPU de la plataforma Snapdragon y Dragonwing.

El modelo realiza deteccion de objetos sobre imagenes de entrada de 480x480 pixeles, entrenado sobre el conjunto de datos COCO. Qualcomm distribuye los pesos ya exportados a ONNX en precision float y w8a16, listos para despliegue en dispositivos moviles y de borde sin necesidad de recompilar.

Su relevancia actual radica en que permite ejecutar un detector basado en transformers de forma eficiente en hardware de bajo consumo, con tiempos de inferencia del orden de 150 a 690 ms segun el chipset y la precision, lo que lo hace adecuado para aplicaciones de vision por computador en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deformable Transformer (DETR con atencion deformable) |
| Parametros totales | 40M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float (FP32/FP16 segun runtime), w8a16 |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (exportado); checkpoint original deformable-detr |
| Resolucion de entrada | 480x480 |
| Tamano del modelo | 160 MB |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

DeformableDETR es un detector de objetos end-to-end basado en transformers. A diferencia del DETR original, introduce atencion deformable en el encoder, lo que reduce el coste computacional y acelera la convergencia del entrenamiento al muestrear un numero reducido de puntos clave por consulta en lugar de atender a toda la feature map. El modelo predice directamente las cajas delimitadoras y las clases sin necesidad de supresion no maxima (NMS) posterior.

El modelo fue entrenado sobre el conjunto de datos COCO para la tarea de deteccion de objetos. La informacion proporcionada no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector de vision). La version distribuida por Qualcomm es una exportacion optimizada del checkpoint original, con compilacion y perfilado realizados mediante Qualcomm AI Hub Workbench para su ejecucion en NPU.

## Capacidades

- Deteccion de objetos en imagenes con prediccion end-to-end de cajas y clases.
- Inferencia sobre imagenes de 480x480 pixeles.
- Ejecucion acelerada en NPU de chipsets Snapdragon y Dragonwing.
- Exportacion a ONNX en precision float y w8a16.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos moviles: el modelo se ejecuta en la NPU con tiempos de 148 a 690 ms segun chipset, adecuado para aplicaciones de camara que requieren deteccion local sin conexion.
- Vision por computador en el borde (edge computing): despliegue en chipsets Dragonwing para escenarios industriales o IoT donde no hay acceso a la nube y se necesita baja latencia.
- Aplicaciones de realidad aumentada: la deteccion de objetos a 480x480 permite superponer informacion sobre objetos reconocidos en la escena capturada por la camara del dispositivo.
- Analisis de imagenes en automocion y logistica: deteccion de objetos en flujos de camara para conteo o seguimiento, aprovechando la aceleracion NPU del chipset.
- Prototipado rapido con ONNX Runtime: los assets preexportados permiten integrar el detector en pipelines existentes sin reentrenamiento ni exportacion personalizada.
- Personalizacion con pesos ajustados: mediante la libreria Qualcomm AI Hub Models se pueden exportar checkpoints fine-tuned con formas de entrada personalizadas para dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no se proporcionan metricas como mAP, MMLU, HumanEval o GSM8K). La model card incluye una tabla de rendimiento de inferencia por dispositivo:

| Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 191.109 | 175 - 1203 | NPU |
| ONNX | float | Snapdragon 8 Elite For Galaxy Mobile | 239.436 | 175 - 1215 | NPU |
| ONNX | float | Snapdragon X2 Elite | 170.183 | 265 - 265 | NPU |
| ONNX | float | Snapdragon X Elite | 643.054 | 265 - 265 | NPU |
| ONNX | float | Dragonwing IQ-X7181 | 643.054 | 265 - 265 | NPU |
| ONNX | float | Dragonwing Q-8750 | 239.436 | 175 - 1215 | NPU |
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 190.52 | 179 - 1208 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 6 Mobile | 260.657 | 133 - 1218 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 196.764 | 118 - 1057 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite For Galaxy Mobile | 241.495 | 101 - 1020 | NPU |
| ONNX | w8a16 | Snapdragon X2 Elite | 148.805 | 132 - 132 | NPU |
| ONNX | w8a16 | Snapdragon X Elite | 690.27 | 132 - 132 | NPU |
| ONNX | w8a16 | Dragonwing IQ-8275 | 404.694 | 116 - 119 | NPU |
| ONNX | w8a16 | Dragonwing IQ-9075 | 419.587 | 120 - 122 | NPU |
| ONNX | w8a16 | Dragonwing IQ-X7181 | 690.27 | 132 - 132 | NPU |
| ONNX | w8a16 | Dragonwing Q-8750 | 241.495 | 101 - 1020 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Extreme Gen 6 Mobile | 160.638 | 119 - 1368 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 6 Mobile | 207.957 | 71 - 1329 | NPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo ocupa 160 MB en disco y la memoria pico en dispositivo varia entre 71 y 1368 MB segun chipset y precision.
- GPU recomendadas: no se especifican GPU de escritorio; el modelo esta optimizado para NPU de chipsets Qualcomm Snapdragon y Dragonwing.
- Cabe en consumer GPU: no disponible; el despliegue objetivo son dispositivos moviles y de borde con NPU Qualcomm.
- Opciones de despliegue: ONNX Runtime 1.28.0 (assets preexportados en float y w8a16), Qualcomm AI Hub Workbench para compilacion y perfilado, y la libreria Qualcomm AI Hub Models para exportacion personalizada.
- Latencia y throughput estimados: entre 148.805 ms (Snapdragon X2 Elite, w8a16) y 690.27 ms (Snapdragon X Elite / Dragonwing IQ-X7181, w8a16) por inferencia, segun la tabla de rendimiento.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia contextual, el modelo pertenece a la familia de detectores basados en DETR (como el DETR original de Facebook Research), pero no se han facilitado metricas comparativas de parametros, contexto, rendimiento o licencia frente a alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado sobre COCO, puede heredar los sesgos de dicho conjunto de datos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; como detector puede producir falsos positivos o cajas imprecisas, especialmente en clases poco representadas en COCO.
- Limitaciones de contexto o idioma: no disponible; el modelo no procesa lenguaje, solo imagenes de 480x480.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; la licencia de la implementacion original de DeformableDETR se enlaza en la model card (repositorio facebookresearch/detr).
- Caveats para produccion: los assets estan optimizados para NPU Qualcomm; el rendimiento en otros hardware (GPU de escritorio, CPU) no esta documentado. La precision w8a16 puede introducir perdida de exactitud frente a float, no cuantificada en la informacion disponible. El modelo esta entrenado solo para deteccion de objetos sobre COCO.

## Enlaces

- [Hugging Face: qualcomm/DeformableDETR](https://huggingface.co/qualcomm/DeformableDETR)
- [Paper: Deformable DETR (arXiv:2010.04159)](https://arxiv.org/abs/2010.04159)
- [Implementacion original: fundamentalvision/Deformable-DETR](https://github.com/fundamentalvision/Deformable-DETR)
- [Qualcomm AI Hub Models en GitHub](https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/deformable_detr)
- [Qualcomm AI Hub: DeformableDETR](https://aihub.qualcomm.com/models/deformable_detr)
- [Qualcomm AI Hub Workbench](https://workbench.aihub.qualcomm.com)
- [Licencia de la implementacion original (DETR)](https://github.com/facebookresearch/detr/blob/main/LICENSE)
- [Comunidad AI Hub Slack](https://aihub.qualcomm.com/community/slack)
