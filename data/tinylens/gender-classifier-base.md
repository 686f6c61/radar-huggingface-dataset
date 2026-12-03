# tinylens/gender-classifier-base

## Resumen

tinylens/gender-classifier-base es un clasificador de imagen compacto que predice el genero binario percibido (`female` / `male`) a partir de un recorte de rostro. Lo desarrolla tinylens y se distribuye bajo licencia Apache-2.0. El modelo parte del backbone ViT-S/14 DINOv2 de timm (`vit_small_patch14_dinov2.lvd142m`) y se afina exclusivamente sobre el dataset FairFace (CC BY 4.0), lo que lo convierte en una alternativa ligera a los clasificadores ViT-B de 86M de parametros que dominan el Hub.

Con 21,6M de parametros y un repositorio de 0,2 GB, el modelo se posiciona como sustituto directo de clasificadores de genero mas pesados manteniendo las mismas etiquetas y el mismo pipeline `image-classification`. Incluye pesos en safetensors, ONNX fp32 (82,6 MB) y ONNX int8 (21,4 MB), lo que facilita su despliegue tanto en servidores como en navegadores y dispositivos de borde.

La relevancia actual reside en su eficiencia: alcanza un 94,0 de accuracy en el split de validacion de FairFace con una cuarta parte de los parametros de los ViT-B comparables, y mantiene el rendimiento tras cuantizacion int8 (94,0), un dato poco habitual en clasificadores de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/14 DINOv2, timm `vit_small_patch14_dinov2.lvd142m`) |
| Parametros totales | 21.629.570 (21,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 px) |
| Tipos de cuantizacion | ONNX fp32, ONNX int8 (pesos) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un ViT-S/14 con backbone DINOv2 preentrenado, adaptado a clasificacion binaria mediante una cabeza lineal sobre el token CLS. La entrada es un recorte de rostro de 224x224 px en RGB, normalizado con media [0.485, 0.456, 0.406] y desviacion [0.229, 0.224, 0.225]. El backbone DINOv2 aporta representaciones visuales auto-supervisadas que el autor afina de forma supervisada sobre FairFace.

El entrenamiento usa 86.744 imagenes del split de entrenamiento de FairFace (configuracion `0.25`), con un 5% reservado para seleccion de modelo. La receta es AdamW con lr 0,0001, weight decay 0,05, schedule coseno con 1 epoca de warm-up, 15 epocas, batch 128, label smoothing 0,1, bf16, random resized crop (0,7-1,0), flip horizontal, color jitter y random erasing. La mejor epoca se selecciono por accuracy en el hold-out (94,1). Todo el entrenamiento se ejecuto en una unica RTX 5070 Ti. No se menciona RLHF ni DPO, al tratarse de una tarea de clasificacion supervisada.

## Capacidades

- Clasificacion binaria de genero percibido en rostros: devuelve las etiquetas `female` y `male` con sus probabilidades.
- Procesamiento de imagenes de entrada de 224x224 px con normalizacion ImageNet.
- Inferencia via pipeline `transformers` (`image-classification`) o via timm (`hf-hub:tinylens/gender-classifier-base`).
- Exportacion ONNX fp32 e int8 para navegador y dispositivos de borde.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de vision puro.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking ni de procesamiento de audio o video.

## Casos de uso

- Analitica agregada de demografia en imagenes: el modelo permite estimar la distribucion de genero percibido en grandes volumenes de fotos (por ejemplo, catalogos de moda o estudios de representacion) con revision humana posterior, gracias a su bajo coste computacional y a su licencia Apache-2.0.
- Auditoria de datasets: util para etiquetar o verificar atributos de genero en conjuntos de imagenes de investigacion, con la advertencia de que las etiquetas reflejan genero percibido por anotadores de FairFace, no identidad real.
- Moderacion y filtrado de contenido: clasificacion rapida de rostros en pipelines de moderacion donde se necesita una senal binaria de genero percibido antes de aplicar reglas mas complejas.
- Preprocesado en sistemas de reconocimiento facial: como etapa auxiliar para agrupar o filtrar recortes por atributo percibido antes de un modelo principal, aprovechando su formato ONNX int8 (21,4 MB) para despliegue en el borde.
- Demos interactivas en navegador: el modelo ONNX int8 permite ejecutar la clasificacion en el cliente sin backend, como en el Space `tinylens/face-attributes`, reduciendo costes de servidor.
- Investigacion en sesgos de vision: su tabla de accuracy por grupo racial (88,0 en el peor grupo) y su licencia abierta lo hacen util para estudiar disparidades de rendimiento entre grupos demograficos en clasificadores de atributos faciales.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de FairFace (padding 0,25, 10.954 imagenes), ejecutada por el autor con el preprocesado de cada modelo:

