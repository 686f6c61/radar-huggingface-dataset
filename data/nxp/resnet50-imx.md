# nxp/resnet50-imx

## Resumen

ResNet50V2 es una red neuronal convolucional de 50 capas construida sobre conexiones residuales (skip connections), que resuelven el problema del desvanecimiento del gradiente y permiten entrenar redes muy profundas. La variante V2 reordena el bloque residual para emplear normalización por lotes pre-activación. Dada una imagen RGB, la red devuelve un vector de 1000 probabilidades de clase sobre las clases de ImageNet. Los autores originales son Kaiming He, Xiangyu Zhang, Shaoqing Ren y Jian Sun (Microsoft Research), con implementación de The TensorFlow Authors.

Este repositorio, publicado por NXP, contiene el modelo ResNet50V2 cuantizado a int8 (entrada int8, salida int8) y compilado para los procesadores NXP i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952. El paquete incluye además los scripts para regenerar los artefactos (`recipe.sh`), un ejemplo de inferencia (`example.py`) y un script de evaluación (`evaluate.py`). El objetivo es permitir inferencia acelerada en la NPU integrada de estas plataformas de borde, no el entrenamiento ni el ajuste fino.

La relevancia actual reside en el despliegue de visión artificial en dispositivos de borde con recursos limitados: al estar totalmente cuantizado y compilado para delegados NPU específicos (VX, Ethos-U y Neutron), permite clasificación de imágenes en tiempo real sobre hardware embebido de bajo consumo, con un tamaño de fichero de aproximadamente 26 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (ResNet50V2) con bloques bottleneck y normalización por lotes pre-activación |
| Parametros totales | ~25,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224x3) |
| Tipos de cuantizacion | int8 (entrada int8, salida int8), calibrado sobre subconjunto de ImageNetV2 |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | TensorFlow Lite (`.tflite`) con delegados NPU; runtime LiteRT |
| Entrada | Imagen color (1, 224, 224, 3), dtype int8 |
| Salida | Vector de probabilidades (1, 1000), dtype int8 |
| Operaciones | ~6 977 MOPS |
| Tamano del fichero (int8) | 26 290 072 bytes |
| Hardware objetivo | i.MX 8M Plus, i.MX 93, i.MX 95, i.MX 952 |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional residual de 50 capas. Los bloques residuales con pre-activación (V2) aplican normalización por lotes y activación antes de las convoluciones, lo que mejora la propagación del gradiente en redes profundas. El modelo original se entrenó sobre ImageNet para clasificación en 1000 clases; este repositorio no reentrena el modelo, sino que parte de los pesos ImageNet de `tf.keras.applications.ResNet50V2` y los transforma.

Las modificaciones realizadas por NXP consisten en: (1) conversión del modelo Keras a TensorFlow Lite int8 con calibración sobre un subconjunto comercialmente utilizable de ImageNetV2 (~100 imágenes redimensionadas a 224x224 y preprocesadas con `tf.keras.applications.resnet_v2.preprocess_input`, con píxeles escalados al rango [-1, 1]); (2) compilación para i.MX 93 con Vela para la NPU Ethos-U65, con las etiquetas `lf-6.18.20_2.0.0` y `lf-6.18.37_2.1.0`; y (3) conversión para i.MX 95 e i.MX 952 con el SDK eIQ Neutron en las versiones 3.1.3, 3.2.1 y 3.2.3. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de destilación.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet a partir de una entrada RGB de 224x224.
- Inferencia cuantizada int8 de extremo a extremo, con entrada y salida en int8.
- Aceleración por NPU mediante delegados específicos: VX para i.MX 8M Plus, Ethos-U para i.MX 93 y Neutron para i.MX 95 e i.MX 952.
- Despliegue sobre runtime LiteRT (TensorFlow Lite) en plataformas embebidas de NXP.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de procesamiento de lenguaje natural.
- No incluye modo de razonamiento (thinking), visión generativa, audio ni otras modalidades más allá de la clasificación de imagen.

## Casos de uso

