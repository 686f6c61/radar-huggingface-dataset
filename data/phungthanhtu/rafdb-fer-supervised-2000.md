# phungthanhtu/rafdb-fer-supervised-2000

## Resumen

Supervised ResNet-18 entrenado sobre RAF-DB con 2000 imagenes etiquetadas: es el punto de control de control del estudio semi-supervisado del autor `phungthanhtu` para reconocimiento de expresiones faciales. El modelo parte de un backbone ResNet-18 preentrenado en MS-Celeb-1M a 224x224 y se entrena con entropia cruzada pura, sin datos no etiquetados, como referencia frente a las variantes semi-supervisadas del mismo estudio.

Clasifica cada cara alineada en una de siete emociones basicas (Surprise, Fear, Disgust, Happiness, Sadness, Anger, Neutral). Su relevancia es metodologica: sirve como linea base reproducible (seed 5) para medir la ganancia de tecnicas semi-supervisadas a distintos presupuestos de etiquetas (100, 400, 2000 y 4000 imagenes).

No es un modelo de lenguaje ni un modelo generativo: es un clasificador de vision por computador de proposito especifico, con licencia restringida a investigacion no comercial por la licencia de RAF-DB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN convolucional), entrada 224x224 |
| Parametros totales | no disponible (ResNet-18 estandar, ~11,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no secuencial) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (clasificador de imagenes) |
| Licencia | other (restriccion no comercial derivada de RAF-DB) |
| Formato de pesos | PyTorch (`model.pt` con pesos, config, nombres de clase y metricas) |

## Arquitectura y entrenamiento

Backbone ResNet-18 preentrenado en MS-Celeb-1M, con entrada de 224x224 y normalizacion ImageNet (`mean=[0.485, 0.456, 0.406]`, `std=[0.229, 0.224, 0.225]`). El entrenamiento usa 2000 imagenes etiquetadas de RAF-DB y, segun la model card, tambien las 10.271 imagenes no etiquetadas del conjunto de entrenamiento de RAF-DB, aunque la funcion de perdida es unicamente entropia cruzada supervisada (control sin componente semi-supervisada). Semilla 5.

Aumento de datos durante entrenamiento: random resized crops y RandAugment; en inferencia no se aplica ningun aumento. El repositorio incluye `model.py` con funciones `load()` y `predict()`, de modo que la inferencia no requiere el pipeline de entrenamiento. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa (no aplican a un clasificador).

## Capacidades

- Clasificacion de imagenes de caras alineadas en 7 clases de emocion: Surprise, Fear, Disgust, Happiness, Sadness, Anger, Neutral.
- Inferencia directa a partir de una imagen de rostro con preprocesado fijo (resize del lado corto a 224, `ToTensor`, normalizacion ImageNet).
- Carga autonoma via `huggingface_hub` y `model.load()`, sin dependencias del pipeline de entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision general (solo clasificacion de emociones faciales).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Linea base academica para estudios semi-supervisados: usar este checkpoint como referencia supervisada al comparar metodos que aprovechan datos no etiquetados con presupuestos de 100, 400, 2000 y 4000 etiquetas.
- Analisis de expresiones en conjuntos de investigacion: clasificar caras alineadas de RAF-DB o de dominios similares para estudios de percepcion emocional, siempre en ambito no comercial.
- Evaluacion de calibracion: el modelo publica ECE (0.169 con 10 bins), util para investigar incertidumbre en clasificadores de emociones.
- Prototipado de pipelines de vision: integrar `model.predict()` en scripts de analisis de imagenes para validar preprocesado y formato de salida antes de entrenar variantes propias.
- Generacion de etiquetas debiles en investigacion: usar las predicciones como pseudo-etiquetas en experimentos controlados, comparando contra las variantes semi-supervisadas del mismo autor.
- Docencia y reproduccion: el codigo `model.py` y `example.py` permiten reproducir el resultado de 79,73% de exactitud en test con una semilla fija (seed 5).
- Auditoria de sesgos en reconocimiento facial: medir la confusion entre clases (especialmente fear, sadness y neutral) para documentar limitaciones antes de cualquier uso posterior.

## Benchmarks y rendimiento

Datos publicados en la model card para este checkpoint (seed 5):

| Metrica | Valor |
|---|---|
| Exactitud en test | 79,73% |
| Macro-F1 | 72,64% |
| ECE (10 bins) | 0,169 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un ResNet-18 de ~11,7 M de parametros en FP32 ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; funciona tambien en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo con `model.py`, exportacion a TorchScript u ONNX (no publicada en el repo), o integracion en servicios Python via `huggingface_hub`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `phungthanhtu/rafdb-fer-supervised-2000` | ResNet-18 (~11,7 M) | Clasificacion FER (7 clases) | no aplica | 79,73% acc, 72,64% macro-F1 | other (no comercial) | Hugging Face |
| `phungthanhtu/rafdb-fer-supervised-100` | ResNet-18 | Clasificacion FER | no aplica | no disponible | other | Hugging Face |
| `phungthanhtu/rafdb-fer-supervised-400` | ResNet-18 | Clasificacion FER | no aplica | no disponible | other | Hugging Face |
| `phungthanhtu/rafdb-fer-supervised-4000` | ResNet-18 | Clasificacion FER | no aplica | no disponible | other | Hugging Face |
| `phungthanhtu/rafdb-fer-checkpoints` | ResNet-18 (multiples seeds) | Clasificacion FER | no aplica | no disponible | other | Hugging Face |

Las variantes del mismo autor comparten backbone y esquema de entrenamiento, variando solo el presupuesto de etiquetas. No se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 2000 caras etiquetadas: es mas debil en las clases fear, sadness y neutral, que son las mas confundidas segun el informe del autor.
- Sesgos conocidos: no se documentan sesgos demograficos explicitos, pero el entrenamiento con un subconjunto pequeno de RAF-DB puede amplificar desequilibrios de edad, genero o etnia presentes en el dataset.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza (ECE de 0,169 indica calibracion imperfecta).
- Limitacion de dominio: solo caras alineadas similares a RAF-DB; el rendimiento fuera de ese dominio no esta documentado.
- Restriccion de licencia: RAF-DB es solo para investigacion no comercial; la model card indica explicitamente no usar el checkpoint en produccion sobre personas.
- Caveat de produccion: no es un modelo de lenguaje ni un asistente; no debe emplearse para decisiones automatizadas sobre personas.
- La model card contiene un ejemplo de codigo que referencia `phungthanhtu/rafdb-fer-adacm-2000` en lugar del repositorio actual; conviene verificar el identificador al cargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phungthanhtu/rafdb-fer-supervised-2000
- Variantes del estudio: https://huggingface.co/phungthanhtu/rafdb-fer-supervised-100 , https://huggingface.co/phungthanhtu/rafdb-fer-supervised-400 , https://huggingface.co/phungthanhtu/rafdb-fer-supervised-4000
- Checkpoints multi-seed: https://huggingface.co/phungthanhtu/rafdb-fer-checkpoints
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
