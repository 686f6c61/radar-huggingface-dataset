# tinylens/age-classifier-base

## Resumen

tinylens/age-classifier-base es un clasificador de imagen compacto que predice la edad aparente de una persona a partir de un recorte de rostro, devolviendo una de las nueve franjas de edad de FairFace (0-2, 3-9, 10-19, 20-29, 30-39, 40-49, 50-59, 60-69 y more than 70). Lo desarrolla tinylens y se distribuye con licencia Apache-2.0. Su propuesta es ofrecer una alternativa ligera a los clasificadores de edad basados en ViT-B que circulan por el Hub: misma tarea, mismas etiquetas y misma pipeline `image-classification`, pero con 21,6 millones de parametros en lugar de los 85,8 millones de los modelos comparables.

El modelo parte del backbone ViT-S/14 DINOv2 de timm (`vit_small_patch14_dinov2.lvd142m`), trabaja a 224x224 y se ha afinado sobre las etiquetas de FairFace, complementadas con rostros sin etiquetar de Open Images V7 mediante destilacion de un profesor ViT-L/14 DINOv2. Incluye pesos en safetensors y exportaciones ONNX en fp32 e int8, pensadas para navegador y dispositivos de borde.

Es relevante para quienes necesitan un modulo de atributos faciales de bajo coste computacional en pipelines de vision, con un consumo de memoria y un tamano de repositorio (0,2 GB) muy contenidos, y con una evaluacion publicada por franja de edad y por grupo demografico que permite calibrar expectativas antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-S/14 DINOv2 (timm `vit_small_patch14_dinov2.lvd142m`) con cabeza de clasificacion de 9 clases |
| Parametros totales | 21.632.265 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224 px) |
| Tipos de cuantizacion | fp32 (ONNX, 82,6 MB) e int8 (ONNX, 21,4 MB); safetensors en precision original |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8), integracion nativa con timm y transformers |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer pequeno (ViT-S/14) preentrenado con DINOv2, con parches de 14x14 y resolucion de entrada de 224x224, al que se anade una cabeza lineal que emite probabilidades sobre las nueve franjas de edad. El preentrenamiento DINOv2 aporta representaciones visuales auto-supervisadas que el ajuste fino reutiliza, lo que explica que un modelo de 21,6 millones de parametros compita con ViT-B de 85,8 millones en esta tarea concreta.

El entrenamiento combina dos fuentes: 86.744 imagenes etiquetadas de FairFace (configuracion 0.25, CC BY 4.0), de las que el 95 % se usan para entrenar y el 5 % se reserva para seleccion de modelo, y 90.333 recortes de rostro sin etiquetar de Open Images V7 (CC BY 2.0). Para las imagenes sin etiqueta se aplica destilacion: un profesor ViT-L/14 DINOv2 de unos 300 millones de parametros, previamente afinado en FairFace (10 epocas, 61,13 de accuracy en el hold-out), genera las probabilidades objetivo promediando la imagen original y su volteo horizontal. Para las imagenes de FairFace el objetivo es una mezcla al 50 % de una gaussiana centrada en la franja etiquetada (anchura de una franja) y las probabilidades del profesor.

La receta usa AdamW con learning rate 0,0002, weight decay 0,05, schedule coseno con una epoca de calentamiento, 20 epocas, batch de 128, entropia cruzada con objetivos suaves y bf16. La aumentacion incluye random resized crop (0,7-1,0), volteo horizontal, color jitter y random erasing. El mejor checkpoint se selecciona por accuracy en el hold-out (62,23) y el entrenamiento completo se ejecuto en una unica RTX 5070 Ti.

## Capacidades

- Clasificacion de edad aparente en nueve franjas de FairFace a partir de un recorte de rostro.
- Entrada de imagen RGB de 224x224 normalizada con media [0,485, 0,456, 0,406] y desviacion [0,229, 0,224, 0,225].
- Integracion directa con la pipeline `image-classification` de transformers y con `timm.create_model("hf-hub:...")`.
- Exportacion ONNX en fp32 e int8 para inferencia en navegador y dispositivos de borde.
- Procesa una cara por imagen; requiere deteccion y recorte previos (la demo usa MediaPipe con recorte cuadrado de 1,6 veces la caja facial).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Moderacion y analitica de contenido: clasificar la franja de edad aparente de rostros detectados en imagenes subidas por usuarios para etiquetar lotes de datos o auditar sesgos de un pipeline de vision, con coste de inferencia muy bajo gracias a los 21,6 millones de parametros.
- Indexado y busqueda de archivos fotograficos: etiquetar automaticamente bibliotecas de imagenes por grupo de edad aparente para permitir filtros y busquedas, ejecutando el modelo ONNX int8 en el propio dispositivo sin enviar fotos a un servidor.
- Investigacion en demografia visual: estimar distribuciones de edad aparente en conjuntos de imagenes para estudios de representacion, usando las tablas de accuracy por grupo racial publicadas para acotar el error esperado.
- Preprocesado en pipelines de reconocimiento facial: como etapa auxiliar que aporta un atributo blando de edad aparente antes de un modelo de identificacion, aprovechando que comparte la misma convencion de recorte que FairFace.
- Aplicaciones de borde y navegador: demos interactivas o extensiones que corren el modelo ONNX int8 (21,4 MB) en WebAssembly o en dispositivos con recursos limitados, sin GPU dedicada.
- Filtrado de datasets de entrenamiento: descartar o estratificar imagenes por edad aparente antes de entrenar otros modelos de vision, usando la salida de nueve clases como etiqueta debil.
- Prototipado rapido de atributos faciales: servir de sustituto directo de clasificadores ViT-B en una pipeline existente sin cambiar etiquetas ni codigo, reduciendo a la cuarta parte el numero de parametros.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de FairFace (padding 0,25, 10.954 imagenes), ejecutada por el autor con el preprocesado propio de cada modelo:

