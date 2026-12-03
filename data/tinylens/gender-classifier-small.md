# tinylens/gender-classifier-small

## Resumen

tinylens/gender-classifier-small es un clasificador de imagen de 2,52 millones de parámetros que predice el género binario percibido (`female` / `male`) a partir de un recorte de rostro. Lo desarrolla tinylens y se distribuye con licencia Apache-2.0. El modelo parte del backbone MobileNetV4-conv-small de timm (preentrenado en ImageNet-1k) y se ajusta finamente sobre el conjunto FairFace, con 86.744 imágenes de entrenamiento y 10.954 de validación.

Su relevancia radica en la relación entre tamaño y precisión: con 2,5 millones de parámetros alcanza un 92,7 % de accuracy en el split de validación de FairFace, frente a los 85,8 millones de parámetros de los clasificadores ViT-B habituales en el Hub, que obtienen entre un 80,2 % y un 82,7 % en el mismo conjunto. Esto lo convierte en un sustituto directo (mismas etiquetas, mismo pipeline `image-classification`) para despliegues en navegador y dispositivos de borde, donde el coste computacional y el tamaño del artefacto son críticos.

El modelo se publica con pesos en safetensors y ONNX (fp32 de 9,5 MB e int8 de 2,5 MB), lo que permite inferencia tanto en servidor como en cliente sin dependencias pesadas. No es un modelo generativo ni multilingüe: es un clasificador de visión de propósito específico, con las advertencias éticas que implica la predicción de atributos faciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV4-conv-small (backbone timm `mobilenetv4_conv_small.e2400_r224_in1k`) con cabeza de clasificación binaria |
| Parametros totales | 2.520.674 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | fp32 (ONNX, 9,5 MB) e int8 (ONNX, 2,5 MB); pesos safetensors en precisión original |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx`, `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional MobileNetV4 en su variante conv-small, con 2,52 millones de parámetros, adaptada de los pesos de ImageNet-1k publicados por timm (Apache-2.0). Sobre el backbone se añade una cabeza de clasificación de dos clases (`female`, `male`). La entrada es un tensor `pixel_values` de forma (N, 3, 224, 224) en RGB, escalado a 0-1 y normalizado con media [0,485, 0,456, 0,406] y desviación [0,229, 0,224, 0,225]. El modelo espera un rostro por imagen; para fotografías hay que detectar y recortar previamente (la demo usa MediaPipe con un recorte cuadrado de 1,6 veces la caja facial).

El entrenamiento se realizó exclusivamente sobre FairFace (configuración `0.25`), con 86.744 imágenes de entrenamiento (CC BY 4.0). Se reservó un 5 % para selección de modelo y se evaluó en el split de validación oficial (10.954 imágenes), que nunca se usó para entrenamiento ni selección. La receta emplea AdamW con lr 0,002, weight decay 0,05, schedule coseno con 1 época de warm-up, 25 épocas, batch 128, label smoothing 0,1, precisión bf16, random resized crop (0,7-1,0), volteo horizontal, color jitter y random erasing. Todo el entrenamiento se ejecutó en una única RTX 5070 Ti. No se documenta RLHF ni DPO (no aplica a un clasificador supervisado).

## Capacidades

- Clasificación de imagen binaria de género percibido a partir de un recorte de rostro, con etiquetas `female` y `male`.
- Inferencia en navegador y dispositivos de borde mediante los pesos ONNX (int8 de 2,5 MB).
- Integración directa con el pipeline `image-classification` de Transformers y con `timm.create_model("hf-hub:...")`.
- Sustituto directo de clasificadores ViT-B de género del Hub: mismas etiquetas y mismo pipeline, con 34 veces menos parámetros.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües: no procesa lenguaje natural.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá de la clasificación de imagen.

## Casos de uso

- Análisis agregado de datasets de rostros: el modelo permite etiquetar grandes volúmenes de imágenes por género percibido para auditar el balance demográfico de un corpus, con revisión humana posterior y sin decisiones individuales.
- Sustituto ligero en producción de clasificadores ViT-B: en pipelines existentes que ya usan `image-classification` con etiquetas `female`/`male`, basta cambiar el identificador del modelo para reducir el coste de inferencia y el tamaño del artefacto.
- Inferencia en navegador: los pesos ONNX int8 (2,5 MB) permiten ejecutar la clasificación en cliente con `onnxruntime-web`, útil en aplicaciones que no pueden enviar imágenes a un servidor por privacidad.
- Dispositivos de borde y sistemas embebidos: con 2,5 millones de parámetros y cuantización int8, cabe en hardware con recursos muy limitados (Raspberry Pi, móviles, cámaras inteligentes) para tareas de analítica agregada.
- Investigación sobre sesgos en visión artificial: el modelo publica accuracy por grupo racial y recall por clase, lo que facilita estudios comparativos de equidad entre clasificadores de atributos faciales.
- Preprocesamiento en pipelines de atributos faciales: sirve como etapa rápida de etiquetado dentro de un sistema mayor (por ejemplo, la demo `tinylens/face-attributes`) antes de modelos más costosos.
- Filtrado y organización de archivos multimedia: clasificación automática de colecciones de fotos por género percibido para tareas de catalogación con supervisión humana.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de FairFace (padding 0,25, 10.954 imágenes). Todos los modelos fueron ejecutados por el autor sobre las mismas imágenes, cada uno con su propio preprocesamiento. El split de validación no se usó para entrenamiento ni selección.

