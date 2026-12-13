# santimda/vehicle-image-classifier

## Resumen

El modelo `santimda/vehicle-image-classifier` es un clasificador de imágenes de vehículos desarrollado por el usuario santimda y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ResNet18 preentrenado y ajustado mediante transfer learning con la librería fastai sobre un dataset propio de imágenes de bicicletas, motocicletas y coches. El objetivo es resolver una tarea de clasificación de tres clases dentro del dominio del transporte urbano.

El modelo no es un modelo de lenguaje ni un modelo fundacional: es un clasificador visual ligero, entrenado para una tarea acotada y con un conjunto de datos personalizado. Su relevancia es práctica para prototipos de visión artificial de bajo coste computacional, donde un ResNet18 permite inferencia en CPU o en GPUs de gama baja con requisitos de memoria muy reducidos.

La información publicada por el autor es escasa: no se detallan volúmenes de datos, hiperparámetros de entrenamiento, métricas cuantitativas más allá de una matriz de confusión con "precisión perfecta" en una muestra de test, ni resultados de benchmarks estándar. El repositorio tiene un tamaño declarado de 0.0 GB y el artefacto principal es un archivo `model.pkl` propio de fastai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (CNN residual) |
| Parametros totales | aproximadamente 11,7 millones (ResNet18 estándar; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés: bicycles, motorcycles, cars) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pkl` (formato de exportación de fastai; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es ResNet18, una red neuronal convolucional residual con 18 capas y conexiones skip, ampliamente utilizada como línea base en clasificación de imágenes. El modelo parte de pesos preentrenados (presumiblemente en ImageNet, aunque no se explicita en la model card) y se ajusta mediante transfer learning con la librería fastai sobre un dataset personalizado de vehículos con tres clases: bicicletas, motocicletas y coches.

El autor documenta el flujo completo en un cuaderno de Kaggle que incluye recolección de datos, limpieza con `ImageClassifierCleaner`, entrenamiento y evaluación. No se especifican el número de imágenes de entrenamiento, la resolución de entrada, el número de épocas, la tasa de aprendizaje ni si se aplicaron técnicas de aumento de datos. Tampoco se indica si hubo validación cruzada o una partición formal de test más allá de la muestra evaluada. No se menciona RLHF, DPO ni ninguna innovación técnica adicional: es un ajuste supervisado convencional de un clasificador CNN.

## Capacidades

- Clasificación de imágenes en tres categorías de vehículos: bicicletas, motocicletas y coches.
- Inferencia sobre imágenes individuales mediante `learn.predict()` de fastai, devolviendo clase predicha, índice y vector de probabilidades.
- Ajuste fino sobre un dominio visual concreto mediante transfer learning, lo que permite reentrenamiento relativamente rápido con pocos datos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni otras modalidades.

## Casos de uso

- Prototipado rápido de clasificación de vehículos: cargar `model.pkl` con fastai y clasificar imágenes de tráfico urbano para validar un pipeline de visión antes de invertir en un modelo mayor; el ResNet18 permite iterar en minutos sobre CPU.
- Etiquetado asistido en proyectos de anotación: usar las predicciones del modelo como preetiquetas para imágenes de bicicletas, motos y coches, reduciendo el esfuerzo manual en la construcción de datasets de mayor tamaño.
- Filtrado en aplicaciones de galería o archivo fotográfico: separar automáticamente imágenes por tipo de vehículo en un repositorio multimedia, aprovechando el bajo coste de inferencia de un ResNet18.
- Educación y demostraciones de transfer learning: servir como ejemplo didáctico completo (recolección, limpieza, entrenamiento y evaluación) para cursos de visión artificial con fastai, dado que el autor publica el cuaderno de Kaggle.
- Análisis de aforo en imágenes estáticas: contar o clasificar vehículos en capturas de cámaras de tráfico para estudios preliminares de movilidad, siempre que la escena se parezca al dominio de entrenamiento.
- Despliegue en dispositivos de borde: integrar el modelo en una Raspberry Pi o en una CPU modesta para clasificación en tiempo casi real de imágenes de vehículos, gracias al reducido número de parámetros y a la ausencia de requisitos de GPU.
- Base para fine-tuning específico: partir de este clasificador y reajustarlo con un dataset propio de otra ciudad o de otras categorías de vehículos, aprovechando que la licencia Apache 2.0 permite uso comercial y modificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona una "precisión perfecta (sin errores de clasificación)" sobre una muestra de test no cuantificada, ilustrada con una matriz de confusión. No se proporcionan valores de exactitud, precisión, recall, F1, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para un ResNet18 (aproximadamente 45 MB de pesos más activaciones de una imagen); en la práctica, cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Si se usa GPU, cualquier NVIDIA GTX 1050 o superior, RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para esta tarea.
- Cabe en cualquier GPU de consumo e incluso en CPU y en dispositivos de borde tipo Raspberry Pi 4/5.
- Opciones de despliegue: fastai/PyTorch con `load_learner`; exportación a TorchScript u ONNX posible, aunque no documentada por el autor; no hay soporte nativo para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por la arquitectura, se espera latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| santimda/vehicle-image-classifier | ResNet18 (fastai) | ~11,7 M | Clasificación de 3 clases de vehículos | Apache 2.0 | Hugging Face (`model.pkl`) |
| ResNet18 preentrenado en ImageNet (torchvision) | ResNet18 | ~11,7 M | Clasificación de 1000 clases genéricas | BSD-3-Clause | torchvision / PyTorch Hub |
| MobileNetV3-Small (torchvision) | CNN con bloques invertidos | ~2,5 M | Clasificación de 1000 clases genéricas | BSD-3-Clause | torchvision / PyTorch Hub |
| EfficientNet-B0 (torchvision) | CNN con compound scaling | ~5,3 M | Clasificación de 1000 clases genéricas | BSD-3-Clause | torchvision / PyTorch Hub |

La comparación es aproximada: los modelos de torchvision son clasificadores genéricos de ImageNet, no especializados en vehículos, y no se dispone de métricas del modelo de santimda para comparar rendimiento de forma rigurosa. La ventaja del modelo publicado es su especialización en tres clases de vehículos y su licencia permisiva; su desventaja es la falta de documentación cuantitativa y de formatos de pesos estándar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con un dataset personalizado no descrito, es probable que el modelo esté sesgado hacia las condiciones visuales, geográficas y de iluminación de las imágenes de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea fuera de distribución; la afirmación de "precisión perfecta" se basa en una muestra de test no cuantificada y no debe extrapolarse a producción.
- Limitaciones de contexto o idioma: el modelo solo distingue tres clases (bicicletas, motocicletas y coches); cualquier otro tipo de vehículo (camiones, autobuses, patinetes) o imagen sin vehículo se forzará a una de esas tres clases.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- Caveats para producción: el formato `model.pkl` de fastai requiere la versión adecuada de fastai y PyTorch, lo que complica el despliegue en entornos sin Python o con versiones incompatibles; no hay pesos en safetensors ni ONNX publicados; el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso comunitario ni de robustez validada externamente; la fecha de creación declarada (2026) es futura respecto a la información habitual, lo que sugiere posibles inconsistencias en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/santimda/vehicle-image-classifier
- Cuaderno de Kaggle con el flujo completo: https://www.kaggle.com/code/santiagodp1990/vehicle-image-classifier/notebook
- Librería fastai: https://docs.fast.ai/
- Repositorio de PyTorch: https://github.com/pytorch/pytorch
- Repositorio de torchvision (ResNet18 de referencia): https://github.com/pytorch/vision
