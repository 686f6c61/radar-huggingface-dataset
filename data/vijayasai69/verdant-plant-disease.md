# vijayasai69/verdant-plant-disease

## Resumen

LeafLens es un clasificador de imagenes de plantas y enfermedades foliares publicado por el usuario vijayasai69 en Hugging Face. Se trata de un fine-tuning de google/vit-base-patch16-224-in21k, un Vision Transformer base preentrenado en ImageNet-21k, adaptado mediante entrenamiento supervisado a la tarea de asignar una etiqueta de especie vegetal y condicion de la hoja a partir de una fotografia. El modelo tiene 85.828.647 parametros y se distribuye en formato safetensors bajo licencia Apache 2.0.

El interes practico del checkpoint es limitado pero concreto: sirve como punto de partida o demostracion de clasificacion visual de fitopatologia, y su tamano (ViT-Base) permite inferencia en GPU de consumo. No obstante, la propia model card advierte de que el dataset de entrenamiento y el split de evaluacion no estan documentados, por lo que las metricas declaradas no deben interpretarse como una medida de rendimiento en condiciones reales de campo.

Es relevante ahora como ejemplo de modelo pequeno y ligero para tareas de vision aplicada, pero debe tratarse con cautela: no es un sistema de diagnostico fitosanitario validado y su uso en produccion requeriria una evaluacion independiente con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolucion 224) |
| Parametros totales | 85.828.647 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers/PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin salida textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer base con parches de 16x16 y resolucion de entrada de 224x224, inicializado desde google/vit-base-patch16-224-in21k y afinado para clasificacion de imagenes de plantas y condiciones foliares. La cabeza de clasificacion se reemplaza por una capa adaptada al numero de clases del dataset de fine-tuning, que no se documenta en el repositorio.

El entrenamiento se realizo con el Trainer de Hugging Face durante 3 epocas, con learning rate 5e-05, batch size de 8, optimizador AdamW fused (betas 0.9/0.999, epsilon 1e-08) y scheduler lineal, semilla 42. No se documenta el volumen de datos, la composicion del dataset, ni si hubo aumento de datos o validacion cruzada. Tampoco se menciona RLHF ni tecnicas de alineacion, algo esperable en un clasificador visual. Las versiones de framework indicadas son Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de imagenes de hojas de plantas en una unica etiqueta por imagen (especie y/o condicion foliar).
- Deteccion preliminar de sintomas visuales compatibles con enfermedades o condiciones de la hoja.
- Entrada de imagen RGB a 224x224 pixeles; no procesa texto ni audio.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues en sentido estricto: la salida es una etiqueta de clase, no texto generado.
- No dispone de modo thinking ni de salidas justificadas.
- No es un modelo generativo: no produce descripciones, solo predicciones de clase.

## Casos de uso

- Prototipo educativo de identificacion de enfermedades foliares: util en talleres, cursos de agronomia o demos de vision por computador donde se quiera mostrar un pipeline de clasificacion de imagenes con un ViT pequeno.
- Pre-filtro en aplicaciones de jardineria domestica: el modelo puede senalar una posible condicion de la hoja para que el usuario decida que revisar, siempre con confirmacion humana y sin aplicar tratamientos basados solo en la prediccion.
- Etiquetado asistido en curation de datasets agricolas: usar las predicciones como sugerencia inicial que un anotador revisa, acelerando el etiquetado de grandes colecciones de fotos de hojas.
- Baseline en investigacion aplicada: punto de comparacion para fine-tunings propios con datasets documentados, dado su bajo coste de entrenamiento e inferencia.
- Demostracion de despliegue en GPU de consumo: al ser ViT-Base, cabe en tarjetas de 8-16 GB y permite montar una API de inferencia sencilla con FastAPI y transformers.
- Screening preliminar en invernadero o huerto urbano: captura movil de una hoja y clasificacion rapida como primera observacion, con derivacion a un profesional ante cualquier decision fitosanitaria relevante.

