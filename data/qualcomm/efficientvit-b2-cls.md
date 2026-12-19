# qualcomm/EfficientViT-b2-cls

## Resumen

EfficientViT-b2-cls es un modelo de clasificación de imágenes y backbone de visión por computador desarrollado originalmente por el equipo de EfficientViT (repositorio CVHub520) y redistribuido por Qualcomm dentro de su catálogo Qualcomm AI Hub Models. Clasifica imágenes de ImageNet a resolución 224x224 y también puede emplearse como extractor de características en arquitecturas más complejas. La versión publicada en este repositorio está pre-exportada y optimizada para ejecutarse en dispositivos con chipsets Qualcomm (Snapdragon y Dragonwing) mediante su NPU.

El modelo tiene 24,3 millones de parámetros y un peso en precisión float de 92,9 MB, lo que lo sitúa en la categoría de backbones ligeros orientados a inferencia en tiempo real. Qualcomm distribuye artefactos en ONNX (float y w8a16), QNN_DLC y TFLite, junto con métricas de latencia medidas sobre hardware real. Su relevancia actual radica en que ofrece una alternativa lista para producción en edge computing: latencias de 2 a 5 ms por imagen en NPUs de gama alta, con licencia BSD-3-Clause permisiva.

La ficha se centra en el paquete tal como lo publica Qualcomm; no se dispone de información detallada sobre el dataset de entrenamiento original ni sobre benchmarks de precisión en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (vision transformer eficiente con atención lineal) |
| Parametros totales | 24,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | float, w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLite |

## Arquitectura y entrenamiento

EfficientViT es una familia de vision transformers diseñada para reducir el coste computacional del mecanismo de atención manteniendo la capacidad de representación. La variante b2 corresponde a un tamaño medio dentro de la familia, con 24,3 M de parámetros y entrada de 224x224 píxeles. El checkpoint publicado está entrenado para clasificación sobre ImageNet, según indica la model card. La implementación de referencia se encuentra en el repositorio CVHub520/efficientvit y el artículo asociado es arXiv:2205.14756.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste fino como RLHF o DPO (poco habituales en modelos de visión). Tampoco se especifican innovaciones de entrenamiento concretas más allá de la propia arquitectura EfficientViT. Qualcomm no ha reentrenado el modelo: su aportación consiste en la compilación, perfilado y exportación a runtimes propietarios (QNN) y estándar (ONNX, TFLite) para su despliegue en NPUs.

## Capacidades

- Clasificación de imágenes de ImageNet a 224x224 píxeles.
- Uso como backbone de extracción de características para tareas downstream (detección, segmentación, clasificación fine-tuned).
- Inferencia en tiempo real en dispositivos móviles y edge con NPU Qualcomm.
- Ejecución en precisión float y en cuantización w8a16.
- Exportación a ONNX, QNN_DLC y TFLite.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni capacidades de visión generativa: es un modelo discriminativo.

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles: el modelo se integra en apps Android mediante ONNX Runtime o QNN y clasifica fotos en 2-5 ms en NPUs Snapdragon de gama alta, lo que permite filtrado y etiquetado en tiempo real sin enviar datos a la nube.
- Backbone para modelos de detección o segmentación personalizados: al ser un backbone ligero con 24,3 M de parámetros, puede fine-tunearse y combinarse con cabezales específicos para tareas de visión en dispositivos con recursos limitados.
- Control de calidad industrial en edge: cámaras conectadas a dispositivos con chipset Qualcomm (Dragonwing IQ-8275, QCS8550) pueden ejecutar clasificación de defectos a 2-5 ms por imagen, permitiendo inspección en línea sin latencia de red.
- Moderación de contenido visual en el dispositivo: clasificación previa de imágenes antes de subirlas a un servidor, reduciendo ancho de banda y mejorando la privacidad al no transmitir contenido sensible.
- Sistemas de visión para robótica y drones: la latencia inferior a 6 ms en NPUs embebidas permite bucles de control en tiempo real con presupuesto computacional reducido.
- Prototipado rápido con Qualcomm AI Hub Workbench: los desarrolladores pueden compilar y perfilar el modelo en dispositivos alojados en la plataforma de Qualcomm para validar latencia y memoria antes de integrarlo en producción.
- Extracción de embeddings para búsqueda visual: el backbone puede generar representaciones de imagen para indexación y recuperación en aplicaciones de catálogo o galería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card solo incluye métricas de latencia y memoria en hardware Qualcomm. A continuación se muestran algunos datos representativos de la tabla de rendimiento proporcionada:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 1,936 | 1 - 74 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 2,014 | 0 - 73 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 2,366 | 0 - 75 | NPU |
| Snapdragon X2 Elite | ONNX | float | 2,461 | 2 - 2 | NPU |
| Snapdragon X Elite | ONNX | float | 4,876 | 49 - 49 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 5,426 | 0 - 146 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a16 | 3,786 | 0 - 5 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 10,33 | 1 - 4 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 2,024 | 0 - 122 | NPU |