| Modelo | Parametros | Licencia | Accuracy | Macro recall | Peor grupo racial |
|---|---|---|---|---|---|
| tinylens/gender-classifier-small | 2,5M | Apache-2.0 | 92,7 | 92,6 | 87,6 |
| tinylens/gender-classifier-base | 21,6M | Apache-2.0 | 94,0 | 94,1 | 88,0 |
| rizvandwiki/gender-classification | 85,8M | no indicada | 80,2 | 79,2 | 72,4 |
| rizvandwiki/gender-classification-2 | 85,8M | no indicada | 82,7 | 83,4 | 76,4 |
| dima806/fairface_gender_image_detection | 85,8M | Apache-2.0 | 93,5 | 93,4 | 88,9 |

Rendimiento ONNX sobre el mismo split: fp32 94,0; int8 94,0.

Accuracy por grupo racial (etiquetas FairFace):

| Grupo | Accuracy |
|---|---|
| East Asian | 94,7 |
| Indian | 95,3 |
| Black | 88,0 |
| White | 94,7 |
| Middle Eastern | 96,8 |
| Latino_Hispanic | 95,9 |
| Southeast Asian | 93,2 |

Recall por clase: `female` 94,8; `male` 93,3.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (21,6M de parametros) y aproximadamente 0,3 GB en int8; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso una iGPU son suficientes. El autor entreno el modelo en una RTX 5070 Ti.
- Cabe en GPU consumer y en dispositivos de borde: el ONNX int8 de 21,4 MB puede ejecutarse en navegador y en moviles.
- Opciones de despliegue: pipeline `transformers`, timm, ONNX Runtime (incluido en navegador via WebAssembly/WebGPU), y servidores de inferencia que acepten ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por imagen en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Accuracy FairFace | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/gender-classifier-base | 21,6M | 224x224 px | 94,0 | Apache-2.0 | Hugging Face, safetensors + ONNX |
| tinylens/gender-classifier-small | 2,5M | 224x224 px | 92,7 | Apache-2.0 | Hugging Face |
| dima806/fairface_gender_image_detection | 85,8M | 224x224 px | 93,5 | Apache-2.0 | Hugging Face |
| rizvandwiki/gender-classification-2 | 85,8M | 224x224 px | 82,7 | no indicada | Hugging Face |

El modelo base supera en accuracy al clasificador de dima806 (94,0 frente a 93,5) con una cuarta parte de los parametros, aunque pierde ligeramente en el peor grupo racial (88,0 frente a 88,9). Los modelos de rizvandwiki, entrenados con datos no documentados, rinden peor en FairFace por ser un dominio distinto.

## Limitaciones y advertencias

- Las predicciones reflejan genero binario percibido por los anotadores de FairFace, no la identidad de genero real de la persona; las identidades no binarias no estan representadas.
- Existe disparidad de accuracy entre grupos raciales: el grupo Black obtiene 88,0 frente al 96,8 de Middle Eastern, lo que puede amplificar sesgos en aplicaciones automatizadas.
- Riesgo de alucinacion no aplica como tal, pero si de clasificacion erronea en perfiles, oclusiones, baja iluminacion, dibujos o recortes distintos al estilo FairFace.
- El modelo espera un rostro por imagen y un recorte tipo FairFace con margen; requiere deteccion y recorte previos (el demo usa MediaPipe con recorte cuadrado de 1,6x la caja facial).
- No debe usarse para tomar decisiones sobre individuos (contratacion, acceso, fuerzas de seguridad, verificacion de edad legal); usos aceptables son analitica agregada con revision humana, auditoria de datasets e investigacion.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento FairFace son CC BY 4.0 y requieren atribucion.
- El modelo no procesa texto ni idiomas; cualquier uso que requiera comprension linguistica queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/gender-classifier-base
- Modelo hermano: https://huggingface.co/tinylens/gender-classifier-small
- Demo en navegador: https://huggingface.co/spaces/tinylens/face-attributes
- Codigo de entrenamiento, evaluacion y exportacion: https://github.com/DenDen047/agent-earning/tree/main/face_attributes
- Dataset FairFace en Hugging Face: https://huggingface.co/datasets/HuggingFaceM4/FairFace
- Repositorio original de FairFace: https://github.com/joojs/fairface
- Backbone timm: https://huggingface.co/timm/vit_small_patch14_dinov2.lvd142m
