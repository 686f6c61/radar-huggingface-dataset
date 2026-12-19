# qualcomm/ConvNext-Base

## Resumen

ConvNext-Base de Qualcomm es una exportación optimizada del conocido modelo de clasificación de imágenes ConvNeXt-Base, adaptada específicamente para su despliegue en dispositivos con aceleración NPU de Qualcomm (Snapdragon, Dragonwing, QCS). El modelo original procede de `torchvision` y está entrenado sobre ImageNet; Qualcomm distribuye artefactos ya compilados en formatos ONNX, QNN_DLC y TFLite, listos para ejecutarse en hardware Qualcomm con el SDK QAIRT.

Se trata de un modelo de visión por computador puramente convolucional, con 88,6 millones de parámetros y entrada fija de 224x224 píxeles, pensado para clasificación de imágenes y como backbone para tareas derivadas (detección, segmentación, clasificación fine-tuned). Su relevancia radica en que ofrece latencias de milisegundos en NPU de móvil y cómputo de borde, con versiones cuantizadas w8a16 que reducen el peso de 338 MB a 88,7 MB.

No es un modelo de lenguaje: no tiene contexto textual, ni capacidades de generación, ni soporte multilingüe. La ficha se centra, por tanto, en su uso como clasificador de imágenes en el ecosistema Qualcomm AI Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Base (red convolucional pura, inspirada en diseños tipo transformer) |
| Parametros totales | 88,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 píxeles) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (artefactos pre-exportados); checkpoint PyTorch original vía torchvision |

## Arquitectura y entrenamiento

ConvNeXt-Base es una red neuronal convolucional pura que moderniza el diseño de ResNet incorporando decisiones inspiradas en transformers: kernels convolucionales grandes (7x7) en la primera capa, normalización LayerNorm en lugar de BatchNorm, función de activación GELU, menos capas de normalización y un esquema de bloques invertidos con convoluciones depthwise. El checkpoint distribuido por Qualcomm corresponde al modelo base de `torchvision`, entrenado sobre ImageNet-1k para clasificación de 1000 clases.

Qualcomm no ha realizado un reentrenamiento propio del modelo; su aportación es la compilación, perfilado y cuantización para NPU de Qualcomm mediante Qualcomm AI Hub Workbench y el SDK QAIRT. La versión w8a16 aplica cuantización de pesos a 8 bits manteniendo activaciones en 16 bits, lo que reduce el tamaño del artefacto de 338 MB a 88,7 MB y acelera la inferencia en NPU (por ejemplo, de 3,206 ms a 1,94 ms en Snapdragon 8 Elite Gen 5 for Galaxy). No se documenta en la información disponible el uso de técnicas como RLHF, DPO ni aumentación de datos específica.

## Capacidades

- Clasificación de imágenes sobre las 1000 clases de ImageNet con entrada fija de 224x224 píxeles.
- Uso como backbone convolucional para modelos derivados: detección de objetos, segmentación semántica o clasificación fine-tuned en dominios específicos.
- Ejecución en NPU de dispositivos Qualcomm (Snapdragon móvil, Snapdragon X para PC, Dragonwing y QCS para IoT y cómputo de borde).
- Soporte de cuantización w8a16 para reducir huella de memoria y latencia.
- Exportación personalizable mediante la librería `ai-hub-models` (pesos fine-tuned, formas de entrada personalizadas, configuraciones de dispositivo y runtime).
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en tiempo real en móvil: el modelo se ejecuta en NPU con latencias de 1,9 a 18,5 ms según el chipset (Snapdragon 8 Elite Gen 5 for Galaxy a 1,94 ms en w8a16; Snapdragon 8 Gen 1 a 6,981 ms), lo que permite clasificar fotogramas de cámara a 30 fps o más sin cargar la CPU.
- Etiquetado automático de fotos en la galería del dispositivo: con 88,7 MB en w8a16, el modelo cabe en memoria de un móvil de gama media-alta y puede categorizar imágenes localmente sin enviar datos a la nube, lo que reduce latencia y preserva la privacidad.
- Control de calidad visual en líneas de producción industriales: usando los chipsets Dragonwing (QCS8550, QCS6490, IQ-8275), el modelo clasifica piezas o defectos en cómputo de borde con latencias de 4,7 a 20,2 ms en w8a16, adecuado para inspección en tiempo real.
- Backbone para fine-tuning en dominios específicos: la librería `ai-hub-models` permite reexportar el modelo con pesos fine-tuned y formas de entrada personalizadas, de modo que un equipo puede adaptar ConvNeXt-Base a clasificación médica, agrícola o de productos y desplegarlo en NPU.
- Filtrado y moderación de contenido visual en aplicaciones de mensajería: clasificar imágenes entrantes en el propio dispositivo antes de subirlas a un servicio, usando la versión ONNX float o w8a16 según el chipset del usuario.
- Clasificación en dispositivos IoT y cámaras inteligentes: con chipsets como QCS6490 o Dragonwing Q-6690, el modelo en TFLite u ONNX puede integrarse en firmware de cámaras y sensores para etiquetado local de escenas.
- Prototipado y benchmarking de pipelines de visión en Qualcomm AI Hub: el modelo sirve como referencia para medir rendimiento de NPU en distintos chipsets antes de elegir el hardware objetivo de un producto.

