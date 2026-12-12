# niels-c/resnet50_vicreg_linhead

## Resumen

ResNet-50 VICReg con cabeza lineal de ImageNet-1k es un clasificador de imágenes construido a partir de un backbone ResNet-50 preentrenado de forma autosupervisada con VICReg (Variance-Invariance-Covariance Regularization) sobre ImageNet-1k. El backbone procede de los pesos publicados por Meta AI en el repositorio facebookresearch/vicreg (Bardes et al., 2022) y se mantiene congelado; sobre la salida global average-pooled de la última etapa (2048 dimensiones) se entrena una cabeza lineal de 1000 clases mediante linear probe. El empaquetado y el entrenamiento de la cabeza los realiza Niels Thiemann (usuario niels-c).

El modelo no está pensado como clasificador de producción, sino como artefacto de investigación en neurociencia computacional: se distribuye como plugin de Brain-Score, la plataforma que evalúa la similitud entre modelos de visión artificial y datos neuronales y conductuales del sistema visual de primates (áreas V1, V2, V4 e IT). Forma parte del proyecto neuro-jepas, que compara arquitecturas de tipo joint-embedding predictive (JEPA) y otros modelos autosupervisados por su parecido con el cerebro.

Con 25.557.032 parámetros totales (23.508.032 en el backbone y el resto en la cabeza lineal), un contexto de imagen fijo de 224 × 224 píxeles RGB y licencia MIT, el modelo es relevante por su bajo coste computacional y por ofrecer una línea base reproducible y bien documentada para experimentos de alineación cerebro-modelo. El repositorio ocupa 0,1 GB y los pesos se distribuyen en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-50 (backbone convolucional) con cabeza lineal de clasificación |
| Parametros totales | 25.557.032 (backbone 23.508.032 + cabeza lineal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 224 × 224 RGB |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32) |
| Idiomas soportados | no aplica (modelo de visión; etiquetas en inglés de ImageNet-1k) |
| Licencia | MIT (los pesos del backbone quedan también sujetos a la licencia de su repositorio de origen) |
| Formato de pesos | safetensors (`resnet50_vicreg_linhead.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar de torchvision, sin modificaciones estructurales. El backbone se entrenó de forma autosupervisada con VICReg sobre ImageNet-1k: VICReg combina un término de invariancia (error cuadrático medio entre embeddings de dos vistas aumentadas), un término de varianza (que evita el colapso de dimensiones) y un término de covarianza (que descorrelaciona las dimensiones del embedding). No se emplearon pares negativos ni stop-gradient, a diferencia de otras familias como SimCLR o BYOL.

Para este checkpoint concreto, el backbone se congela por completo, incluidas las estadísticas de batch normalization, y solo se entrena la cabeza lineal sobre la salida de 2048 dimensiones. El entrenamiento de la cabeza usa la partición de entrenamiento de ImageNet-1k (ILSVRC 2012; 1.281.167 imágenes, 1000 clases) con pérdida de entropía cruzada sin label smoothing, AdamW (betas 0,9 y 0,999, weight decay 0), learning rate pico de 1e-3 tras un warmup lineal de una época con decaimiento coseno hasta 1e-6, batch size de 1024, precisión mixta bf16, 10 épocas (12.510 pasos) y semilla 0. El preprocesado de entrenamiento aplica random resized crop a 224 × 224 (escala 0,3 a 1,0), flip horizontal aleatorio y normalización con media (0,485, 0,456, 0,406) y desviación (0,229, 0,224, 0,225). El código de entrenamiento está en el repositorio neuro-jepas.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k a partir de imágenes RGB de 224 × 224.
- Extracción de activaciones de capas intermedias del backbone para comparación con datos neuronales (V1, V2, V4, IT) en Brain-Score.
- Evaluación en benchmarks conductuales y neuronales de Brain-Score como plugin `resnet50_vicreg_linhead`.
- Representaciones autosupervisadas reutilizables como features congeladas para tareas de visión por transferencia (linear probing sobre otras tareas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión-lenguaje; es exclusivamente un modelo visual.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Investigación en neurociencia computacional: puntuar el modelo en los benchmarks neuronales y conductuales de Brain-Score para medir su similitud con el sistema visual de primates, usando el plugin del repositorio neuro-jepas-submissions.
- Estudio comparativo de arquitecturas autosupervisadas: emplear este checkpoint como línea base frente a modelos JEPA y otros autosupervisados dentro del proyecto neuro-jepas, con la ventaja de que el backbone está congelado y la evaluación es reproducible.
- Extracción de features para transferencia: usar las activaciones de 2048 dimensiones de la última etapa como entrada a clasificadores lineales en datasets pequeños, dado que el backbone autosupervisado generaliza razonablemente sin reentrenamiento.
- Control experimental con modelo no entrenado: comparar contra el checkpoint resnet50_untrained_linhead del mismo autor para aislar el efecto del preentrenamiento VICReg en las métricas de Brain-Score.
- Docencia y divulgación sobre self-supervised learning: ilustrar el flujo completo de un linear probe sobre un backbone congelado con un ejemplo mínimo de código y pesos de 0,1 GB.
- Experimentos de calibración y robustez: analizar el comportamiento de una cabeza lineal sobre features congeladas frente a un fine-tuning completo, como caso de estudio de las limitaciones del linear probing.
- Clasificación rápida de imágenes en entornos con pocos recursos: al tratarse de una ResNet-50, la inferencia cabe en CPU o en GPUs de gama baja, aunque con la advertencia de que la precisión es inferior a la de un modelo afinado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de accuracy en ImageNet-1k, ni resultados numéricos de Brain-Score, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 100 MB para los pesos (25,6 M de parámetros) más el espacio de activaciones, que depende del batch; con batch 1 el consumo total es inferior a 1 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas para evaluación a gran escala: A100, H100 o RTX 4090 si se procesan millones de imágenes; para uso puntual basta una GPU de gama media.
- Despliegue: el ejemplo oficial usa PyTorch y torchvision con carga directa desde safetensors vía huggingface_hub. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo. Para servir en producción se puede exportar a TorchScript u ONNX, aunque no está documentado por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50_vicreg_linhead (este) | 25,6 M | Imagen 224 × 224 | VICReg autosupervisado + linear probe | MIT | Hugging Face, 0 descargas |
| resnet50_untrained_linhead | no disponible (misma arquitectura) | Imagen 224 × 224 | Backbone sin entrenar + linear probe | no disponible | Hugging Face (mismo autor) |
| ResNet-50 supervisado de torchvision | 25,6 M | Imagen 224 × 224 | Supervisado en ImageNet-1k | BSD-3-Clause | torchvision |
| Backbone VICReg original (facebookresearch/vicreg) | 23,5 M (solo backbone) | Imagen 224 × 224 | VICReg autosupervisado | licencia del repositorio de origen | GitHub de Meta AI |

La comparación de rendimiento numérico entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Hereda los sesgos de ImageNet-1k: selección de clases, sesgo geográfico y demográfico de las fotografías y ruido en las etiquetas.
- Solo se entrenó la cabeza lineal; el backbone no se adaptó a la clasificación, por lo que la precisión es inferior a la de un modelo afinado.
- No apto para producción ni para aplicaciones de seguridad crítica: la cabeza es un linear probe sobre un backbone congelado y no se ajustó para robustez ni calibración.
- Fuera de alcance: imágenes alejadas de la distribución de ImageNet-1k (médicas, satelitales, sintéticas) y etiquetas fuera de las 1000 clases.
- No debe usarse para tomar decisiones sobre personas; las clases de ImageNet-1k no están diseñadas para describirlas.
- Discrepancia de preprocesado: el probe se evaluó con resize a 256 píxeles y center crop de 224, mientras que Brain-Score redimensiona la imagen completa a 224 × 224, lo que altera la relación de aspecto.
- Licencia: el modelo se publica bajo MIT, pero los pesos del backbone quedan también sujetos a la licencia de su repositorio de origen, lo que conviene verificar para uso comercial.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado; no hay evidencia de uso o validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niels-c/resnet50_vicreg_linhead
- Modelo de control sin entrenar: https://huggingface.co/niels-c/resnet50_untrained_linhead
- Repositorio del plugin de Brain-Score: https://github.com/niels-c/neuro-jepas-submissions
- Código de entrenamiento: https://github.com/niels-c/neuro-jepas
- Repositorio original de VICReg (Meta AI): https://github.com/facebookresearch/vicreg
- Paper de VICReg: https://arxiv.org/abs/2105.04906
- Brain-Score: https://www.brain-score.org/vision/
- Dataset ImageNet-1k: https://huggingface.co/datasets/ILSVRC/imagenet-1k
