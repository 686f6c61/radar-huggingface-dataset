# yunussgultekiin/lung-ct-subtyping

## Resumen

El modelo `lung-ct-subtyping`, publicado por el usuario `yunussgultekiin` en Hugging Face, es un clasificador de imágenes basado en EfficientNet-B0 afinado para distinguir cuatro categorías en imágenes de TC pulmonar: `adenocarcinoma`, `large.cell.carcinoma`, `normal` y `squamous.cell.carcinoma`. Se apoya en el conjunto de datos público `Kabil007/LungCancer4Types` (licencia Apache-2.0) y se distribuye bajo licencia MIT.

Su principal aporte no es arquitectónico, sino metodológico: el autor audita el dataset original con hashing exacto (MD5) y perceptual (pHash) y detecta duplicación masiva en la clase `normal` (4,39x) y fugas entre particiones (el 85 % de las imágenes `normal` del test original son duplicados del train/valid). A partir de ahí reconstruye particiones sin fuga: 824 imágenes únicas, un test fijo de 165 imágenes y una validación cruzada agrupada en 5 folds sobre las 659 restantes.

Es relevante como ejemplo de buenas prácticas en clasificación médica de baja escala: fine-tuning en dos fases con learning rates discriminativos y una única evaluación sobre el conjunto de test reservado, con 0,9333 de accuracy y 0,8863 de macro F1. El propio autor lo etiqueta como uso exclusivamente investigador y no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (torchvision), cabeza `Dropout -> Linear(num_classes)` |
| Parametros totales | no disponible (EfficientNet-B0 estandar, en torno a 5,3 M, dato no publicado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio con `library_name: pytorch`; tamano del repo 0,0 GB) |

## Arquitectura y entrenamiento

Backbone `torchvision.models.efficientnet_b0` preentrenado en ImageNet, con la cabeza clasificadora sustituida por `Dropout -> Linear(num_classes)`. La entrada es de 224x224 píxeles en RGB normalizados con la media y desviación estándar estándar de ImageNet. El entrenamiento se hace en dos fases: primero se congela el backbone y solo se entrena la cabeza clasificadora; después se descongela toda la red con learning rates discriminativos (menor para el backbone, mayor para la cabeza), siguiendo la receta de transfer learning popularizada por ULMFiT y fastai. El scheduler por defecto es warmup con decaimiento coseno, con `ReduceLROnPlateau` y learning rate constante como alternativas.

La aumentación de datos se aplica solo en entrenamiento y es deliberadamente suave por tratarse de TC médicas: flip horizontal aleatorio, rotación de ±10°, afinidad aleatoria con traslación y escala (±5 % / 90-110 %) y jitter de brillo y contraste de ±15 %. Se evitan el flip vertical y técnicas como cutout o erasing que podrían ocultar regiones diagnósticas.

El pipeline completo (`run.sh`) ejecuta `model-info -> audit-data -> make-splits -> cv -> final-train -> evaluate`. La auditoría del dataset reduce las 1000 imágenes originales a 824 únicas y excluye un par de copias byte-idénticas con etiquetas mutuamente excluyentes (`large.cell.carcinoma` y `squamous.cell.carcinoma`), probable error de etiquetado. La validación cruzada se agrupa por identificador de clúster de duplicados al no existir identificadores de paciente o estudio en el dataset.

## Capacidades

- Clasificación de imágenes de TC pulmonar en cuatro clases: `adenocarcinoma`, `large.cell.carcinoma`, `normal` y `squamous.cell.carcinoma`.
- Clasificación de imagen única (pipeline `image-classification`), sin generación de texto.
- Inferencia directa con PyTorch (entrada 224x224 RGB).
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso ni modo thinking.
- Sin capacidades multimodales más allá de la visión monocanal descrita (imagen de entrada, etiqueta de salida).
- Sin capacidades multilingües aplicables (no procesa texto).

## Casos de uso

