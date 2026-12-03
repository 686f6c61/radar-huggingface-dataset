# timm/emo2_1m.dist_in1k

## Resumen

emo2_1m.dist_in1k es un modelo de clasificación de imágenes de muy pequeño tamaño (1,46 millones de parámetros) perteneciente a la familia EMOv2, desarrollada por los autores del paper "EMOv2: Pushing 5M Vision Model Frontier" (Zhang et al., IEEE TPAMI 2025). El modelo implementa una arquitectura híbrida basada en el bloque iRMB (Inverted Residual Mobile Block) de EMO, extendido con un mecanismo de atención spanning con compartición de parámetros que combina atención local por ventanas con una ruta de atención global con stride. Está entrenado sobre ImageNet-1k con destilación de conocimiento desde un profesor TResNet-L-V2, y el checkpoint oficial ha sido convertido al formato de state-dict de la librería `timm`.

El modelo resuelve el problema de la clasificación de imágenes en entornos con severas restricciones de cómputo: con solo 0,3 GMACs y 6,1 millones de activaciones a 224x224, está diseñado para dispositivos de borde, microcontroladores de gama alta y despliegues móviles donde el presupuesto energético y de memoria es crítico. Su relevancia actual radica en que demuestra que es posible alcanzar un 73,5% de Top-1 en ImageNet-1k con menos de 1,5 millones de parámetros, un régimen que hasta hace poco se consideraba dominio de arquitecturas puramente convolucionales muy comprimidas.