| Modelo | Parámetros | Licencia | Accuracy | Macro recall | Peor grupo racial |
|---|---|---|---|---|---|
| tinylens/gender-classifier-small (este) | 2,5M | Apache-2.0 | 92,7 | 92,6 | 87,6 |
| tinylens/gender-classifier-base | 21,6M | Apache-2.0 | 94,0 | 94,1 | 88,0 |
| rizvandwiki/gender-classification | 85,8M | no declarada | 80,2 | 79,2 | 72,4 |
| rizvandwiki/gender-classification-2 | 85,8M | no declarada | 82,7 | 83,4 | 76,4 |
| dima806/fairface_gender_image_detection | 85,8M | Apache-2.0 | 93,5 | 93,4 | 88,9 |

ONNX sobre el mismo split: fp32 92,7; int8 92,5.

Accuracy por grupo racial (etiquetas FairFace):

| Grupo | Accuracy |
|---|---|
| East Asian | 92,6 |
| Indian | 94,1 |
| Black | 87,6 |
| White | 92,3 |
| Middle Eastern | 96,3 |
| Latino_Hispanic | 94,4 |
| Southeast Asian | 92,7 |

Recall por clase:

| Clase | Recall |
|---|---|
| female | 91,5 |
| male | 93,8 |

El autor advierte de que dima806/fairface_gender_image_detection también se ajustó sobre FairFace (el split es in-domain para él) y no se sabe si usó validación para entrenamiento o selección; los modelos de rizvandwiki se entrenaron con datos no documentados, por lo que FairFace es out-of-domain para ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el modelo pesa 2,5 millones de parámetros y procesa lotes pequeños de imágenes de 224x224.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100 o L4. Para desarrollo, RTX 4090, RTX 5070 Ti o inferiores.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU; también se ejecuta en CPU sin problema.
- Opciones de despliegue: `transformers` pipeline, `timm` con `hf-hub:`, `onnxruntime` (servidor o navegador con `onnxruntime-web`), y exportación a otros runtimes ONNX.
- Latencia y throughput: no se publican cifras concretas en la información disponible. Por el tamaño del modelo y la resolución de entrada, se espera latencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU, pero no hay datos medidos oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Accuracy (FairFace val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/gender-classifier-small | 2,5M | imagen 224x224 | 92,7 | Apache-2.0 | Hugging Face, ONNX |
| tinylens/gender-classifier-base | 21,6M | imagen 224x224 | 94,0 | Apache-2.0 | Hugging Face |
| dima806/fairface_gender_image_detection | 85,8M | imagen 224x224 | 93,5 | Apache-2.0 | Hugging Face |
| rizvandwiki/gender-classification-2 | 85,8M | imagen 224x224 | 82,7 | no declarada | Hugging Face |

Frente a dima806, el modelo pierde 0,8 puntos de accuracy (92,7 vs 93,5), 0,8 de macro recall (92,6 vs 93,4) y 1,3 en el peor grupo racial (87,6 vs 88,9), pero usa 34 veces menos parámetros. Frente a los modelos de rizvandwiki, gana más de 10 puntos de accuracy con una trigésima parte de los parámetros, aunque la comparación es desigual porque ellos se entrenaron con datos distintos.

## Limitaciones y advertencias

- Las predicciones son de género binario *percibido* según los anotadores de FairFace, no de identidad de género real. Las identidades no binarias no están representadas.
- La accuracy varía de forma notable entre grupos raciales (del 87,6 % en el grupo Black al 96,3 % en Middle Eastern) y entre condiciones de imagen.
- Entrenado con rostros recortados y mayoritariamente frontales de fotos de Flickr; se espera menor precisión en perfiles, oclusiones fuertes, poca luz, dibujos o recortes distintos del estilo FairFace.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas sistemáticas en subgrupos poco representados.
- El modelo no debe usarse para tomar decisiones sobre personas (contratación, acceso, fuerzas de seguridad, verificación de edad con fines legales). Usos admisibles: analítica agregada con revisión humana, auditoría de datasets e investigación.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero los datos de entrenamiento (FairFace) son CC BY 4.0 y requieren atribución.
- El autor no publica métricas de latencia ni throughput, ni resultados en dominios fuera de FairFace.
- No procesa texto ni otros idiomas: cualquier expectativa multilingüe o conversacional está fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/gender-classifier-small
- Modelo hermano: https://huggingface.co/tinylens/gender-classifier-base
- Demo en navegador: https://huggingface.co/spaces/tinylens/face-attributes
- Código de entrenamiento, evaluación y exportación: https://github.com/DenDen047/agent-earning/tree/main/face_attributes
- Dataset FairFace en Hugging Face: https://huggingface.co/datasets/HuggingFaceM4/FairFace
- Repositorio original de FairFace: https://github.com/joojs/fairface
- Backbone en timm: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k
- Modelo comparable dima806: https://huggingface.co/dima806/fairface_gender_image_detection
- Modelo comparable rizvandwiki: https://huggingface.co/rizvandwiki/gender-classification
