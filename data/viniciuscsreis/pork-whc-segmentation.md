# ViniciusCsReis/pork-whc-segmentation

## Resumen

`pork-whc-segmentation` es un conjunto de nueve checkpoints de segmentación de imágenes basados en una U-Net residual, desarrollados por ViniciusCsReis para estimar la capacidad de retención de agua (WHC, water-holding capacity) en muestras de carne de cerdo fotografiadas sobre papel de filtro. El modelo segmenta dos regiones: la carne comprimida (mancha interna) y el líquido exudado que la rodea (mancha externa), y a partir de esas áreas calcula un índice WHC = píxeles de carne / (píxeles de carne + píxeles de líquido).

Es un modelo de nicho orientado a ciencia de la carne, no un modelo de lenguaje: se entrenó desde cero con 527 fotografías del dataset UFU pork WHC, con resoluciones de entrada de 64×64, 128×128 y 256×256. Su relevancia es metodológica: demuestra que una U-Net pequeña entrenada con pocos datos y sin aumento puede alcanzar IoU de validación superiores al 97% en la tarea de segmentación multiclase a 256×256, con un error absoluto medio de WHC de 0,86 puntos porcentuales frente a la medición de referencia.

El checkpoint recomendado para empezar es `multiclass-256.safetensors`, que predice las tres clases (fondo, líquido, carne) en una sola pasada. El repositorio incluye scripts de inferencia (`model.py`, `predict.py`, `inference.py`) y un `summary.csv` con todos los experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net residual (PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 64×64, 128×128 o 256×256) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de segmentación de imágenes) |
| Licencia | no disponible |
| Formato de pesos | safetensors (state dict de PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net residual definida en `model.py`, con variantes para entrada de 64, 128 y 256 píxeles y para salida binaria (1 canal con sigmoid) o multiclase (3 canales con softmax: fondo=0, líquido=1, carne=2). El preprocesado de inferencia es OpenCV en orden BGR, redimensionado cuadrado lineal, tensor float32 en formato NCHW y factor de escala 1/255; la salida se restaura al tamaño original con interpolación de vecino más cercano y los píxeles no asignados reciben la etiqueta 3.

El entrenamiento se realizó desde cero sobre 527 fotos del dataset UFU pork WHC, durante 30 épocas, con lotes de 8/8/4 para 64/128/256, tasa de aprendizaje 0,001 y sin aumento de datos. Los modelos binarios usan Adam con entropía cruzada binaria; los multiclase usan RMSprop con entropía cruzada categórica, replicando la implementación histórica en TensorFlow. Las últimas 132 imágenes en orden lexicográfico de nombre de fichero se usaron para seleccionar la época de menor pérdida de validación y constituyen también el conjunto de evaluación reportado. Los checkpoints publicados son reproducciones con semilla 42 de la ejecución `3d567ef4b088`.

## Capacidades

- Segmentación de imágenes en dos regiones (carne comprimida y líquido exudado) mediante checkpoints binarios independientes.
- Segmentación multiclase en una sola pasada (fondo, líquido, carne) con los checkpoints `multiclass-*`.
- Estimación de WHC a partir de las áreas segmentadas, calculada como píxeles de carne / (píxeles de carne + píxeles de líquido) en las dimensiones originales de la foto.
- Manejo de fotografías con varios improntas en la misma imagen: produce un único ratio ponderado por área.
- Exclusión automática de fondo y de píxeles donde ningún canal supera 0,5.
- Salida en tres formatos: PNG de etiquetas, superposición en color y fichero JSON con el resultado.
- Ejecución local en CPU o en Modal (CPU) mediante `inference.py`.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni otros idiomas; es exclusivamente un modelo de visión para una tarea concreta.

## Casos de uso

- Control de calidad en matadero o laboratorio cárnico: el modelo segmenta la mancha de carne y el halo de líquido sobre papel de filtro y devuelve un ratio WHC por muestra, sustituyendo la medición manual de áreas con IoU multiclase del 97,94% a 256×256.
- Clasificación rápida de muestras en I+D de productos cárnicos: procesar lotes de fotografías con `predict.py` para obtener un JSON por imagen y comparar la WHC entre formulaciones o condiciones de almacenamiento.
- Digitalización de experimentos históricos: el repositorio reproduce la implementación original en TensorFlow, lo que permite reanálisis de conjuntos de fotos ya capturados sin volver a medir muestras.
- Automatización de pipelines de fenotipado: integrar `model.py` en un script que recorra un directorio de imágenes, genere las máscaras y agregue los ratios WHC en un CSV para análisis estadístico posterior.
- Validación cruzada con técnicas de laboratorio: usar la estimación de imagen como cribado previo antes de aplicar métodos destructivos de medición de agua, reduciendo el número de muestras que requieren análisis completo.
- Docencia y reproducción científica: el código de inferencia y el `summary.csv` con todos los experimentos permiten reproducir la comparativa entre resoluciones (64, 128, 256) y entre modelos binarios y multiclase.
- Despliegue en infraestructura sin GPU: los scripts admiten ejecución en CPU local o en Modal CPU, adecuado para laboratorios que no disponen de aceleradores.

## Benchmarks y rendimiento

IoU de validación a la resolución de entrada de la red (datos de la model card):

| Tarea | 64×64 | 128×128 | 256×256 |
|---|---:|---:|---:|
| Líquido externo | 90,49% | 93,47% | 95,30% |
| Carne interna | 93,37% | 96,06% | 97,06% |
| Multiclase | 95,71% | 97,05% | 97,94% |

El checkpoint multiclase de 256×256 (época 22) alcanzó un 97,81% de IoU a resolución original y un error absoluto medio de WHC de 0,86 puntos porcentuales. La métrica histórica calcula el IoU medio de dos clases sobre las entradas de canal umbralizadas por imagen y luego promedia entre imágenes. No se han publicado resultados de benchmarks en la información disponible más allá de estas cifras de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del repositorio (0,0 GB) y la arquitectura U-Net a 256×256, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente. El repositorio contempla explícitamente ejecución en CPU (local o Modal CPU).
- Cabe en GPU consumer: sí, previsiblemente en cualquier tarjeta con unos pocos GB de VRAM; no se aportan cifras exactas.
- Opciones de despliegue: scripts propios de PyTorch (`predict.py`, `inference.py`), ejecución en Modal CPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia interna del propio repositorio, la comparativa relevante es entre sus nueve checkpoints: los binarios (`internal-*`, `external-*`) frente a los multiclase (`multiclass-*`) y las tres resoluciones (64, 128, 256), con las cifras de IoU de la tabla anterior. Frente a alternativas externas de segmentación de imágenes (por ejemplo, U-Net estándar o arquitecturas tipo SAM), no hay datos comparativos publicados en la model card.

## Limitaciones y advertencias

- El rendimiento en configuraciones de adquisición no relacionadas o en otros tipos de carne es desconocido.
- La estimación es un índice basado en imagen, no una medición directa del contenido de agua; debe interpretarse como aproximación de investigación.
- El conjunto de evaluación son las últimas 132 imágenes en orden lexicográfico, que también se usaron para seleccionar la época; no hay un conjunto de test independiente documentado.
- Entrenamiento sin aumento de datos y con solo 527 fotografías: riesgo de sobreajuste a las condiciones de captura del dataset UFU.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- El script asigna la etiqueta 3 a píxeles no asignados y restaura dimensiones con vecino más cercano; conviene inspeccionar la superposición antes de interpretar el ratio.
- En fotos con varias improntas se produce un único ratio ponderado por área, lo que puede ocultar diferencias entre muestras individuales.
- No hay información sobre sesgos, idiomas ni robustez frente a variaciones de iluminación, fondo o tipo de papel de filtro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViniciusCsReis/pork-whc-segmentation
- Dataset: https://huggingface.co/datasets/ViniciusCsReis/pork-whc-segmentation
- Artículo: Reis, Ferreira, Durval, Antunes y Backes (2023), "Measuring water holding capacity in pork meat images using deep learning", Meat Science 200, 109159: https://doi.org/10.1016/j.meatsci.2023.109159
- Tesis: Vinicius Clemente de Sousa Reis (2021), Universidade Federal de Uberlândia: https://repositorio.ufu.br/handle/123456789/32522