La cuantización w8a16 reduce ligeramente la latencia en algunos chipsets (por ejemplo, de 2,366 ms a 2,024 ms en Snapdragon 8 Elite Gen 5 For Galaxy), aunque en otros el efecto es menor o incluso desfavorable en memoria pico. No se proporcionan métricas de precisión tras cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: 92,9 MB en float (peso del modelo); en w8a16 el peso se reduce aproximadamente a la mitad, aunque la model card no da la cifra exacta.
- GPU recomendadas: no aplica de forma nativa; el modelo está optimizado para NPUs Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275, QCS8550, QCS6490, entre otros).
- Cabe en GPUs consumer: sí, cualquier GPU con más de 1 GB de VRAM puede ejecutar la versión ONNX o PyTorch, aunque no está optimizado para CUDA.
- Opciones de despliegue: ONNX Runtime, Qualcomm AI Hub Workbench, QNN (QAIRT 2.51), TFLite, PyTorch (para fine-tuning o exportación).
- Latencia estimada: 1,9 a 5,4 ms en NPUs de gama alta en float; hasta 10,3 ms en chipsets de gama inferior (QCS6490) con w8a16.
- Memoria pico observada: entre 1 MB y 174 MB según chipset y precisión.

## Comparativa con modelos similares

No se dispone de datos comparativos de precisión (top-1/top-5) en la información proporcionada, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| EfficientViT-b2-cls (este) | 24,3 M | Imagen 224x224 | BSD-3-Clause | Hugging Face + Qualcomm AI Hub |
| EfficientViT-b0 | no disponible en la información | Imagen 224x224 | BSD-3-Clause (según repo original) | Repositorio CVHub520 |
| EfficientViT-b1 | no disponible en la información | Imagen 224x224 | BSD-3-Clause (según repo original) | Repositorio CVHub520 |
| EfficientViT-b3 | no disponible en la información | Imagen 224x224 | BSD-3-Clause (según repo original) | Repositorio CVHub520 |

No se han encontrado en la información proporcionada comparativas con otros backbones ligeros (MobileNetV3, ViT-Small, etc.). Se recomienda consultar el artículo arXiv:2205.14756 para resultados comparativos originales.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para clasificación de imágenes de ImageNet; no es un modelo generativo ni soporta tareas de lenguaje.
- No se han publicado métricas de precisión (top-1/top-5) en la información disponible, por lo que no se puede verificar su rendimiento real frente a alternativas.
- La cuantización w8a16 puede degradar la precisión; la model card no reporta el impacto exacto.
- El rendimiento medido corresponde a NPUs Qualcomm; en GPU o CPU el comportamiento puede diferir significativamente.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero conviene revisar los términos de los runtimes propietarios de Qualcomm (QNN, QAIRT) si se usan en producción.
- El repositorio ocupa 5,2 GB, muy superior al tamaño del modelo (92,9 MB), probablemente por incluir múltiples artefactos exportados; conviene descargar solo el formato necesario.
- No se especifica el dataset de entrenamiento original ni posibles sesgos de ImageNet (clases desbalanceadas, sesgos geográficos y culturales).
- La model card no detalla restricciones de uso ni advertencias éticas específicas.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EfficientViT-b2-cls
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/efficientvit_b2_cls
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/efficientvit_b2_cls
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia EfficientViT: https://github.com/CVHub520/efficientvit
- Artículo EfficientViT: https://arxiv.org/abs/2205.14756
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