- Clasificación de imágenes en cámaras de vigilancia de borde: el modelo procesa fotogramas de 224x224 en la NPU del i.MX 8M Plus o i.MX 93, permitiendo etiquetar objetos en tiempo real sin enviar vídeo a la nube y reduciendo el ancho de banda y la latencia.
- Control de calidad industrial en línea de producción: sobre un i.MX 95 con NPU Neutron, el modelo puede clasificar piezas o defectos visuales a partir de capturas de cámara, integrándose en un PLC o sistema de visión embebido.
- Reconocimiento de especies o productos en dispositivos de consumo: por ejemplo, una aplicación de identificación de razas de perros o de productos en un lector inteligente, aprovechando las 1000 clases de ImageNet y el bajo consumo del hardware.
- Preprocesado visual en sistemas de robótica de borde: el modelo actúa como extractor de etiquetas de clase para módulos de navegación o manipulación, ejecutándose en el mismo SoC que controla los actuadores.
- Clasificación de imágenes en pasarelas IoT con conectividad intermitente: al ejecutarse localmente en i.MX 952, permite tomar decisiones de filtrado o alerta sin depender de la nube.
- Prototipado y validación de pipelines de visión en entornos embebidos: los scripts `recipe.sh`, `example.py` y `evaluate.py` permiten reproducir la cuantización y evaluar el modelo antes de integrarlo en un producto final.
- Docencia e investigación en despliegue de CNN cuantizadas: el paquete sirve como ejemplo completo de conversión, calibración y compilación para NPUs comerciales con licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica el coste computacional (~6 977 MOPS), el número de parámetros (~25,6 M) y el tamaño del fichero int8 (26 290 072 bytes), pero no proporciona métricas de precisión (top-1, top-5) ni comparativas de latencia o throughput en las plataformas objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido convencional; el modelo está diseñado para memoria unificada de SoC embebidos. El fichero int8 ocupa aproximadamente 26 MB, por lo que el requisito de memoria es del orden de decenas de MB.
- GPU recomendadas: no aplica; el modelo está optimizado para NPUs integradas en los SoC NXP i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952.
- ¿Cabe en GPU de consumo? No es el objetivo del modelo; no se documenta soporte para GPU de consumo ni para CUDA.
- Opciones de despliegue: runtime LiteRT (TensorFlow Lite) con el delegado NPU correspondiente (VX, Ethos-U o Neutron) sobre las BSP indicadas en el manifiesto de release.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| nxp/resnet50-imx (este modelo) | ~25,6 M | 224x224x3 int8 | int8 | Apache-2.0 | NPUs NXP i.MX 8M Plus, 93, 95, 952 |
| ResNet50V2 original (tf.keras) | ~25,6 M | 224x224x3 float | float32 | Apache-2.0 | CPU/GPU genéricas |
| MobileNetV2 | no disponible en la información | 224x224x3 | float/int8 según variante | Apache-2.0 | CPU/NPU genéricas |

No se dispone en la información proporcionada de datos de rendimiento (precisión top-1/top-5) ni de latencia que permitan una comparación cuantitativa con alternativas. La comparativa se limita a parámetros, formato y plataforma objetivo.

## Limitaciones y advertencias

- El modelo está restringido a clasificación de imágenes en las 1000 clases de ImageNet; no cubre otras tareas de visión como detección, segmentación o descripción de imágenes.
- La calibración int8 se realizó sobre un subconjunto de aproximadamente 100 imágenes de ImageNetV2, lo que puede introducir una pérdida de precisión no cuantificada en la información disponible.
- Los artefactos compilados están atados a versiones concretas de BSP y SDK (Vela `lf-6.18.20_2.0.0` y `lf-6.18.37_2.1.0`; Neutron 3.1.3, 3.2.1 y 3.2.3); usar versiones distintas puede romper la compatibilidad con la NPU.
- El modelo no procesa lenguaje, por lo que no aplican sesgos lingüísticos, pero sí puede heredar sesgos de las clases y distribución de ImageNet (por ejemplo, desequilibrios entre categorías).
- Riesgo de alucinación en el sentido generativo: no aplica; sin embargo, el modelo puede asignar una clase con alta confianza a imágenes fuera de distribución.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones de las BSP y SDK de NXP que acompañan a los artefactos compilados.
- No se documentan métricas de precisión tras la cuantización, por lo que se recomienda ejecutar `evaluate.py` sobre el conjunto de validación propio antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxp/resnet50-imx
- ResNet50V2 en Keras: https://keras.io/api/applications/resnet/#resnet50v2-function
- Paper original ResNet (arXiv:1512.03385): https://arxiv.org/abs/1512.03385
- Paper Identity Mappings in Deep Residual Networks (arXiv:1603.05027): https://arxiv.org/abs/1603.05027
- Repositorio Vela (NXP): https://github.com/nxp-imx/ethos-u-vela
- Artefacto i.MX 8M Plus: https://huggingface.co/nxp/resnet50-imx/blob/main/assets/imx8mplus/resnet50_quant_int8.tflite
- Artefacto i.MX 93 (BSP lf-6.18.20_2.0.0): https://huggingface.co/nxp/resnet50-imx/blob/main/assets/imx93/lf-6.18.20_2.0.0/resnet50_quant_int8_vela.tflite
- Artefacto i.MX 93 (BSP lf-6.18.37_2.1.0): https://huggingface.co/nxp/resnet50-imx/blob/main/assets/imx93/lf-6.18.37_2.1.0/resnet50_quant_int8_vela.tflite
- Artefacto i.MX 95 (Neutron 3.1.3): https://huggingface.co/nxp/resnet50-imx/blob/main/assets/imx95/3.1.3/resnet50_quant_int8_converted.tflite
- Artefacto i.MX 95 (Neutron 3.2.1): https://huggingface.co/nxp/resnet50-imx/blob/main/assets/imx95/3.2.1/resnet50_quant_int8_converted.tflite
- Artefacto i.MX 95 (Neutron 3.2.3): https://huggingface.co/nxp/resnet50-imx/blob/main/assets/imx95/3.2.3/resnet50_quant_int8_converted.tflite
- Artefacto i.MX 952 (Neutron 3.1.3): https://huggingface.co/nxp/resnet50-imx/blob/main/assets/imx952/3.1.3/resnet50_quant_int8_converted.tflite
- Artefacto i.MX 952 (Neutron 3.2.1): https://huggingface.co/nxp/resnet50-imx/blob/main/assets/imx952/3.2.1/resnet50_quant_int8_converted.tflite
- Artefacto i.MX 952 (Neutron 3.2.3): https://huggingface.co/nxp/resnet50-imx/blob/main/assets/imx952/3.2.3/resnet50_quant_int8_converted.tflite
