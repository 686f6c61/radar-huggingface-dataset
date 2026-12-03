# timm/emo2_5m.in1k

## Resumen
emo2_5m.in1k es un modelo de clasificación de imágenes de la familia EMOv2, desarrollado por los autores del artículo EMOv2 (Zhang et al.) y convertido al formato de pesos de la librería `timm` por Ross Wightman. Con solo 5,1 millones de parámetros y 1,0 GMACs, está diseñado para ofrecer el máximo rendimiento posible en el rango de los 5 millones de parámetros, lo que lo sitúa en el segmento de modelos de visión ultraligeros para despliegue en dispositivos con recursos limitados.

La arquitectura EMOv2 extiende el bloque iRMB (Inverted Residual Mobile Block) de EMO con un mecanismo de atención de ventana local combinado con una ruta de atención global con stride, compartiendo parámetros entre ambas. El modelo se entrena desde cero sobre ImageNet-1k a resolución 224x224 y se distribuye con pesos en safetensors listos para usar con `timm.create_model`.

Es relevante para quienes necesitan un clasificador de imágenes de muy bajo coste computacional, extracción de características multi-escala o embeddings visuales en entornos de borde, sin renunciar a una precisión Top-1 del 79,44 % en ImageNet-1k, superior a la de la generación EMO anterior con parámetros similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMOv2 (iRMB con atención de ventana local y atención global con stride, parameter-sharing) |
| Parametros totales | 5.147.736 (5,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; cuantización posterior posible vía herramientas externas) |
| Idiomas soportados | no aplica (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | unknown (el repositorio upstream no proporciona licencia) |
| Formato de pesos | safetensors |
| GMACs | 1,0 |
| Activaciones | 13,1 M |
| Tamaño de imagen | 224 x 224 |
| Dataset de entrenamiento | ImageNet-1k |
| Pipeline | image-classification |

## Arquitectura y entrenamiento
EMOv2 parte del bloque iRMB de EMO, que combina convoluciones invertidas con atención eficiente, y lo amplía con un mecanismo de atención que comparte parámetros entre una ruta de atención local por ventanas y una ruta de atención global con stride. Esta combinación permite capturar dependencias de corto y largo alcance con un coste computacional muy reducido, lo que explica los 1,0 GMACs para 5,1 M de parámetros.

El checkpoint se entrenó sobre ImageNet-1k a 224x224 y fue convertido por el equipo de `timm` al formato de state-dict de PyTorch Image Models. La model card no detalla el número de tokens vistos, la composición exacta del dataset más allá de ImageNet-1k, ni si se aplicaron técnicas de RLHF o ajuste fino adicional; esos datos no están disponibles. La innovación técnica principal es la eficiencia paramétrica: rendimiento cercano a modelos varias veces mayores con una huella de memoria mínima.

## Capacidades
- Clasificación de imágenes en 1.000 clases de ImageNet-1k con salida de logits y probabilidades Top-k.
- Extracción de mapas de características multi-escala mediante `features_only=True` (salidas de 48x56x56, 72x28x28, 160x14x14 y 288x7x7 para entrada 224x224).
- Generación de embeddings de imagen eliminando la cabeza clasificadora (`num_classes=0`) o usando `forward_head(..., pre_logits=True)`.
- Uso como backbone o encoder visual en pipelines de detección, segmentación o recuperación de imágenes.
- Inferencia en CPU y dispositivos de borde gracias a su reducido número de parámetros y GMACs.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo de razonamiento (thinking mode), visión generativa, audio ni otras modalidades.

## Casos de uso
- Clasificación de imágenes en dispositivos de borde: con 5,1 M de parámetros y 1,0 GMACs, el modelo puede ejecutarse en microcontroladores de gama alta, Raspberry Pi o móviles para tareas de etiquetado en tiempo real sin conexión.
- Moderación de contenido visual en servidores de bajo coste: clasificar imágenes subidas por usuarios en categorías genéricas antes de un filtro más fino, aprovechando su baja latencia y huella de memoria.
- Extracción de características para búsqueda visual: usar los embeddings de 288 dimensiones (tras pooling) como índice vectorial para recuperación de imágenes similares en catálogos pequeños o medianos.
- Backbone en pipelines de detección o segmentación: emplear `features_only=True` para obtener mapas multi-escala y alimentar cabezas ligeras en sistemas de visión embebida.
- Preetiquetado de datasets: clasificar automáticamente grandes lotes de imágenes para acelerar el etiquetado humano en proyectos de visión con presupuesto limitado.
- Prototipado rápido en investigación: servir como baseline ultraligero en experimentos de eficiencia de arquitecturas o como punto de comparación frente a modelos mayores.
- Clasificación en entornos con restricciones de memoria: desplegar en contenedores con pocos cientos de MB de RAM, donde modelos de decenas de millones de parámetros no caben.

## Benchmarks y rendimiento
Resultados de validación en ImageNet-1k evaluados en `timm` (interpolación bicúbica, `crop_pct=0.875`):

| Modelo | Params (M) | Tamaño imagen | Top-1 | Top-5 |
|---|---:|---:|---:|---:|
| emo_1m.in1k | 1,36 | 224 | 71,490 | 90,366 |
| emo_2m.in1k | 2,38 | 224 | 75,122 | 92,196 |
| emo_5m.in1k | 5,11 | 224 | 78,422 | 93,970 |
| emo_6m.in1k | 6,17 | 224 | 78,984 | 94,156 |
| emo2_1m.in1k | 1,46 | 224 | 72,322 | 90,788 |
| emo2_2m.in1k | 2,38 | 224 | 75,774 | 92,714 |
| emo2_5m.in1k | 5,13 | 224 | 79,442 | 94,458 |
| emo2_5m.dist_in1k | 5,13 | 224 | 80,852 | 95,010 |
| emo2_5m_512.dist_in1k | 5,13 | 512 | 82,920 | 96,106 |

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequeños; el modelo en sí ocupa unos 20 MB en safetensors y las activaciones son de 13,1 M.
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100; el modelo no aprovecha GPUs de gama alta por su reducido tamaño, pero funciona sin problema.
- Cabe en cualquier GPU de consumo e incluso en CPU y aceleradores de borde; también es viable en dispositivos con poca memoria.
- Opciones de despliegue: `timm` con PyTorch, exportación a ONNX o TorchScript, y ejecución en CPU con PyTorch nativo. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se han publicado cifras oficiales de latencia o throughput en la información disponible; por su tamaño, se espera inferencia en el orden de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Params (M) | Contexto/entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| emo2_5m.in1k | 5,13 | 224x224 | 79,442 | unknown | Hugging Face (timm) |
| emo_5m.in1k | 5,11 | 224x224 | 78,422 | unknown | Hugging Face (timm) |
| emo_6m.in1k | 6,17 | 224x224 | 78,984 | unknown | Hugging Face (timm) |
| emo2_5m.dist_in1k | 5,13 | 224x224 | 80,852 | unknown | Hugging Face (timm) |

La variante destilada `emo2_5m.dist_in1k` mejora en 1,41 puntos la precisión Top-1 respecto a este checkpoint, y la versión a 512 píxeles alcanza 82,920. Frente a la generación EMO anterior, emo2_5m.in1k gana aproximadamente 1 punto de Top-1 con un número de parámetros prácticamente idéntico.

## Limitaciones y advertencias
- Licencia desconocida: el repositorio upstream no proporciona licencia, por lo que el uso comercial no está garantizado y requiere consultar con los autores.
- Sesgos heredados de ImageNet-1k: las 1.000 clases, la distribución de imágenes y los desequilibrios del dataset condicionan las predicciones y pueden producir sesgos geográficos o culturales.
- Riesgo de alucinación en sentido figurado: el modelo puede asignar con alta confianza una clase incorrecta cuando la imagen está fuera de la distribución de ImageNet o es ambigua.
- Limitación de resolución: entrenado a 224x224; la variante a 512 requiere un checkpoint distinto (`emo2_5m_512.dist_in1k`).
- Sin capacidades de lenguaje, tool calling ni agentes: no es adecuado para tareas de texto o razonamiento multimodal.
- No se documentan datos de calibración, robustez ante corrupción ni evaluación fuera de ImageNet-1k.
- El rendimiento en dominios especializados (médico, industrial, satelital) no está validado y probablemente requiera ajuste fino.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/timm/emo2_5m.in1k
- Repositorio original EMOv2: https://github.com/zhangzjn/EMOv2
- Paper EMOv2: Pushing 5M Vision Model Frontier: https://arxiv.org/abs/2412.06674
- Paper EMO: Rethinking Mobile Block for Efficient Attention-based Models: https://arxiv.org/abs/2301.01146
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Modelos relacionados: https://huggingface.co/timm/emo_5m.in1k, https://huggingface.co/timm/emo2_5m.dist_in1k, https://huggingface.co/timm/emo2_5m_512.dist_in1k
