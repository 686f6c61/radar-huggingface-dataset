# qualcomm/Swin-Tiny

## Resumen

Swin-Tiny es un modelo de visión por computador basado en la arquitectura Swin Transformer, publicado por Qualcomm en su repositorio de Hugging Face como parte del ecosistema Qualcomm AI Hub Models. El modelo realiza clasificación de imágenes sobre el conjunto ImageNet (resolución de entrada 224x224) y también puede emplearse como backbone para tareas visuales más complejas, como detección de objetos o segmentación. Cuenta con 28,8 millones de parámetros y un tamaño en precisión float de 110 MB (29,9 MB en cuantización w8a16).

Lo relevante de esta ficha no es el modelo en sí, sino el empaquetado: Qualcomm distribuye artefactos pre-exportados y optimizados para ejecutarse en la NPU de dispositivos Snapdragon y Dragonwing, con runtimes ONNX, QNN_DLC y TFLite. Esto permite desplegar un clasificador de imágenes con latencias de entre 3 y 35 ms según el chipset, sin necesidad de compilar el modelo desde cero. La licencia BSD-3-Clause facilita el uso comercial.

El repositorio ocupa 10,6 GB porque incluye múltiples artefactos exportados y configuraciones, no porque el modelo tenga ese tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (vision transformer jerarquico con ventanas desplazadas) |
| Parametros totales | 28,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | float, w8a16 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch, ONNX, QNN_DLC, TFLite |

## Arquitectura y entrenamiento

Swin-Tiny es un Swin Transformer, una arquitectura de vision transformer jerarquica que construye representaciones a múltiples escalas mediante bloques de atención por ventanas desplazadas (shifted window attention). Esta implementación concreta se basa en la disponible en `torchvision.models.swin_transformer`. El checkpoint incluido está entrenado sobre ImageNet, según indica la model card.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset más allá de ImageNet, ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de clasificación de imágenes). Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de la arquitectura Swin original, descrita en el paper arXiv:2103.14030. El valor añadido de esta publicación es la exportación y optimización para NPUs de Qualcomm mediante Qualcomm AI Hub Workbench.

## Capacidades

- Clasificación de imágenes sobre ImageNet con entrada de 224x224 píxeles.
- Uso como backbone para modelos visuales más complejos (detección, segmentación, clasificación fine-tuned).
- Ejecución optimizada en NPU de chipsets Snapdragon y Dragonwing mediante los runtimes ONNX, QNN_DLC y TFLite.
- Exportación con configuraciones personalizadas (pesos fine-tuned, formas de entrada propias, dispositivos objetivo) mediante la librería Qualcomm AI Hub Models.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles: el modelo se ejecuta en la NPU de un Snapdragon 8 Gen 3 en aproximadamente 5,9 ms en float y 5,3 ms en w8a16, lo que permite clasificar fotogramas de cámara en tiempo real sin salir del dispositivo.
- Filtrado y moderación de contenido en el borde: al clasificar imágenes localmente con latencias de milisegundos, se puede prefiltrar contenido antes de enviarlo a un servidor, reduciendo ancho de banda y preservando privacidad.
- Backbone para fine-tuning en tareas específicas: el modelo puede servir como extractor de características para entrenar clasificadores de dominio (por ejemplo, defectos industriales o especies vegetales) partiendo de los pesos preentrenados en ImageNet.
- Clasificación en dispositivos IoT con Qualcomm Dragonwing: chipsets como el IQ-8275 ejecutan el modelo en 8,2 ms (float) o 6,6 ms (w8a16), adecuado para cámaras industriales o agrícolas con presupuesto de cómputo limitado.
- Prototipado rápido en Qualcomm AI Hub Workbench: el flujo permite compilar, perfilar y evaluar el modelo en dispositivos alojados sin disponer del hardware físico, útil para validar latencias antes de comprometer un diseño.
- Aplicaciones de visión en PC con Snapdragon X Elite: con 8,9 ms en float y 7,9 ms en w8a16, el modelo puede integrarse en aplicaciones de escritorio para clasificación de capturas o análisis de imágenes en local.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (top-1/top-5 en ImageNet) ni resultados de benchmarks académicos estándar. Sí incluye una tabla de rendimiento de inferencia por dispositivo, de la que se extraen los siguientes datos representativos:

| Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 3,455 | 0 - 189 | NPU |
| ONNX | float | Snapdragon 8 Elite For Galaxy Mobile | 4,172 | 0 - 179 | NPU |
| ONNX | float | Snapdragon X2 Elite | 3,636 | 2 - 2 | NPU |
| ONNX | float | Snapdragon X Elite | 8,875 | 58 - 58 | NPU |
| ONNX | float | Snapdragon 8 Gen 3 Mobile | 5,867 | 0 - 252 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 Mobile | 13,191 | 0 - 245 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 2,963 | 0 - 213 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 3 Mobile | 5,264 | 0 - 285 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 1 Mobile | 9,108 | 0 - 284 | NPU |
| ONNX | w8a16 | Qualcomm Dragonwing IQ-8275 | 6,588 | 0 - 5 | NPU |
| ONNX | w8a16 | Qualcomm Dragonwing QCS6490 | 17,018 | 0 - 4 | NPU |
| ONNX | w8a16 | Qualcomm Dragonwing Q-6690 | 35,852 | no disponible | NPU |

No se han publicado resultados de benchmarks de precisión (ImageNet top-1/top-5) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 110 MB en float y 29,9 MB en w8a16 (tamaño del checkpoint). La memoria pico medida en dispositivo oscila entre 2 MB y 285 MB según chipset y precisión.
- GPU recomendadas: no aplica; el modelo está optimizado para NPU de Qualcomm. Puede ejecutarse en GPU convencional mediante PyTorch u ONNX Runtime, pero no se publican métricas para ese escenario.
- Cabe en cualquier dispositivo con NPU Snapdragon/Dragonwing listado en la tabla de rendimiento; también en consumer GPU por su reducido tamaño, aunque sin datos de rendimiento.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLite, y la librería Qualcomm AI Hub Models para exportación personalizada. No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a un modelo de visión).
- Latencia y throughput estimados: latencias de 3,1 a 35,9 ms por inferencia según chipset y precisión (ver tabla de benchmarks). No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swin-Tiny (Qualcomm) | 28,8 M | Imagen 224x224 | BSD-3-Clause | Hugging Face + AI Hub | Optimizado para NPU Qualcomm, artefactos ONNX/QNN/TFLite |
| Swin-Tiny (torchvision) | 28,3 M | Imagen 224x224 | BSD-3-Clause | torchvision | Implementación de referencia, sin optimización NPU |
| ViT-Base/16 | 86 M | Imagen 224x224 | Apache 2.0 (según checkpoint) | Hugging Face | Transformer plano, sin jerarquía multi-escala; mayor tamaño |
| ResNet-50 | 25,6 M | Imagen 224x224 | BSD-3-Clause (torchvision) | torchvision | CNN clásica, menor coste de atención; sin optimización NPU Qualcomm específica |

La comparativa se limita a características estructurales; no se dispone de métricas de precisión comparadas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado sobre ImageNet, hereda los sesgos de dicho dataset (clases desbalanceadas, sesgo geográfico y cultural).
- Riesgo de alucinación: no aplica en el sentido habitual (es un clasificador, no un generador); sí existe riesgo de clasificación errónea en clases poco representadas o imágenes fuera de dominio.
- Limitaciones de contexto o idioma: no aplica; es un modelo de visión sin capacidades lingüísticas. La entrada está fijada a 224x224 en la configuración por defecto, aunque se puede exportar con formas personalizadas.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin endoso; revisar los términos de los artefactos exportados y de QAIRT/ONNX Runtime.
- Caveats para producción: las métricas de precisión no están publicadas en la model card; conviene validar el modelo en el dominio objetivo antes de desplegarlo. Los artefactos están atados a versiones concretas de QAIRT (2.51) y ONNX Runtime (1.30.0), lo que puede requerir actualizaciones al cambiar de SDK. El repositorio de 10,6 GB incluye múltiples artefactos; descargar solo el formato necesario.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Swin-Tiny
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/swin_tiny
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/swin_tiny
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/swin_transformer.py
- Paper Swin Transformer (arXiv:2103.14030): https://arxiv.org/abs/2103.14030
- Web de Qualcomm: https://www.qualcomm.com/