## Benchmarks y rendimiento

La información disponible no incluye métricas de precisión (top-1, top-5) sobre ImageNet, pero sí latencias y memoria pico medidas por Qualcomm AI Hub Workbench en distintos chipsets. Se muestran las más representativas:

| Chipset | Runtime | Precision | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 2,813 | 0 - 185 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 3,087 | 0 - 186 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 3,206 | 1 - 190 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 1,940 | 0 - 207 | NPU |
| Snapdragon X Elite | ONNX | float | 7,226 | 176 - 176 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 4,947 | 89 - 89 | NPU |
| Snapdragon 8 Gen 1 | ONNX | float | 18,503 | 1 - 309 | NPU |
| Snapdragon 8 Gen 1 | ONNX | w8a16 | 6,981 | 0 - 266 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 7,127 | 0 - 194 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a16 | 4,816 | 0 - 4 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 20,229 | 1 - 4 | NPU |
| Dragonwing Q-6690 | ONNX | w8a16 | 69,214 | 0 - 380 | NPU |

No se han publicado resultados de benchmarks de precisión (accuracy, mAP, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: artefacto float de 338 MB y artefacto w8a16 de 88,7 MB; memoria pico medida en NPU entre 1 MB y 380 MB según chipset y precisión.
- GPU/acceleradores recomendados: NPU integrada en Snapdragon 8 Elite, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS8550, QCS8450, QCS6490 y Q-6690/Q-8750.
- Cabe en dispositivos de consumo: sí, en móviles y PC con Snapdragon (gama alta y media-alta), así como en placas IoT con QCS6490.
- Opciones de despliegue: ONNX Runtime (1.30.0), QAIRT 2.51 con QNN_DLC, y TFLite; exportación personalizada con la librería `ai-hub-models` (v0.70.0).
- Latencia/throughput: entre 1,94 ms (w8a16 en Snapdragon 8 Elite Gen 5 for Galaxy) y 69,2 ms (w8a16 en Dragonwing Q-6690); el throughput implícito es de 14 a 515 inferencias por segundo según chipset y precisión.
- No se documenta despliegue en GPU NVIDIA ni en CPU genérica en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ConvNext-Base (Qualcomm) | 88,6 M | 224x224 | BSD-3-Clause | ONNX, QNN_DLC, TFLite en HF | Optimizado para NPU Qualcomm |
| ConvNeXt-Base (torchvision) | 88,6 M | 224x224 | BSD-3-Clause | PyTorch en torchvision | Checkpoint original, sin optimización NPU |
| ResNet-50 | ~25,6 M | 224x224 | BSD-3-Clause | PyTorch, ONNX, TFLite | Menor tamaño, menor precisión típica en ImageNet |
| ViT-Base/16 | ~86 M | 224x224 | Apache-2.0 (según implementación) | PyTorch, ONNX | Transformer de visión; mayor coste de atención |

La información disponible no incluye métricas comparativas de precisión entre estos modelos; la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto, no tiene contexto lingüístico y no admite instrucciones en lenguaje natural.
- Entrada fija de 224x224 píxeles en los artefactos pre-exportados; para otras resoluciones hay que reexportar con `ai-hub-models`.
- Clasificación limitada a las 1000 clases de ImageNet en el checkpoint base; para dominios específicos requiere fine-tuning.
- Riesgo de sesgo heredado del dataset ImageNet (categorías desbalanceadas, sesgos culturales y de representación).
- Riesgo de error en clases visualmente similares o en imágenes fuera de distribución; no se documentan métricas de calibración ni umbrales de confianza.
- La licencia BSD-3-Clause permite uso comercial con atribución y sin endoso; conviene revisar los términos de los artefactos pre-exportados y del SDK QAIRT.
- Los artefactos están orientados a NPU Qualcomm; su uso en GPU o CPU genérica no está optimizado ni documentado.
- El repositorio ocupa 25 GB, aunque los artefactos individuales pesan entre 88,7 MB y 338 MB; hay que descargar solo el formato y precisión necesarios.
- No se han publicado métricas de precisión en la información disponible, por lo que no se puede verificar el impacto de la cuantización w8a16 en accuracy.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/ConvNext-Base
- Página en Qualcomm AI Hub: https://aihub.qualcomm.com/models/convnext_base
- Repositorio ai-hub-models (ConvNext-Base): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/convnext_base
- Implementación original en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/convnext.py
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de ConvNeXt (arXiv:2201.03545): https://arxiv.org/abs/2201.03545
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Web corporativa de Qualcomm: https://www.qualcomm.com/
