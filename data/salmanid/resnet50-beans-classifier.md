# salmanid/resnet50-beans-classifier

## Resumen

resnet50-beans-classifier es un modelo de clasificación de imágenes obtenido mediante fine-tuning de microsoft/resnet-50, una red neuronal convolucional ResNet de 50 capas. Lo publica el usuario salmanid en Hugging Face bajo licencia Apache 2.0. El modelo está entrenado para clasificar imágenes de judías (beans), presumiblemente dentro de la tarea de diagnóstico de enfermedades foliares en cultivos de judía, aunque la model card no especifica el dataset utilizado.

El modelo parte de la arquitectura ResNet-50 original, con 23.567.299 parámetros totales (unos 23,6 millones), y se distribuye en formato safetensors con un tamaño de repositorio de 0,1 GB. Es un modelo exclusivamente de visión: no procesa texto ni mantiene contexto conversacional, por lo que su utilidad se limita a la inferencia de clasificación sobre imágenes.

Su relevancia es acotada: se trata de un fine-tuning de propósito específico, con métricas declaradas de accuracy de 0,9609 y loss de 0,1199 sobre el conjunto de evaluación, pero sin documentación sobre el dataset, las clases ni el procedimiento de evaluación. Resulta útil como ejemplo de transferencia de aprendizaje sobre ResNet-50 para tareas agrícolas, pero no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional residual, 50 capas) |
| Parametros totales | 23.567.299 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; al ser un modelo pequeño en safetensors, es convertible a FP16/INT8 mediante herramientas estándar) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es ResNet-50, una CNN con conexiones residuales organizada en bloques bottleneck, tal como se define en el modelo base microsoft/resnet-50. El fine-tuning se realizó con la librería Transformers 5.24.0 y PyTorch 2.14.1+cu130, con un learning rate de 0,0003, optimizador AdamW (betas 0,9 y 0,999, epsilon 1e-08), scheduler lineal con 20 pasos de warmup, batch size de 32 y 12 épocas. El entrenamiento consta de 396 pasos en total (33 pasos por época), lo que sugiere un conjunto de datos pequeño, de aproximadamente 1.000 imágenes de entrenamiento.

No se documenta la composición del dataset, el número de clases, ni si se aplicaron técnicas de aumento de datos. Tampoco se indica si hubo validación cruzada o una partición explícita de test. La model card es la generada automáticamente por el Trainer y contiene secciones sin completar ("More information needed").

## Capacidades

- Clasificación de imágenes de judías en categorías (el número y nombre de las clases no está documentado).
- Inferencia de imagen única mediante el pipeline image-classification de Transformers.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Diagnóstico de enfermedades foliares en cultivos de judía: el modelo puede clasificar imágenes de hojas y devolver la categoría correspondiente, útil en aplicaciones agrícolas de detección temprana.
- Clasificación por lotes en investigación agronómica: con 23,6 millones de parámetros y pesos safetensors, se puede ejecutar sobre grandes volúmenes de imágenes en CPU o GPU modesta para etiquetar datasets.
- Prototipado rápido de pipelines de visión: al ser un fine-tuning pequeño y con licencia Apache 2.0, sirve como base para experimentos de transferencia de aprendizaje en dominios similares.
- Integración en aplicaciones móviles o edge: el tamaño reducido (0,1 GB) permite desplegarlo en dispositivos con recursos limitados mediante exportación a ONNX.
- Filtrado y triaje de imágenes en sistemas de monitorización de cultivos: clasificación previa antes de enviar imágenes a un modelo mayor o a un experto humano.
- Docencia y demostración de fine-tuning: ejemplo reproducible de ajuste de ResNet-50 con hiperparámetros documentados para cursos de visión por computador.

## Benchmarks y rendimiento

La model card declara las siguientes métricas sobre el conjunto de evaluación, sin especificar el tamaño ni la composición de dicho conjunto. El model-index no incluye resultados adicionales.

| Metrica | Valor |
|---|---|
| Accuracy (evaluación final) | 0,9609 |
| Loss (evaluación final) | 0,1199 |
| Accuracy máxima durante el entrenamiento (época 12) | 0,9850 |
| Loss mínima durante el entrenamiento (época 12) | 0,0487 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (23,6 millones de parámetros, aproximadamente 94 MB de pesos); en FP16, unos 47 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU sin problema.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en dispositivos integrados.
- Opciones de despliegue: pipeline de Transformers, exportación a ONNX Runtime, TorchScript, o servicios de inferencia de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salmanid/resnet50-beans-classifier | 23,6 M | no aplica | accuracy 0,9609 (evaluación propia) | apache-2.0 | Hugging Face |
| microsoft/resnet-50 | 25,6 M | no aplica | ImageNet top-1 ~76 % (referencia del modelo base) | apache-2.0 | Hugging Face |
| ResNet-18 (variantes) | ~11,7 M | no aplica | menor precisión en ImageNet, más rápido | variable | Hugging Face |

La comparación con el modelo base no es directa, ya que este último está entrenado en ImageNet con 1.000 clases, mientras que el fine-tuning se orienta a un dominio específico de judías. No se dispone de datos de rendimiento de alternativas específicas para clasificación de judías en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, las clases ni el protocolo de evaluación; la accuracy de 0,9609 no es verificable de forma independiente.
- Riesgo de sobreajuste: con 12 épocas sobre un conjunto pequeño (33 pasos por época) y sin información sobre regularización o aumento de datos, la generalización a imágenes fuera de la distribución de entrenamiento es incierta.
- Sesgos desconocidos: al no documentarse la procedencia de las imágenes, pueden existir sesgos de iluminación, fondo, cámara o variedad de cultivo.
- No es un modelo de propósito general: solo clasifica imágenes y no admite texto, preguntas ni instrucciones.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes, y la model card es la autogenerada por el Trainer, lo que indica ausencia de revisión y mantenimiento.
- No se especifican limitaciones de idioma porque el modelo no procesa lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salmanid/resnet50-beans-classifier
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Paper original de ResNet (Deep Residual Learning for Image Recognition): https://arxiv.org/abs/1512.03385
