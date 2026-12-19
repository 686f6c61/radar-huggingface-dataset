# santimda/vehicle-image-classifier

## Resumen

El modelo `santimda/vehicle-image-classifier` es un clasificador de imágenes de vehículos desarrollado por el usuario santimda y publicado en Hugging Face. Se trata de un ResNet18 fine-tuned mediante la librería `fastai` (sobre PyTorch) para clasificar imágenes en tres categorías: bicicletas, motocicletas y coches. El problema que resuelve es la clasificación automática de categorías vehiculares en imágenes, una tarea acotada pero útil como componente en pipelines de visión por computador.

El modelo se entrenó con un dataset propio y equilibrado de 600 imágenes obtenidas mediante búsqueda de imágenes con DuckDuckGo (DDGS) y curación manual. El autor reporta un 96 % de precisión sobre un conjunto de test reservado. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que constituye un ejemplo reproducible de transfer learning con `fastai` (todo el flujo está documentado en un notebook de Kaggle), útil como punto de partida para tareas de clasificación de imagen con datasets pequeños. No es un modelo de lenguaje ni un modelo fundacional: es un clasificador de imagen especializado y de alcance limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (red neuronal convolucional) |
| Parametros totales | no disponible (ResNet18 estándar, aproximadamente 11,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pkl` (serialización de `fastai`/PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es ResNet18, una red neuronal convolucional con conexiones residuales de 18 capas, ampliamente utilizada como backbone ligero para clasificación de imagen. Sobre ella se aplicó transfer learning con la librería `fastai`: se parte de pesos preentrenados y se fine-tunea la cabeza de clasificación (y el resto de la red) para las tres clases objetivo.

El dataset de entrenamiento consta de 600 imágenes balanceadas entre las tres categorías (bicicletas, motocicletas y coches), recopiladas con DuckDuckGo Image Search y curadas manualmente. El flujo incluyó limpieza con `ImageClassifierCleaner`, entrenamiento y evaluación, documentado en un notebook de Kaggle. No se dispone de información sobre hiperparámetros concretos, número de épocas, resolución de entrada, aumentos de datos ni si se aplicó algún tipo de regularización específica. Tampoco se indica si se realizó validación cruzada o una única partición train/test.

## Capacidades

- Clasificación de imágenes en tres clases: bicicleta, motocicleta y coche.
- Salida de probabilidades por clase mediante `learn.predict()`, lo que permite aplicar umbrales de confianza.
- Inferencia sobre imágenes individuales en Python con `fastai` instalado.
- Demo interactiva en Hugging Face Spaces.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de pensamiento ni de otras capacidades especiales.

## Casos de uso

- Clasificación de flotas y aparcamientos: el modelo puede etiquetar automáticamente imágenes de vehículos en un sistema de gestión de aparcamientos para distinguir entre coches, motos y bicicletas, lo que permite segmentar plazas o generar estadísticas de ocupación por tipo de vehículo.
- Moderación de contenido en marketplaces: en una plataforma de compraventa de vehículos, el clasificador puede validar que la categoría declarada por el usuario coincide con la imagen subida (por ejemplo, detectar una bicicleta publicada en la categoría de coches).
- Etiquetado previo en datasets de visión: como primer paso de un pipeline de anotación, el modelo puede preasignar etiquetas a imágenes nuevas para reducir el trabajo manual de revisión, aprovechando su salida de probabilidades para marcar casos dudosos.
- Filtrado en búsquedas de imagen: en un motor de búsqueda interno o archivo multimedia, el modelo puede filtrar resultados por tipo de vehículo antes de aplicar búsquedas más finas o modelos más pesados.
- Componente en sistemas de vigilancia o tráfico: integrado en un pipeline que recorta regiones de interés detectadas por un detector de objetos, el clasificador puede etiquetar el tipo de vehículo en cada recorte para análisis de tráfico o conteo por categoría.
- Educación y prototipado: por su tamaño reducido y su flujo reproducible en `fastai`, es adecuado como ejemplo docente de transfer learning y como base para prototipos rápidos de clasificación de imagen con datasets pequeños.
- Clasificación en dispositivos con recursos limitados: al tratarse de ResNet18 y ocupar 0,1 GB el repositorio, puede desplegarse en entornos con poca memoria o en el borde, siempre que se convierta a un formato de inferencia adecuado.

## Benchmarks y rendimiento

El autor reporta un 96 % de precisión sobre un conjunto de test reservado. No se han publicado resultados de benchmarks estandarizados (como ImageNet, CIFAR u otros) en la información disponible. La matriz de confusión se muestra en la model card, pero no se proporcionan cifras numéricas desglosadas por clase en el texto disponible.

| Metrica | Valor |
|---|---|
| Precision en test (reportada por el autor) | 96 % |
| Benchmarks estandarizados | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; ResNet18 en precisión completa requiere del orden de cientos de MB, y el archivo `model.pkl` del repositorio ocupa aproximadamente 0,1 GB en total.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); también funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: carga directa con `fastai` (`load_learner('model.pkl')`) en Python; exportación a TorchScript o ONNX para servir con TorchServe, ONNX Runtime o similar; demo en Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para ResNet18 en GPU consumer se espera latencia de milisegundos por imagen, pero no hay mediciones publicadas en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| santimda/vehicle-image-classifier | ResNet18 (~11,7 M) | no aplica | 96 % en test propio (3 clases) | Apache 2.0 | Hugging Face, `model.pkl` |
| ResNet18 preentrenado en ImageNet (torchvision) | ~11,7 M | no aplica | ~69,8 % top-1 en ImageNet | BSD-3-Clause | torchvision |
| MobileNetV3 (torchvision) | ~5,4 M (large) | no aplica | ~75,3 % top-1 en ImageNet | BSD-3-Clause | torchvision |
| EfficientNet-B0 (torchvision) | ~5,3 M | no aplica | ~77,7 % top-1 en ImageNet | BSD-3-Clause | torchvision |

La comparación con backbones genéricos preentrenados en ImageNet no es directa: el modelo de santimda está especializado en tres clases de vehículos y su 96 % corresponde a su propio conjunto de test, no a un benchmark público. Frente a los backbones genéricos, ofrece una tarea concreta ya resuelta pero con menor generalidad; frente a un clasificador entrenado desde cero, aprovecha el transfer learning de ResNet18.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset de entrenamiento procede de búsquedas de imágenes en DuckDuckGo y curación manual, por lo que puede reflejar sesgos de las consultas y de la selección manual; no se documenta la distribución demográfica, geográfica ni de condiciones de iluminación.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificación errónea en imágenes ambiguas, de baja resolución, con oclusiones o con vehículos atípicos; la salida de probabilidades permite mitigarlo con umbrales.
- Limitaciones de contexto o idioma: no aplica como modelo de lenguaje; el alcance se limita a las tres clases definidas (bicicleta, motocicleta, coche) y cualquier otra categoría (camiones, autobuses, etc.) se forzará a una de las tres.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; conviene conservar el aviso de licencia.
- Caveats para producción: el conjunto de test es pequeño y no se documenta su tamaño ni el protocolo de partición; el 96 % reportado debe interpretarse con cautela. El formato `model.pkl` depende de la versión de `fastai`/PyTorch, lo que puede complicar la portabilidad. No se documentan hiperparámetros, resolución de entrada ni aumentos, lo que dificulta reproducir el entrenamiento. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/santimda/vehicle-image-classifier
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/santimda/vehicle-image-classifier-demo
- Notebook de Kaggle: https://www.kaggle.com/code/santiagodp1990/vehicle-image-classifier/notebook