## Benchmarks y rendimiento

La model card declara los siguientes resultados de validacion durante el entrenamiento. No se especifica el dataset ni el split, por lo que no son comparables con benchmarks publicos.

| Metrica | Valor declarado |
|---|---|
| Training loss (epoca 1) | 0.0454 |
| Training loss (epoca 2) | 0.0200 |
| Training loss (epoca 3) | 0.0056 |
| Validation loss (epoca 1) | 0.0147 |
| Validation loss (epoca 2) | 0.0146 |
| Validation loss (epoca 3) | 0.0100 |
| Accuracy (epoca 1) | 0.9969 |
| Accuracy (epoca 2) | 0.9964 |
| Accuracy (epoca 3) | 0.9982 |

El campo model-index del repositorio (LeafLens plant disease classifier) no contiene resultados adicionales. No se han publicado resultados de benchmarks estandar (ImageNet, PlantVillage, PlantDoc u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 350 MB para los pesos (85,8 M de parametros x 4 bytes), mas activaciones y buffers; en la practica, menos de 1 GB en GPU.
- VRAM estimada en FP16/BF16: en torno a 175 MB para pesos; holgado en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente todas las GPU discretas actuales e incluso en iGPU con suficiente memoria compartida para inferencia puntual.
- Opciones de despliegue: transformers (PyTorch), pipeline de image-classification, ONNX Runtime, TorchScript, y servidores de inferencia como TGI o vLLM (este ultimo orientado a LLM, no aplicable de forma nativa a clasificacion de imagenes). Para CPU, exportacion a ONNX es la via mas sencilla.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en una RTX 4090 se espera del orden de milisegundos por imagen en batch, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeafLens (este modelo) | 85,8 M | Clasificacion de hojas y enfermedades | Imagen 224x224 | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 86 M | Clasificacion generica de imagenes (ImageNet-21k) | Imagen 224x224 | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224 | 86 M | Clasificacion generica de imagenes (ImageNet-1k) | Imagen 224x224 | Apache 2.0 | Hugging Face |
| Modelos especificos de PlantVillage / PlantDoc | variable | Clasificacion fitopatologica | Imagen variable | variable | Hugging Face / papers |

La comparativa es estructural: LeafLens es un fine-tuning del primero de los modelos listados y comparte su arquitectura y coste computacional. No hay datos publicados que permitan comparar su precision frente a clasificadores fitopatologicos especificos con datasets documentados.

## Limitaciones y advertencias

- El dataset de entrenamiento y el split de evaluacion no estan documentados; la accuracy del 99,82 % no es extrapolable a fotografias reales de jardines o explotaciones agricolas.
- Puede confundir sintomas similares, hojas sanas, especies distintas, condiciones de iluminacion y fondos, segun advierte la propia model card.
- No identifica todas las especies vegetales ni todas las enfermedades; el espacio de etiquetas depende del dataset de fine-tuning, que no se detalla.
- No es un diagnostico confirmado: el autor recomienda confirmar decisiones fitosanitarias con un profesional y evitar aplicar tratamientos basados en una unica prediccion del modelo.
- Riesgo de alucinacion en sentido clasico no aplica (no genera texto), pero si existe riesgo de predicciones erroneas con alta confianza en dominios fuera de la distribucion de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no exime de la necesidad de validar el modelo con datos propios antes de desplegarlo en produccion.
- El repositorio tiene un unico like y 61 descargas, lo que sugiere escasa validacion por parte de la comunidad.
- No hay informacion sobre sesgos demograficos o geograficos del dataset, ni sobre diversidad de especies o condiciones cubiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vijayasai69/verdant-plant-disease
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Paper de ViT (An Image is Worth 16x16 Words): https://arxiv.org/abs/2010.11929
- Documentacion de transformers para image-classification: https://huggingface.co/docs/transformers/tasks/image_classification
