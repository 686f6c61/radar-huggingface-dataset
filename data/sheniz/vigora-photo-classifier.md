# sheniz/vigora-photo-classifier

## Resumen

Vigora photo classifier es un modelo de clasificacion de imagenes desarrollado por el usuario sheniz para el sistema Vigora, una herramienta de gestion de reportes de emergencia. Su funcion es clasificar las fotografias adjuntas a un aviso de emergencia en tres categorias —incendio, accidente de trafico o nada peligroso— para que el operador del 112 pueda verificar de un vistazo si la imagen concuerda con el tipo de incidente reportado. El modelo se presenta como una senal de apoyo al operador, nunca como un mecanismo de rechazo automatico de avisos.

Tecnicamente es un fine-tuning de google/vit-base-patch16-224-in21k, un Vision Transformer (ViT) con parches de 16x16 y resolucion de entrada de 224x224. El modelo resultante tiene 85,8 millones de parametros y se distribuye en formato safetensors dentro de un repositorio de 0,7 GB. La tarea es de clasificacion de imagen de tres clases, con salida de probabilidades por clase.

Es relevante por su caracter aplicado: demuestra como un ViT de tamano base, entrenado con un conjunto de datos modesto (1920 imagenes de entrenamiento) y un pipeline de limpieza de duplicados, puede alcanzar una precision del 95,4% en una tarea de triaje visual de emergencias. No obstante, su licencia "other" y la presencia de datos de entrenamiento con licencia desconocida o solo no comercial limitan seriamente su uso en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolucion 224) |
| Parametros totales | 85.800.963 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, bg (etiquetas y documentacion; la entrada es imagen) |
| Licencia | other (no comercial, segun la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/vit-base-patch16-224-in21k, un ViT preentrenado en ImageNet-21k a resolucion 224x224 con parches de 16x16. Sobre esa base se realizo un fine-tuning con el Trainer de transformers durante 4 epocas, con learning rate 5e-05 y batch size 32, seleccionando la mejor epoca por macro F1 en validacion. La cabeza de clasificacion se reemplazo por una de tres clases: fire, accident y normal.

El conjunto de datos consta de 1920 imagenes de entrenamiento, 240 de validacion y 240 de test, balanceado entre las tres clases. Las imagenes se redimensionaron a un maximo de 512 px y se eliminaron duplicados exactos y casi duplicados para evitar fuga de datos entre train y test. Las fuentes son Vertex-Test/FireSmokeDataset (800 imagenes, apache-2.0), hiennguyen9874/traffic-accident-detection (1200 imagenes, licencia desconocida) y frgfm/imagenette (400 imagenes, apache-2.0 con restriccion no comercial por heredar de ImageNet). No se menciona uso de RLHF, DPO ni tecnicas de aumento de datos mas alla del redimensionado.

## Capacidades

- Clasificacion de imagenes en tres clases: fire (fuego o humo), accident (accidente de trafico) y normal (nada peligroso).
- Salida de probabilidades por clase mediante el pipeline image-classification de transformers.
- Integracion directa con el ecosistema transformers y endpoints compatibles.
- Documentacion bilingue en ingles y bulgaro para las etiquetas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multimodales mas alla de la clasificacion de imagen; no procesa audio ni texto.

## Casos de uso

- Triaje visual de reportes de emergencia: el modelo clasifica la foto adjunta a un aviso del 112 y muestra al operador si la imagen concuerda con el tipo de incidente declarado, acelerando la priorizacion de avisos.
- Verificacion de avisos de incendio: cuando un ciudadano reporta humo o fuego, el clasificador confirma si la imagen contiene indicios de incendio (recall 0,988 en la clase fire) antes de movilizar recursos.
- Deteccion de accidentes de trafico en fotos ciudadanas: permite al operador distinguir rapidamente entre una escena de colision y una imagen no relacionada, con un F1 de 0,944 en la clase accident.
- Filtrado de imagenes irrelevantes en bandejas de entrada: la clase normal (F1 0,949) ayuda a separar fotos sin contenido peligroso, reduciendo el ruido en la cola de revision.
- Prototipado de sistemas de alerta temprana: por su tamano reducido (85,8 M de parametros) y su integracion con transformers, sirve para validar pipelines de clasificacion de emergencias antes de invertir en modelos mayores.
- Investigacion en vision aplicada a emergencias: util como baseline reproducible para comparar tecnicas de fine-tuning de ViT en tareas de triaje visual con datasets publicos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 240 imagenes de test (80 por clase):

| Metrica | Valor |
|---|---|
| Accuracy | 0,954 |
| Macro F1 | 0,954 |

| Clase | Precision | Recall | F1 | Imagenes |
|---|---|---|---|---|
| fire | 0,952 | 0,988 | 0,969 | 80 |
| accident | 0,938 | 0,950 | 0,944 | 80 |
| normal | 0,974 | 0,925 | 0,949 | 80 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 350 MB en fp32 (85,8 M de parametros x 4 bytes) mas el overhead de activaciones, que para un ViT-Base a 224x224 es moderado; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El modelo es CPU-friendly para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: pipeline de transformers, TGI (Text Generation Inference no aplica, pero si servidores de inferencia de vision), ONNX Runtime, TorchServe o endpoints de Hugging Face. No se documenta soporte nativo de llama.cpp ni Ollama (orientados a LLM).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por imagen en GPU moderna.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros clasificadores de emergencias en la informacion proporcionada. Como referencia estructural, el modelo se puede situar frente a otras alternativas de clasificacion de imagen basadas en ViT:

| Modelo | Parametros | Tarea | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sheniz/vigora-photo-classifier | 85,8 M | 3 clases de emergencia | 224x224 | other (no comercial) | Hugging Face |
| google/vit-base-patch16-224-in21k | 86 M | 21k clases ImageNet | 224x224 | apache-2.0 | Hugging Face |
| Modelos especializados en deteccion de fuego (genericos) | no disponible | fuego/humo | variable | variable | no disponible |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible.

## Limitaciones y advertencias

- Entrenado con solo unos miles de imagenes; puede fallar en angulos inusuales, fotos nocturnas o escenas distintas a las del entrenamiento.
- Los datasets publicos son mayoritariamente imagenes web y de dashcam; el rendimiento sobre fotos reales de telefono movil puede ser inferior al 95,4% reportado.
- Disenado exclusivamente como senal de apoyo al operador del 112; nunca debe usarse para rechazar automaticamente un reporte.
- Licencia "other" que prohibe el uso comercial: los datos de entrenamiento incluyen imagenes de licencia desconocida y de ImageNet (solo investigacion y educacion no comercial).
- Riesgo de alucinacion/clasificacion erronea inherente a un clasificador de tres clases; no proporciona estimacion de incertidumbre mas alla de las probabilidades softmax.
- Solo documentado en ingles y bulgaro para las etiquetas; no hay evaluacion de sesgos por demografia, geografia o condiciones de iluminacion.
- No apto para tareas fuera de la clasificacion de imagen de tres clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sheniz/vigora-photo-classifier
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset Vertex-Test/FireSmokeDataset: https://huggingface.co/datasets/Vertex-Test/FireSmokeDataset
- Dataset hiennguyen9874/traffic-accident-detection: https://huggingface.co/datasets/hiennguyen9874/traffic-accident-detection
- Dataset frgfm/imagenette: https://huggingface.co/datasets/frgfm/imagenette