La ficha se centra en el checkpoint `emo2_1m.dist_in1k`, la variante destilada del modelo base `emo2_1m.in1k`, que mejora la precisión del modelo sin destilar en aproximadamente 1,16 puntos porcentuales de Top-1 manteniendo idéntico coste computacional en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMOv2 (transformer híbrido con iRMB y spanning attention con compartición de parámetros) |
| Parametros totales | 1.469.556 (1,46 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada 224x224 píxeles) |
| Tipos de cuantizacion | No especificados en la información disponible; al ser safetensors en FP32/FP16 admite cuantización INT8/INT4 vía herramientas externas |
| Idiomas soportados | No aplica (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | unknown (el repositorio upstream no proporciona licencia) |
| Formato de pesos | safetensors |
| GMACs | 0,3 |
| Activaciones | 6,1 M |
| Tamaño de imagen | 224 x 224 |
| Dataset de entrenamiento | ImageNet-1k |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

EMOv2 parte del bloque iRMB (Inverted Residual Mobile Block) introducido en EMO, que combina una convolución depthwise con una proyección expansiva y una contracción, imitando la estructura de un bloque transformer eficiente pero con operaciones puramente convolucionales en su núcleo. Sobre esta base, EMOv2 añade un mecanismo de spanning attention que comparte parámetros entre una ruta de atención local por ventanas (para capturar dependencias de corto alcance) y una ruta de atención global con stride (para agregar contexto de imagen completa). Esta compartición de pesos reduce drásticamente el número de parámetros adicionales frente a mantener dos módulos de atención independientes, lo que explica que el modelo completo quepa en 1,46 M de parámetros.

El entrenamiento se realizó sobre ImageNet-1k (1,28 M de imágenes de entrenamiento, 1000 clases) con destilación de conocimiento desde un profesor TResNet-L-V2, una técnica que en modelos de este tamaño aporta mejoras notables de precisión sin incrementar el coste de inferencia. El checkpoint publicado en `timm` es una conversión del original de los autores al layout de state-dict de PyTorch Image Models. No se dispone de información detallada sobre el número exacto de épocas, la composición del dataset más allá de ImageNet-1k, ni sobre el uso de técnicas de aumento de datos específicas en la información proporcionada.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k con salida de logits por clase.
- Extracción de embeddings de imagen globales (vector de 180 dimensiones tras el pooling, según el ejemplo de la model card) para tareas de recuperación, clustering o búsqueda por similitud.
- Extracción de mapas de características multiescala mediante `features_only=True`, con salidas de 32x56x56, 48x28x28, 80x14x14 y 180x7x7 para entrada 224x224.
- Uso como backbone o encoder en pipelines de detección, segmentación o clasificación transfer learning.
- Inferencia en dispositivos de borde gracias a su reducido número de parámetros y GMACs.
- No dispone de capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.
- No dispone de modo thinking, visión-lenguaje, audio ni capacidades multimodales más allá de la imagen.

## Casos de uso

- Clasificación de imágenes en dispositivos IoT y microcontroladores de gama alta: con 1,46 M de parámetros y 0,3 GMACs, el modelo cabe en memorias flash de pocos megabytes y puede ejecutarse en tiempo real en CPUs ARM Cortex-A o en aceleradores NPU de bajo consumo, por ejemplo para reconocimiento de objetos en cámaras de seguridad domésticas.
- Filtrado previo en pipelines de visión artificial: usar el modelo como primera etapa rápida para descartar imágenes sin interés (por ejemplo, descartar fotogramas sin vehículos antes de pasar a un detector pesado) reduce el coste computacional agregado del sistema.
- Extracción de embeddings para búsqueda visual: el vector de 180 dimensiones tras el pooling sirve para indexar imágenes en bases de datos vectoriales y realizar búsqueda por similitud en catálogos de producto o archivos fotográficos, con un coste de extracción muy inferior al de modelos tipo CLIP.
- Backbone para transfer learning en dominios con pocos datos: al ser un encoder ligero preentrenado en ImageNet-1k, se puede afinar con pocas imágenes para clasificación médica, agrícola o industrial, donde el presupuesto de cómputo para el ajuste fino es limitado.
- Clasificación de residuos o materiales en sistemas embebidos de reciclaje: el modelo puede distinguir entre categorías visuales gruesas (plástico, vidrio, papel, metal) en un clasificador afinado, ejecutándose en la propia máquina de reciclaje sin conexión a la nube.
- Segmentación y detección con `features_only=True`: los mapas de características multiescala (56x56 a 7x7) se pueden conectar a cabezas ligeras de detección de objetos o segmentación semántica en aplicaciones de drones o robótica móvil donde el peso del modelo es un factor limitante.
- Prototipado rápido y educación: por su tamaño mínimo, es adecuado para demostrar técnicas de destilación, arquitecturas eficientes y despliegue en `timm` en entornos docentes o de investigación con recursos limitados.

## Benchmarks y rendimiento

Resultados de validación en ImageNet-1k evaluados en `timm` (interpolación bicúbica, `crop_pct=0.875`), según la model card:

| Modelo | Params (M) | Tamaño imagen | Top-1 | Top-5 |
|---|---:|---:|---:|---:|
| emo_1m.in1k | 1,36 | 224 | 71,490 | 90,366 |
| emo_2m.in1k | 2,38 | 224 | 75,122 | 92,196 |
| emo_5m.in1k | 5,11 | 224 | 78,422 | 93,970 |
| emo_6m.in1k | 6,17 | 224 | 78,984 | 94,156 |
| emo2_1m.in1k | 1,46 | 224 | 72,322 | 90,788 |
| **emo2_1m.dist_in1k** | **1,46** | **224** | **73,484** | **91,188** |
| emo2_2m.in1k | 2,38 | 224 | 75,774 | 92,714 |
| emo2_2m.dist_in1k | 2,38 | 224 | 76,678 | 92,988 |
| emo2_5m.in1k | 5,13 | 224 | 79,442 | 94,458 |
| emo2_5m.dist_in1k | 5,13 | 224 | 80,852 | 95,010 |
| emo2_5m_512.dist_in1k | 5,13 | 512 | 82,920 | 96,106 |

El checkpoint destilado `emo2_1m.dist_in1k` supera al `emo2_1m.in1k` en 1,162 puntos de Top-1 y 0,4 puntos de Top-5 con idéntico coste de inferencia (mismos parámetros y GMACs). No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, en dominios de transferencia como CIFAR, Oxford Flowers o VTAB).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en FP32 para un lote de tamaño 1 a 224x224, dado el reducido número de parámetros (1,46 M) y activaciones (6,1 M). En FP16 o INT8 el consumo se reduce aún más.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada para este modelo; funciona sin problemas en NVIDIA T4, GTX 1650, RTX 3050 o incluso en iGPU Intel/AMD. En A100 o H100 el modelo estaría limitado por el overhead de lanzamiento de kernels, no por cómputo.
- Cabe holgadamente en cualquier GPU de consumo, incluida la gama de entrada, y en CPUs de escritorio y móviles.
- Opciones de despliegue: `timm` con PyTorch (referencia), exportación a ONNX Runtime, TensorRT, OpenVINO, TFLite o Core ML para despliegue en móvil y borde. También es posible ejecutarlo en `llama.cpp`-style solo si se convierte a GGUF, aunque no es un caso de uso habitual para modelos de visión.
- Latencia y throughput estimados: no se han publicado mediciones concretas en la información disponible. Dado el reducido coste de 0,3 GMACs, se espera un throughput de miles de imágenes por segundo en GPU moderna y de decenas a cientos por segundo en CPU móvil, pero estos valores son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Params (M) | Contexto/entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| emo2_1m.dist_in1k | 1,46 | 224x224 | 73,484 | unknown | Hugging Face (timm) |
| emo2_1m.in1k | 1,46 | 224x224 | 72,322 | unknown | Hugging Face (timm) |
| emo_1m.in1k | 1,36 | 224x224 | 71,490 | unknown | Hugging Face (timm) |
| emo2_2m.dist_in1k | 2,38 | 224x224 | 76,678 | unknown | Hugging Face (timm) |
| MobileNetV3-Small | ~2,5 | 224x224 | ~67,7 | Apache 2.0 | TensorFlow/PyTorch |
| MobileNetV4-Conv-S | ~3,8 | 224x224 | ~73,8 | Apache 2.0 | TensorFlow/timm |