| Modelo | Parametros | Licencia | Accuracy | Macro recall | Peor grupo racial | ±1 franja |
|---|---|---|---|---|---|---|
| tinylens/age-classifier-small | 4,0M | apache-2.0 | 60,82 | 56,18 | 57,78 | 97,05 |
| tinylens/age-classifier-base | 21,6M | apache-2.0 | 62,00 | 58,40 | 59,38 | 97,54 |
| nateraw/vit-age-classifier | 85,8M | no declarada | 60,85 | 56,77 | 57,01 | 96,90 |
| dima806/fairface_age_image_detection | 85,8M | apache-2.0 | 59,14 | 53,37 | 55,59 | 96,18 |

ONNX sobre el mismo split: fp32 62,00; int8 61,66.

Accuracy por grupo racial (etiquetas FairFace):

| Grupo | Accuracy |
|---|---|
| East Asian | 64,00 |
| Indian | 62,86 |
| Black | 59,38 |
| White | 61,06 |
| Middle Eastern | 62,78 |
| Latino_Hispanic | 61,86 |
| Southeast Asian | 62,61 |

Recall por clase:

| Clase | Recall |
|---|---|
| 0-2 | 70,85 |
| 3-9 | 83,19 |
| 10-19 | 47,67 |
| 20-29 | 73,45 |
| 30-39 | 53,13 |
| 40-49 | 49,82 |
| 50-59 | 51,38 |
| 60-69 | 49,53 |
| more than 70 | 46,61 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 0,5 GB en fp32 para el modelo y los tensores de activacion a 224x224; el ONNX int8 ocupa 21,4 MB en disco y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090 o una A100 estan sobredimensionadas para este modelo. Una RTX 5070 Ti fue suficiente para entrenar el modelo completo.
- Cabe en cualquier GPU de consumo, incluida una GTX 1650 o una iGPU reciente; tambien funciona en CPU y en navegador mediante ONNX Runtime Web.
- Opciones de despliegue: transformers (`pipeline("image-classification")`), timm, ONNX Runtime (fp32 o int8), y exportacion a otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo y la resolucion de entrada, se espera una latencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU, aunque no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Accuracy FairFace val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/age-classifier-base | 21,6M | 224x224 | 62,00 | apache-2.0 | Hugging Face, safetensors y ONNX |
| tinylens/age-classifier-small | 4,0M | 224x224 | 60,82 | apache-2.0 | Hugging Face |
| nateraw/vit-age-classifier | 85,8M | 224x224 | 60,85 | no declarada | Hugging Face |
| dima806/fairface_age_image_detection | 85,8M | 224x224 | 59,14 | apache-2.0 | Hugging Face |

El modelo base de la familia iguala o supera en accuracy, macro recall y robustez por grupo racial a los dos ViT-B comparables con una cuarta parte de los parametros, y ademas ofrece pesos ONNX cuantizados que los alternativos no publican. La contrapartida es que los ViT-B tienen un ecosistema de uso mas amplio y, en el caso de nateraw, una licencia no declarada que complica el uso comercial.

## Limitaciones y advertencias

- Predice edad aparente segun los anotadores de FairFace, no la edad real de la persona.
- El rendimiento varia por grupo racial (del 59,38 en el grupo Black al 64,00 en East Asian), por franja de edad y por condiciones de imagen; las franjas vecinas se confunden con frecuencia y las clases extremas (0-2 y more than 70) son raras en los datos.
- Entrenado con rostros recortados y mayoritariamente frontales de fotos de Flickr; se espera menor precision en perfiles, oclusiones graves, poca luz, dibujos o recortes distintos del estilo FairFace.
- Requiere una etapa previa de deteccion y recorte de rostro; el modelo espera una sola cara por imagen.
- No debe usarse para tomar decisiones sobre personas (contratacion, control de acceso, fuerzas de seguridad, verificacion de edad con fines legales, etc.).
- La licencia Apache-2.0 permite uso comercial, pero las restricciones eticas del autor y la normativa de proteccion de datos (por ejemplo, el RGPD al tratar datos biometricos) siguen aplicando.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- La model card esta truncada en la informacion disponible, por lo que pueden existir advertencias adicionales no recogidas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/age-classifier-base
- Modelo hermano: https://huggingface.co/tinylens/age-classifier-small
- Demo en navegador: https://huggingface.co/spaces/tinylens/face-attributes
- Codigo de entrenamiento, evaluacion y exportacion: https://github.com/DenDen047/agent-earning/tree/main/face_attributes
- Dataset FairFace en Hugging Face: https://huggingface.co/datasets/HuggingFaceM4/FairFace
- Repositorio original de FairFace: https://github.com/joojs/fairface
- Open Images V7: https://storage.googleapis.com/openimages/web/index.html
- Modelo base ViT-S/14 DINOv2 en timm: https://huggingface.co/timm/vit_small_patch14_dinov2.lvd142m
- Modelo profesor ViT-L/14 DINOv2 en timm: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Comparativo nateraw/vit-age-classifier: https://huggingface.co/nateraw/vit-age-classifier
- Comparativo dima806/fairface_age_image_detection: https://huggingface.co/dima806/fairface_age_image_detection
