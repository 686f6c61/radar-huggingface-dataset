# Tanber5838/banglalekha-ai-models

## Resumen

BanglaLekha AI es una suite de modelos de visión por computador orientados al reconocimiento de caracteres manuscritos en bengalí (bangla), entrenados sobre el conjunto de datos BanglaLekha-Isolated, que comprende 50 clases de caracteres. El autor, identificado en Hugging Face como Tanber5838, publica cuatro arquitecturas convolucionales clásicas (VGG-16 con Batch Normalization, DenseNet-121, MobileNetV3-Large y ResNet-34) junto con un ensemble por votación suave o stacking que combina sus predicciones. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una colección de clasificadores de imagen para una tarea concreta de OCR manuscrito.

La relevancia del proyecto reside en su carácter especializado: el bengalí es un idioma con más de 230 millones de hablantes nativos y una tradición manuscrita rica, pero con recursos limitados de OCR de calidad en comparación con el alfabeto latino. Un clasificador con precisión de validación del 98,27 % en 50 clases de caracteres aislados resulta útil como componente base para pipelines de digitalización de documentos. El repositorio ocupa 0,7 GB y se distribuye con licencia MIT, lo que facilita su reutilización comercial.

La suite no incluye un modelo de lenguaje, no procesa texto libre ni mantiene conversaciones: es exclusivamente un conjunto de clasificadores de imagen. Cualquier evaluación debe entenderla en ese marco acotado de reconocimiento de caracteres aislados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN: VGG-16 con BatchNorm, DenseNet-121, MobileNetV3-Large y ResNet-34 |
| Parámetros totales | VGG-16 BN ~134M; DenseNet-121 ~7M; MobileNetV3-Large ~4,3M; ResNet-34 ~21,3M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | bengalí (bn), limitado a caracteres manuscritos aislados |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.pth`) |

## Arquitectura y entrenamiento

La suite agrupa cuatro redes convolucionales independientes de la familia ImageNet, adaptadas a la clasificación de 50 clases de caracteres bengalíes aislados. VGG-16 con Batch Normalization es la más pesada (~134M de parámetros) y la que alcanza mayor precisión de validación (98,27 %); DenseNet-121 (~7M), MobileNetV3-Large (~4,3M) y ResNet-34 (~21,3M) ofrecen un compromiso entre tamaño y precisión, con valores entre el 94,47 % y el 95,15 %. El ensemble "champion" combina las salidas de los cuatro modelos mediante votación suave o stacking, alcanzando ~98,5 % de precisión.

No se detalla en la información disponible el número de épocas, la composición exacta del dataset BanglaLekha-Isolated (más allá de las 50 clases), las técnicas de aumento de datos, la función de pérdida ni si se aplicó algún tipo de ajuste fino o regularización más allá del entrenamiento supervisado estándar. Tampoco se especifica el tamaño de las imágenes de entrada ni el preprocesamiento aplicado. Todo ello debe considerarse no disponible.

## Capacidades

- Clasificación de imágenes de caracteres manuscritos bengalíes aislados en 50 clases.
- Inferencia con cuatro arquitecturas independientes, lo que permite elegir según el presupuesto de cómputo.
- Ensemble por votación suave o stacking para maximizar la precisión (~98,5 %).
- Integración en pipelines de OCR como etapa de reconocimiento de carácter tras la segmentación.
- Ejecución en CPU y GPU mediante PyTorch estándar.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No procesa texto libre ni mantiene conversaciones.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Digitalización de archivos manuscritos bengalíes: el clasificador se inserta tras una etapa de segmentación de caracteres para convertir imágenes de documentos en texto codificado, aprovechando la precisión del 98,27 % de VGG-16 BN en caracteres aislados.
- Reconocimiento de formularios y censos históricos: los documentos administrativos en bengalí suelen contener campos manuscritos; la suite permite extraer caracteres de campos segmentados con alta fiabilidad.
- Preservación de patrimonio cultural: digitalización de manuscritos literarios y religiosos en bengalí para su archivo y consulta, usando el ensemble para maximizar la precisión en documentos degradados.
- Aplicaciones educativas de lectoescritura: evaluación automática de la caligrafía de estudiantes bengalíes comparando el carácter reconocido con el esperado, gracias a la ligereza de MobileNetV3-Large (~4,3M de parámetros).
- Despliegue en dispositivos de borde: MobileNetV3-Large y ResNet-34 pueden ejecutarse en CPUs modestas o GPUs de consumo, permitiendo OCR offline en escuelas o administraciones con conectividad limitada.
- Investigación en OCR de lenguas de bajos recursos: la suite sirve como línea base reproducible para comparar arquitecturas CNN en el dataset BanglaLekha-Isolated, con checkpoints públicos y licencia MIT.
- Integración en sistemas de accesibilidad: conversión de notas manuscritas en bengalí a texto digital para lectores de pantalla o síntesis de voz, usando el modelo más ligero para reducir latencia.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las precisiones de validación sobre BanglaLekha-Isolated:

| Modelo | Parámetros | Precisión de validación |
|---|---|---|
| VGG-16 con BatchNorm | ~134M | 98,27 % |
| DenseNet-121 | ~7M | 95,15 % |
| MobileNetV3-Large | ~4,3M | 94,71 % |
| ResNet-34 | ~21,3M | 94,47 % |
| Ensemble (votación suave / stacking) | Combinado | ~98,5 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros sistemas de OCR bengalí.

## Requisitos de hardware

- VRAM estimada para inferencia: VGG-16 BN requiere aproximadamente 0,5-1 GB en FP32 para un lote pequeño; DenseNet-121, ResNet-34 y MobileNetV3-Large caben holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve para los cuatro modelos; para entrenamiento o lotes grandes se recomienda una RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050 en adelante) e incluso en CPU para los modelos ligeros.
- Opciones de despliegue: PyTorch nativo (los checkpoints son `.pth`), exportación a TorchScript u ONNX para servir con ONNX Runtime, o conversión a TensorRT para latencia mínima. No se proporcionan pesos en GGUF ni formato compatible con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del tamaño de lote.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros sistemas de OCR bengalí en la información proporcionada. A modo de referencia estructural, la suite se sitúa frente a alternativas genéricas como Tesseract (OCR clásico, sin entrenamiento específico en bangla manuscrito) o modelos de visión tipo TrOCR (transformers de OCR), pero no se han encontrado datos objetivos que permitan una comparación cuantitativa rigurosa. Se indica, por tanto, "no disponible" para los valores comparativos.

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BanglaLekha AI (VGG-16 BN) | ~134M | no aplica | 98,27 % (val.) | MIT | Hugging Face |
| BanglaLekha AI (ensemble) | Combinado | no aplica | ~98,5 % (val.) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo reconoce únicamente caracteres aislados de 50 clases del dataset BanglaLekha-Isolated; no está entrenado para texto continuo, palabras ni líneas completas.
- No se documentan sesgos específicos, pero al entrenarse sobre un único dataset puede generalizar mal a otras fuentes manuscritas, estilos caligráficos o calidades de escaneo distintas.
- Riesgo de alucinación en sentido estricto no aplica (es un clasificador), pero sí de clasificación errónea en caracteres ambiguos o degradados.
- El soporte lingüístico se limita al bengalí; no maneja otros alfabetos ni variantes regionales no representadas en el dataset.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; la reproducibilidad depende de que los checkpoints sigan disponibles.
- No se especifican requisitos de preprocesamiento (tamaño de imagen, normalización), lo que puede provocar discrepancias si se usa sin consultar el código de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación externa de la comunidad.
- Para producción se recomienda validar el modelo sobre un conjunto propio antes de confiar en las precisiones reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tanber5838/banglalekha-ai-models
- Dataset BanglaLekha-Isolated: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