- **Investigación sobre clasificación histológica de cáncer de pulmón**: el modelo sirve como línea base reproducible para comparar técnicas de transfer learning en un dataset pequeño (824 imágenes únicas) con particiones libres de fuga.
- **Estudio de metodología de auditoría de datasets médicos**: el repositorio documenta el flujo de deduplicación y agrupación por clúster, reutilizable como plantilla para auditar otros datasets con imágenes duplicadas o etiquetas inconsistentes.
- **Prototipado de herramientas de curaduría de imagen médica**: puede usarse en entornos de laboratorio para preclasificar imágenes de archivo antes de revisión humana, siempre con supervisión de un radiólogo o patólogo.
- **Educación y demostración en cursos de machine learning médico**: el pipeline de una sola orden (`run.sh`) permite ilustrar el ciclo completo desde la auditoría de datos hasta la evaluación final en test reservado.
- **Prueba de conceptos de transfer learning con EfficientNet**: el script de entrenamiento en dos fases con learning rates discriminativos sirve como referencia para modelos de visión con datasets de cientos de imágenes.
- **Generación de baselines en competiciones o benchmarks internos**: el resultado de 0,9333 accuracy y 0,8863 macro F1 sobre un test fijo de 165 imágenes da una referencia concreta para comparar otros enfoques.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son sobre el conjunto de test reservado:

| Conjunto | Metrica | Valor |
|---|---|---|
| Test reservado (165 imagenes) | Accuracy | 0,9333 |
| Test reservado (165 imagenes) | Macro F1 | 0,8863 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- No se han publicado requisitos de hardware en la informacion disponible.
- Por el tamaño de EfficientNet-B0 (entorno a 5,3 millones de parámetros, dato no confirmado en la model card) y la entrada de 224x224, la inferencia es viable en GPU de consumo; no se especifica un modelo concreto.
- El repo ocupa 0,0 GB según Hugging Face, aunque los pesos no están incluidos en el repositorio.
- Opciones de despliegue: inferencia en PyTorch (indicado en la model card como `library_name: pytorch`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no menciona modelos comparables de la misma categoria.

## Limitaciones y advertencias

- **Uso exclusivamente investigador**: el autor declara que no es un dispositivo médico, no está destinado a uso clínico, diagnóstico ni decisiones asistenciales, y no ha sido validado para ello. Las predicciones nunca deben usarse para decisiones médicas reales sin revisión de un patólogo o radiólogo cualificado.
- **Fuga y duplicación en el dataset original**: el test original no es un holdout limpio (el 85 % de las imágenes `normal` del test son duplicados del train/valid), por lo que los resultados sobre particiones no auditadas no serían fiables.
- **Sin agrupación a nivel de paciente**: no existen identificadores de paciente o estudio; la agrupación por clúster de duplicados es una aproximación, lo que puede sobreestimar el rendimiento generalizable en casos con múltiples cortes del mismo paciente.
- **Dataset pequeño**: 824 imágenes únicas, lo que limita la robustez del modelo ante variaciones de adquisición, equipo o población.
- **Un error de etiquetado detectado**: un par de imágenes idénticas aparece bajo dos etiquetas mutuamente excluyentes; el autor excluye ambas, sin poder determinar cuál era la correcta.
- **Riesgo de alucinación**: no aplicable en sentido textual; sí existe riesgo de predicciones erróneas con alta confianza por el desequilibrio y la duplicación original del dataset.
- **Licencia MIT**: permisiva para uso comercial, pero las restricciones de uso clínico son responsabilidad del usuario y el autor explícitamente las excluye.
- **Sin datos de cuantización ni de rendimiento en producción**: no hay evidencia de latencia, throughput ni tamaño en memoria para despliegue.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/yunussgultekiin/lung-ct-subtyping)
- [Licencia MIT en el repositorio](https://huggingface.co/yunussgultekiin/lung-ct-subtyping/blob/main/LICENSE)
- [Notebook de analisis exploratorio de datos](https://huggingface.co/yunussgultekiin/lung-ct-subtyping/blob/main/exploratory_data_analysis.ipynb)
- [Dataset Kabil007/LungCancer4Types](https://huggingface.co/datasets/Kabil007/LungCancer4Types)
