# qualcomm/SigLIP2

## Resumen

SigLIP2 es un modelo vision-lenguaje desarrollado originalmente por Google que calcula puntuaciones de similitud coseno entre imagenes y prompts de texto, lo que permite clasificacion de imagenes zero-shot, busqueda de imagenes y moderacion de contenido sin ajuste fino especifico de tarea. Esta ficha corresponde a la exportacion optimizada de Qualcomm (qualcomm/SigLIP2), basada en el checkpoint google/siglip2-base-patch16-224, preparada para ejecutarse en dispositivos con aceleracion NPU de la plataforma Qualcomm.

La relevancia de esta variante es su orientacion a despliegue en el borde: el repositorio incluye artefactos pre-exportados en ONNX, QNN_DLC y TFLITE con precision float y w8a16, compilados y perfilados con Qualcomm AI Hub Workbench. El image_encoder ocupa 352 MB en float y 92,8 MB en w8a16, con resolucion de entrada de 224x224; el text_encoder ocupa 1,05 GB en float y 461 MB en w8a16, con una longitud de secuencia de 64 tokens.

Es relevante ahora porque demuestra que modelos de vision-lenguaje de escala base pueden ejecutarse en NPUs de movil, portatil y dispositivos Dragonwing con latencias de un solo digito de milisegundos por imagen, lo que habilita clasificacion y moderacion en local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje con encoders separados de imagen y texto (checkpoint base google/siglip2-base-patch16-224) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Longitud de secuencia de texto: 64 tokens; resolucion de imagen: 224x224 |
| Tipos de cuantizacion | float y w8a16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | pytorch (libreria declarada), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

SigLIP2 (Sigmoid Loss for Language-Image Pre-training 2) emplea un esquema de dos torres: un image_encoder y un text_encoder independientes que proyectan imagenes y textos a un espacio compartido donde se computa similitud coseno. A diferencia del contraste clasico con softmax, utiliza una funcion de perdida sigmoide para el preentrenamiento imagen-texto, lo que permite clasificacion zero-shot mediante prompts textuales sin cabecera de clasificacion entrenada.

Esta variante de Qualcomm no aporta entrenamiento nuevo: parte del checkpoint google/siglip2-base-patch16-224 y realiza compilacion, perfilado y evaluacion para NPU de Qualcomm con AI Hub Workbench (QAIRT 2.51, ONNX Runtime 1.30.0). No se dispone en la informacion proporcionada de detalles sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificacion de imagenes zero-shot mediante prompts textuales (similitud coseno imagen-texto).
- Busqueda de imagenes por texto y recuperacion texto-imagen.
- Moderacion de contenido basada en prompts.
- Extraccion de representaciones de imagen y texto en un espacio compartido.
- Ejecucion en NPU de Qualcomm con artefactos pre-exportados (ONNX, QNN_DLC, TFLITE).
- Exportacion personalizada con pesos ajustados, formas de entrada propias y configuraciones de dispositivo mediante la libreria Qualcomm AI Hub Models.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo de texto).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Clasificacion zero-shot en movil: etiquetar imagenes capturadas por la camara del dispositivo con categorias definidas en tiempo de ejecucion, usando el image_encoder en NPU con latencias de 2,8 a 12,8 ms por imagen segun chipset.
- Moderacion de contenido en el borde: filtrar imagenes subidas por el usuario en aplicaciones moviles comparandolas con prompts de categoria, sin enviar datos a la nube y con el text_encoder en w8a16 (461 MB).
- Busqueda visual en galerias locales: indexar imagenes mediante embeddings del image_encoder y recuperarlas con consultas de texto, aprovechando el espacio compartido imagen-texto.
- Etiquetado automatico de activos en dispositivos IoT y Dragonwing: clasificar imagenes de camaras industriales o comerciales en plataformas QCS8550, QCS6490 o IQ-8275 con el modelo compilado para QNN.
- Filtrado previo en pipelines de vision artificial: descartar o preclasificar imagenes antes de un modelo mayor, reduciendo coste computacional con inferencias de pocos milisegundos.
- Aplicaciones de accesibilidad: describir o categorizar el contenido de imagenes en dispositivos Snapdragon X Elite o X2 Elite para portatiles, con el image_encoder en 5,5 a 8,6 ms en float y 2,4 a 5,5 ms en w8a16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, ImageNet, etc.) en la informacion disponible. Los datos de rendimiento proporcionados son metricas de inferencia del image_encoder en NPU de Qualcomm:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 2,796 | 0 - 165 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 3,317 | 0 - 166 |
| Snapdragon X2 Elite | ONNX | float | 3,524 | 2 - 2 |
| Snapdragon X Elite | ONNX | float | 8,616 | 181 - 181 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 12,829 | 1 - 297 |
| Dragonwing IQ-8275 | ONNX | float | 11,961 | 1 - 5 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 2,107 | 0 - 193 |
| Snapdragon X Elite | ONNX | w8a16 | 5,544 | 90 - 90 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 7,074 | 2 - 288 |
| Dragonwing QCS6490 | ONNX | w8a16 | 18,506 | 3 - 6 |
| Dragonwing IQ-8275 | ONNX | w8a16 | 4,892 | 1 - 5 |

