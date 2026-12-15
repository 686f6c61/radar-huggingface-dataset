# SiamFS/breast-ultrasound-segmentation

## Resumen

`SiamFS/breast-ultrasound-segmentation` es un modelo de segmentación de imágenes médicas desarrollado por el usuario SiamFS, consistente en una U-Net multitarea de 31,7 millones de parámetros entrenada para detectar y clasificar tumores en ecografías mamarias en escala de grises de 256×256 píxeles. El modelo realiza dos tareas simultáneas: segmenta la lesión (tumor) a nivel de píxel y clasifica la imagen completa en una de tres categorías (normal, benigno o maligno).

El modelo se entrenó sobre el dataset público BUSI (467 imágenes) y se evaluó en un conjunto de test de 104 imágenes del mismo dataset, con separación estricta para evitar fugas de datos entre train y test. Los resultados publicados incluyen un Dice de lesión de 0,774, un IoU de 0,670, una accuracy de clasificación de 0,837 y un AUC de 0,954 para la clase maligna.

Es relevante como ejemplo de modelo multitarea aplicado a imagen médica con arquitectura U-Net clásica y pesos en PyTorch, pero el propio autor lo etiqueta explícitamente como modelo de investigación y no como dispositivo médico. No debe usarse para diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net multitarea (segmentación + clasificación) |
| Parametros totales | 31,7 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 256×256 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (librería `pytorch`, repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es una U-Net multitarea con 31,7 millones de parámetros que opera sobre ecografías mamarias en escala de grises de 256×256 píxeles. La U-Net combina un encoder de contracción con un decoder de expansión y conexiones skip, y en este caso añade una cabeza de clasificación de imagen completa junto a la cabeza de segmentación de píxeles. El pipeline declarado en Hugging Face es `image-segmentation`.

El entrenamiento se realizó sobre el dataset BUSI (Al-Dhabyani et al., *Data in Brief* 28:104863, 2020), con 467 imágenes. El autor indica que se evitó que copias del mismo escaneo aparecieran simultáneamente en train y test, lo que reduce el riesgo de fuga de datos. No se proporcionan en la información disponible detalles sobre número de épocas, función de pérdida, aumentos de datos, optimizador ni si hubo ajuste fino posterior. Tampoco se indica si se aplicó algún tipo de regularización o validación cruzada.

## Capacidades

- Segmentación de lesiones (tumores) en ecografías mamarias en escala de grises de 256×256 píxeles, con salida a nivel de píxel.
- Clasificación de la imagen completa en tres clases: normal, benigno y maligno.
- Ejecución multitarea en una sola pasada (segmentación y clasificación simultáneas).
- Inferencia en PyTorch mediante el script `run.py predict --images my_scan.png` del repositorio GitHub del autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión).
- No soporta visión general: solo ecografía mamaria.

## Casos de uso

- Investigación en segmentación médica: el modelo sirve como línea base reproducible para comparar arquitecturas U-Net multitarea sobre el dataset BUSI, con métricas publicadas (Dice 0,774, IoU 0,670) y separación train/test documentada.
- Prototipado de pipelines de análisis de ecografías mamarias: puede integrarse en un flujo de preprocesado que reciba imágenes de 256×256 en escala de grises y devuelva máscara de lesión y etiqueta de clase para experimentación académica.
- Docencia y formación en imagen médica: útil para ilustrar cómo una U-Net multitarea combina segmentación y clasificación en un único modelo de 31,7 M de parámetros.
- Evaluación de generalización entre dominios: el autor reporta que en el dataset BUS-BRA el modelo mantiene la detección de tumores (Dice 0,73) pero degrada la separación benigno/maligno (AUC 0,70), lo que lo hace útil para estudiar robustez entre equipos de ecografía.
- Generación de máscaras anotadas asistidas: en un contexto de investigación, las segmentaciones pueden usarse como propuestas iniciales que un experto revisa y corrige, nunca como diagnóstico automático.
- Integración en cuadernos de experimentación: al estar en PyTorch y con un repo de 0,1 GB, es ligero para ejecutarse en GPU de consumo en tareas de validación y análisis de métricas.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test de 104 imágenes del dataset BUSI:

| Metrica | Test set |
|---|---|
| Lesion Dice | 0,774 |
| Lesion IoU | 0,670 |
| Accuracy | 0,837 |
| Macro F1 | 0,826 |
| Malignant recall | 0,893 |
| Malignant AUC | 0,954 |

El autor reporta además que en el dataset externo BUS-BRA el modelo obtiene Dice 0,73 en detección de tumores y AUC 0,70 en la separación benigno/maligno. No se han publicado en la información disponible resultados comparativos con otros modelos en formato de tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 31,7 M de parámetros en precisión completa (FP32) los pesos ocupan aproximadamente 127 MB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo es lo bastante pequeño para ejecutarse en RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: el autor distribuye un script de inferencia en PyTorch (`python run.py predict --images my_scan.png`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado en la información disponible datos de modelos comparables de segmentación de ecografía mamaria (por ejemplo, otras U-Net o arquitecturas tipo nnU-Net sobre BUSI) con métricas y licencias verificables. Por tanto, la comparativa cuantitativa se considera no disponible.

## Limitaciones y advertencias

- El propio autor declara que es un modelo de investigación y no un dispositivo médico; puede pasar por alto un tumor maligno y no debe usarse para diagnóstico.
- Entrenado con un único dataset pequeño (467 imágenes de BUSI), lo que limita su generalización.
- En el dataset externo BUS-BRA mantiene la detección de tumores (Dice 0,73) pero empeora notablemente la clasificación benigno/maligno (AUC 0,70 frente a 0,954 en BUSI).
- Solo funciona con ecografía mamaria en escala de grises de 256×256; no es válido para mamografías, CT ni MRI.
- Licencia no disponible: no se puede confirmar si permite uso comercial; debe consultarse con el autor antes de cualquier uso fuera de investigación.
- Riesgo de alucinación o falsos negativos en clasificación: el recall de maligno es 0,893, lo que implica que aproximadamente un 10,7 % de los casos malignos del test no se detectan.
- No hay información sobre sesgos por tipo de paciente, equipo de ecografía o demografía del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/SiamFS/breast-ultrasound-segmentation
- GitHub del autor (código, entrenamiento y resultados): https://github.com/SiamFS/Breast-ultrasound-segmentations
- Dataset BUSI (referencia): Al-Dhabyani W, Gomaa M, Khaled H, Fahmy A. *Dataset of breast ultrasound images.* Data in Brief 28:104863 (2020).
