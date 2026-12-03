# timm/emo2_5m.dist_in1k

## Resumen

emo2_5m.dist_in1k es un modelo de clasificación de imágenes de la familia EMOv2, desarrollado por los autores del paper (Zhang et al.) y distribuido en formato compatible con la librería `timm` (PyTorch Image Models) por el equipo de timm. Con solo 5,1 millones de parámetros, está diseñado para tareas de visión por computador en entornos con recursos muy limitados, como dispositivos móviles, sistemas embebidos o pipelines de inferencia de alto rendimiento.

El modelo emplea una arquitectura basada en el bloque EMO Inverted Residual Mobile Block (iRMB), ampliado en EMOv2 con un mecanismo de atención con compartición de parámetros que combina atención local por ventanas con una ruta de atención global con stride. Se entrenó sobre ImageNet-1k con destilación de conocimiento desde un profesor TResNet-L-V2, lo que explica la mejora de precisión frente a la variante sin destilación (80,85 % Top-1 frente a 79,44 %).

Es relevante ahora porque demuestra que es posible alcanzar precisión competitiva en clasificación de imágenes con un coste computacional de solo 1,0 GMACs y 13,1 millones de activaciones, lo que lo hace atractivo para despliegues en el borde y para tareas de extracción de características o embeddings visuales dentro de sistemas mayores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EMOv2 (transformer híbrido con iRMB y atención con compartición de parámetros) |
| Parámetros totales | 5.147.736 (5,1 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; imagen de entrada 224 x 224) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | unknown (el repositorio original no proporciona licencia) |
| Formato de pesos | safetensors |
| GMACs | 1,0 |
| Activaciones | 13,1 M |
| Tamaño de imagen | 224 x 224 |
| Dataset de entrenamiento | ImageNet-1k |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

EMOv2 extiende el bloque EMO Inverted Residual Mobile Block (iRMB) con un mecanismo de atención con compartición de parámetros que mezcla atención local por ventanas con una ruta de atención global con stride. Esta combinación permite capturar dependencias de largo alcance sin el coste cuadrático de la atención global completa, manteniendo el modelo en el rango de los 5 millones de parámetros. La arquitectura es un transformer híbrido orientado a eficiencia computacional, con 1,0 GMACs por imagen de 224 x 224.

El entrenamiento se realizó sobre ImageNet-1k por los autores del paper, con destilación de conocimiento desde un profesor TResNet-L-V2. El checkpoint oficial fue convertido al formato de state-dict de `timm`. Los detalles sobre composición exacta del dataset, número de tokens de entrenamiento (en el sentido de imágenes procesadas) o uso de técnicas de aumento adicionales no están disponibles en la información proporcionada.

## Capacidades

- Clasificación de imágenes sobre ImageNet-1k (1.000 clases).
- Extracción de mapas de características multiescala mediante `features_only=True`, con salidas de formas [1, 48, 56, 56], [1, 72, 28, 28], [1, 160, 14, 14] y [1, 288, 7, 7].
- Generación de embeddings de imagen (vector de 288 dimensiones tras el pooling) para tareas de similitud, recuperación o clustering.
- Uso como backbone o encoder visual en pipelines de visión por computador.
- Inferencia eficiente en CPU y GPU de baja potencia gracias a su reducido coste computacional.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Clasificación de imágenes en dispositivos móviles o embebidos: con 5,1 M de parámetros y 1,0 GMACs, el modelo cabe en memoria de dispositivos con recursos muy limitados y permite clasificación en tiempo real sin GPU dedicada.
- Extracción de características para sistemas de recuperación visual: los embeddings de 288 dimensiones permiten construir índices de similitud para búsqueda de imágenes por contenido en grandes catálogos.
- Backbone en pipelines de detección o segmentación: la salida multiescala con `features_only=True` sirve como encoder para cabezales de detección en sistemas de visión industrial.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes en flujos de subida para descartar o etiquetar categorías antes de un análisis más costoso.
- Preentrenamiento y fine-tuning para dominios específicos: al ser un modelo pequeño, es viable reentrenarlo o ajustarlo con datasets propios en hardware modesto.
- Prototipado e investigación en visión eficiente: sirve como línea base para comparar arquitecturas ligeras y para experimentar con destilación de conocimiento.
- Clasificación en el borde para IoT: integrable en cámaras inteligentes o sensores con capacidad de cómputo reducida para tareas de reconocimiento de escenas.