## Requisitos de hardware

- Hardware objetivo principal: NPU de chipsets Qualcomm Snapdragon y Dragonwing (8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, 8 Gen 1, QCS8450, QCS8550, QCS6490, IQ-8275, IQ-9075, Q-8750, IQ-X7181).
- Memoria: el image_encoder requiere entre 90 y 297 MB de memoria pico en las configuraciones medidas; el text_encoder ocupa 1,05 GB en float y 461 MB en w8a16 (memoria pico del text_encoder no disponible en la informacion proporcionada).
- GPU convencionales (A100, H100, RTX 4090): no se proporcionan metricas para estas plataformas; el modelo esta exportado para runtime ONNX, QNN_DLC y TFLITE.
- Opciones de despliegue: ONNX Runtime 1.30.0, Qualcomm AI Runtime (QAIRT 2.51) y Qualcomm AI Hub Workbench para compilacion y perfilado; exportacion personalizada con la libreria Qualcomm AI Hub Models (v0.70.0).
- Latencia: 2,1 a 18,5 ms por imagen en NPU segun chipset y precision (ver tabla de rendimiento). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| qualcomm/SigLIP2 (esta variante) | no disponible (checkpoint base patch16-224) | Texto: 64 tokens; imagen: 224x224 | apache-2.0 | ONNX, QNN_DLC, TFLITE para NPU Qualcomm |
| google/siglip2-base-patch16-224 | no disponible | Imagen: 224x224 con patch 16 | no disponible en la informacion proporcionada | Checkpoint original en Hugging Face (PyTorch) |
| Otras variantes SigLIP2 de Google | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento (benchmarks de precision) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo de texto: no soporta generacion, tool calling ni razonamiento multi-paso.
- La longitud de secuencia de texto esta limitada a 64 tokens, lo que restringe prompts largos o descripciones detalladas.
- La resolucion de imagen fija es 224x224; imagenes de mayor resolucion requieren redimensionado previo.
- Los artefactos estan optimizados y perfilados para chipsets Qualcomm; el rendimiento en GPU o CPU de proposito general no esta documentado en la informacion disponible.
- Riesgo de alucinacion y sesgos: no se proporcionan evaluaciones de sesgo ni de robustez en la informacion disponible; como modelo de similitud imagen-texto, las etiquetas dependen de la formulacion de los prompts.
- Idiomas soportados no documentados: el comportamiento multilingue de los prompts no esta verificado en la informacion proporcionada.
- Licencia apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; conviene revisar tambien las condiciones del checkpoint original google/siglip2-base-patch16-224.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; la version de la libreria de exportacion referenciada es v0.70.0 y las herramientas QAIRT 2.51 y ONNX Runtime 1.30.0, por lo que conviene fijar versiones en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/SigLIP2
- Checkpoint original: https://huggingface.co/google/siglip2-base-patch16-224
- Repositorio Qualcomm AI Hub Models (SigLIP2): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/siglip2
- Qualcomm AI Hub (modelo SigLIP2): https://aihub.qualcomm.com/models/siglip2
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper referenciado (arXiv:2502.14786): https://arxiv.org/abs/2502.14786
- Web de Qualcomm: https://www.qualcomm.com/
