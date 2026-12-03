# timm/emo2_5m_512.dist_in1k

## Resumen

EMOv2 es una familia de modelos de visión por computador para clasificación de imágenes diseñada para operar en el rango de los 5 millones de parámetros, un territorio tradicionalmente dominado por CNN móviles como MobileNet. El modelo `emo2_5m_512.dist_in1k` es la variante de 5,1 millones de parámetros entrenada a resolución 512 x 512 con destilación de conocimiento desde un profesor TResNet-L-V2 sobre ImageNet-1k. Lo desarrolla el equipo de Jiangning Zhang (publicado en IEEE TPAMI) y el checkpoint ha sido convertido al formato de pesos de `timm` por el equipo de PyTorch Image Models.

La innovación central es el bloque EMO Inverted Residual Mobile Block (iRMB), que combina atención local por ventanas con una ruta de atención global con stride, compartiendo parámetros entre ambas. En esta variante de 512 píxeles, las ventanas de atención son de 8 x 8 en lugar de las 7 x 7 de las versiones a 224 píxeles, lo que permite procesar imágenes de mayor resolución sin disparar el coste computacional.

Es relevante para escenarios de despliegue en dispositivos con recursos muy limitados (edge, móvil, embebido) donde se necesita extraer características visuales de calidad con un presupuesto de parámetros mínimo. Con 5,6 GMACs y 69,9 millones de activaciones, ofrece un equilibrio entre precisión y eficiencia poco habitual en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMOv2 (iRMB con atención local por ventanas y atención global con stride, parámetros compartidos) |
| Parametros totales | 5.147.736 (5,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 512 x 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | unknown (el repositorio upstream no proporciona licencia) |
| Formato de pesos | safetensors (layout de state-dict de `timm`) |
| GMACs | 5,6 |
| Activaciones | 69,9 M |
| Resolución de entrada | 512 x 512 |
| Ventana de atención | 8 x 8 |
| Dataset de entrenamiento | ImageNet-1k |
| Destilación | Sí, desde TResNet-L-V2 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura EMOv2, una evolución del bloque EMO Inverted Residual Mobile Block (iRMB) presentado en el paper de 2023 "Rethinking Mobile Block for Efficient Attention-based Models". EMOv2 extiende ese bloque incorporando un mecanismo de atención con spanning que mezcla atención local por ventanas con una ruta de atención global aplicada con stride, y comparte parámetros entre ambas rutas. Esta combinación permite capturar dependencias de largo alcance sin el coste cuadrático de la atención global completa, manteniendo el modelo en el rango de los 5 millones de parámetros.

El entrenamiento se realizó sobre ImageNet-1k con destilación de conocimiento desde un profesor TResNet-L-V2, lo que explica la diferencia de precisión frente a la variante sin destilación (`emo2_5m.in1k`, 79,442 % Top-1 frente a 80,852 % del modelo destilado a 224 píxeles). La variante de 512 píxeles emplea ventanas de atención de 8 x 8 en lugar de 7 x 7, adaptando el mecanismo a la mayor resolución de entrada. El checkpoint oficial fue convertido al layout de `timm`, lo que permite cargarlo con `timm.create_model`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k, con salida de logits y probabilidades Top-1/Top-5.
- Extracción de mapas de características multiescala mediante `features_only=True`, con mapas de 48x128x128, 72x64x64, 160x32x32 y 288x16x16 para entrada 512x512.
- Generación de embeddings de imagen eliminando la cabeza clasificadora (`num_classes=0`), útil para búsqueda por similitud y retrieval.
- Uso como encoder de características congelado para tareas downstream (detección, segmentación, clasificación de dominio específico) mediante fine-tuning.
- Procesamiento a resolución 512 x 512, adecuado para imágenes con detalle fino que se degrada a 224 píxeles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es exclusivamente un modelo de visión.
- No dispone de modo thinking, visión generativa, audio ni ninguna capacidad multimodal más allá de la entrada de imagen.

## Casos de uso

- Clasificación de imágenes en dispositivos edge: con 5,1 M de parámetros y 5,6 GMACs, el modelo cabe holgadamente en microcontroladores de gama alta y SoCs móviles, permitiendo clasificación en tiempo real sin conexión a la nube.
- Extracción de embeddings para búsqueda visual: eliminando la cabeza clasificadora se obtienen vectores de 288 dimensiones (a partir del mapa 288x16x16) que sirven para indexar y recuperar imágenes por similitud en catálogos o galerías.
- Preprocesado en pipelines de visión artificial industrial: el modelo actúa como extractor de características multiescala para alimentar etapas posteriores de detección de defectos o segmentación en líneas de inspección.
- Prototipado rápido de clasificadores de dominio específico: al ser un backbone pequeño y bien entrenado en ImageNet, el fine-tuning sobre datasets reducidos converge rápido y con bajo coste computacional.
- Filtrado y moderación de contenido en aplicaciones móviles: clasificación on-device de imágenes para descartar contenido no deseado antes de enviarlo a un servidor, reduciendo ancho de banda y latencia.
- Investigación en eficiencia de modelos: como referencia de la frontera de los 5 M de parámetros, sirve para comparar técnicas de destilación, atención eficiente y arquitecturas móviles en experimentos controlados.
- Extracción de características para tareas de clasificación con resolución alta: la variante de 512 píxeles es adecuada para imágenes médicas, satelitales o de documentos donde el detalle fino importa.

## Benchmarks y rendimiento

Resultados de validación en ImageNet-1k evaluados en `timm` (interpolación bicúbica, `crop_pct=0.875`), según la model card:

| Modelo | Params (M) | Tamaño imagen | Top-1 | Top-5 |
|---|---:|---:|---:|---:|
| emo_1m.in1k | 1,36 | 224 | 71,490 | 90,366 |
| emo_2m.in1k | 2,38 | 224 | 75,122 | 92,196 |
| emo_5m.in1k | 5,11 | 224 | 78,422 | 93,970 |
| emo_6m.in1k | 6,17 | 224 | 78,984 | 94,156 |
| emo2_1m.in1k | 1,46 | 224 | 72,322 | 90,788 |
| emo2_1m.dist_in1k | 1,46 | 224 | 73,484 | 91,188 |
| emo2_2m.in1k | 2,38 | 224 | 75,774 | 92,714 |
| emo2_2m.dist_in1k | 2,38 | 224 | 76,678 | 92,988 |
| emo2_5m.in1k | 5,13 | 224 | 79,442 | 94,458 |
| emo2_5m.dist_in1k | 5,13 | 224 | 80,852 | 95,010 |
| emo2_5m_512.dist_in1k | 5,13 | 512 | 82,920 | 96,106 |

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 para un lote pequeño; el modelo pesa aproximadamente 20 MB en FP32 y las activaciones son de 69,9 M por imagen, por lo que un lote de 32 imágenes a 512x512 requiere del orden de 2-3 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090 y superiores lo ejecutan con enorme holgura. También es viable en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en iGPU y NPUs móviles.
- Opciones de despliegue: `timm` con PyTorch (referencia), exportación a ONNX Runtime, TensorRT, OpenVINO y TFLite para despliegue en edge.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el reducido número de GMACs (5,6), se espera un throughput alto en GPU, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Params (M) | Resolución | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| emo2_5m_512.dist_in1k | 5,13 | 512 | 82,920 | unknown | Hugging Face (timm) |
| emo2_5m.dist_in1k | 5,13 | 224 | 80,852 | unknown | Hugging Face (timm) |
| emo_5m.in1k | 5,11 | 224 | 78,422 | desconocida | Hugging Face (timm) |
| emo2_2m.dist_in1k | 2,38 | 224 | 76,678 | unknown | Hugging Face (timm) |

La comparativa directa con CNN móviles de referencia como MobileNetV3 o EfficientNet no está disponible en la información proporcionada. Dentro de la propia familia EMO/EMOv2, la variante de 512 píxeles con destilación es la de mayor precisión con diferencia (82,920 % Top-1) manteniendo el mismo número de parámetros que la versión a 224 píxeles.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse exclusivamente en ImageNet-1k, hereda los sesgos de ese dataset en cuanto a representación de clases, geografía y demografía; no se han publicado análisis específicos de sesgo para este checkpoint.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución o de dominios muy distintos a ImageNet.
- Limitaciones de contexto o idioma: no procesa texto ni lenguaje; su alcance es exclusivamente visual y limitado a las 1.000 clases de ImageNet-1k en su uso directo.
- Restricciones de licencia: la licencia es `unknown`; el repositorio upstream (github.com/zhangzjn/EMOv2) no proporciona licencia, lo que impide asumir permisos de uso comercial. Es imprescindible contactar con los autores antes de un despliegue en producción.
- Caveat para producción: el modelo está pensado como backbone o clasificador de propósito general; para clases específicas de negocio requiere fine-tuning, y la resolución 512 implica mayor coste de preprocesado que las variantes a 224.
- La conversión a `timm` puede introducir diferencias menores frente al checkpoint original del paper; los resultados de la tabla son los reportados en `timm`, no necesariamente idénticos a los del paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timm/emo2_5m_512.dist_in1k
- Repositorio original EMOv2: https://github.com/zhangzjn/EMOv2
- Paper EMOv2: Pushing 5M Vision Model Frontier: https://arxiv.org/abs/2412.06674
- Paper Rethinking Mobile Block for Efficient Attention-based Models: https://arxiv.org/abs/2301.01146
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Variante sin destilación a 224: https://huggingface.co/timm/emo2_5m.in1k
- Variante destilada a 224: https://huggingface.co/timm/emo2_5m.dist_in1k