La comparación con MobileNetV3-Small y MobileNetV4-Conv-S se ofrece como referencia de la categoría de modelos ultraligeros; los valores de estos últimos son aproximados y provienen del conocimiento general de la literatura, no de la información proporcionada en esta ficha. El modelo EMOv2 de 1,46 M destaca por ofrecer una precisión cercana a MobileNetV4-Conv-S con menos de la mitad de parámetros, a costa de una licencia no declarada que limita su uso comercial sin aclaración previa.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse exclusivamente en ImageNet-1k, hereda los sesgos de representación de ese dataset (predominio de clases occidentales, sesgo geográfico y de contexto fotográfico), lo que puede degradar el rendimiento en dominios no representados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución o con clases no presentes en ImageNet-1k.
- Limitaciones de contexto o idioma: la entrada está fijada a 224x224 píxeles; no procesa texto ni audio, y su vocabulario visual se limita a las 1000 clases de ImageNet-1k.
- Restricciones de licencia: la licencia figura como `unknown` y el repositorio upstream (github.com/zhangzjn/EMOv2) no proporciona licencia. Esto impide asumir permiso para uso comercial; es necesario contactar con los autores antes de desplegarlo en producción.
- Caveat para producción: el modelo es extremadamente pequeño y su precisión (73,5% Top-1) es modesta en términos absolutos; para aplicaciones críticas se recomienda validar exhaustivamente en el dominio objetivo y considerar modelos de mayor tamaño si el presupuesto de cómputo lo permite.
- No se han publicado resultados de robustez frente a perturbaciones adversariales, cambios de dominio o imágenes de baja resolución en la información disponible.
- El checkpoint es una conversión al layout de `timm`; pequeñas diferencias numéricas respecto al original de los autores son posibles.

## Enlaces

- Hugging Face: https://huggingface.co/timm/emo2_1m.dist_in1k
- Repositorio original EMOv2: https://github.com/zhangzjn/EMOv2
- Paper EMOv2: https://arxiv.org/abs/2412.06674
- Paper EMO (Rethinking Mobile Block): https://arxiv.org/abs/2301.01146
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Modelo base sin destilar: https://huggingface.co/timm/emo2_1m.in1k
- Modelo EMO original de 1M: https://huggingface.co/timm/emo_1m.in1k
- Modelo EMOv2 de 5M con entrada 512: https://huggingface.co/timm/emo2_5m_512.dist_in1k