## Benchmarks y rendimiento

Resultados de validación en ImageNet-1k evaluados en `timm` (interpolación bicúbica, `crop_pct=0.875`):

| Modelo | Params (M) | Tamaño imagen | Top-1 | Top-5 |
|---|---:|---:|---:|---:|
| emo_1m.in1k | 1,36 | 224 | 71,490 | 90,366 |
| emo_2m.in1k | 2,38 | 224 | 75,122 | 92,196 |
| emo_5m.in1k | 5,11 | 224 | 78,422 | 93,970 |
| emo2_1m.in1k | 1,46 | 224 | 72,322 | 90,788 |
| emo2_1m.dist_in1k | 1,46 | 224 | 73,484 | 91,188 |
| emo2_2m.in1k | 2,38 | 224 | 75,774 | 92,714 |
| emo2_2m.dist_in1k | 2,38 | 224 | 76,678 | 92,988 |
| emo2_5m.in1k | 5,13 | 224 | 79,442 | 94,458 |
| emo2_5m.dist_in1k | 5,13 | 224 | 80,852 | 95,010 |
| emo2_5m_512.dist_in1k | 5,13 | 512 | 82,920 | 96,106 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una imagen de 224 x 224; en la práctica, unos pocos cientos de MB incluyendo activaciones (13,1 M).
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 1650, RTX 3050, RTX 4090, A100 o H100; el modelo no requiere hardware de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual e incluso en iGPU y CPU.
- Opciones de despliegue: `timm` con PyTorch, exportación a ONNX, TorchScript, o conversión a formatos para inferencia en el borde (por ejemplo, TFLite o Core ML mediante herramientas externas). No se documentan integraciones específicas con vLLM, llama.cpp u Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el coste de 1,0 GMACs sugiere inferencia en milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Params (M) | Contexto/entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| emo2_5m.dist_in1k | 5,13 | 224 x 224 | 80,852 | unknown | Hugging Face (timm) |
| emo2_5m.in1k | 5,13 | 224 x 224 | 79,442 | unknown | Hugging Face (timm) |
| emo_5m.in1k | 5,11 | 224 x 224 | 78,422 | unknown | Hugging Face (timm) |
| emo2_5m_512.dist_in1k | 5,13 | 512 x 512 | 82,920 | unknown | Hugging Face (timm) |

La variante con destilación supera a la versión sin destilar en 1,41 puntos de Top-1 con el mismo tamaño, y la versión a 512 x 512 gana 2,07 puntos adicionales a costa de mayor coste computacional por imagen.

## Limitaciones y advertencias

- Licencia desconocida: el repositorio original no proporciona licencia, lo que impide garantizar el uso comercial sin consultar a los autores.
- Entrenado exclusivamente en ImageNet-1k: puede generalizar mal a dominios muy distintos (imágenes médicas, satelitales, industriales) sin fine-tuning.
- Sesgos heredados del dataset ImageNet-1k, incluyendo desequilibrios de clase y sesgos culturales o geográficos en las anotaciones.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Sin soporte multilingüe ni de texto: es un modelo puramente visual.
- No se documentan resultados de robustez ante perturbaciones, adversariales o cambios de dominio.
- El tamaño reducido limita la precisión frente a modelos de mayor escala; para tareas de alta exigencia conviene evaluar alternativas mayores.
- No hay información sobre cuantización oficial ni sobre rendimiento en formatos distintos de safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timm/emo2_5m.dist_in1k
- Repositorio original EMOv2: https://github.com/zhangzjn/EMOv2
- Paper EMOv2: https://arxiv.org/abs/2412.06674
- Paper EMO (Rethinking Mobile Block): https://arxiv.org/abs/2301.01146
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Modelo emo2_5m.in1k: https://huggingface.co/timm/emo2_5m.in1k
- Modelo emo2_5m_512.dist_in1k: https://huggingface.co/timm/emo2_5m_512.dist_in1k
- Modelo emo2_1m.dist_in1k: https://huggingface.co/timm/emo2_1m.dist_in1k
- Modelo emo2_2m.dist_in1k: https://huggingface.co/timm/emo2_2m.dist_in1k
