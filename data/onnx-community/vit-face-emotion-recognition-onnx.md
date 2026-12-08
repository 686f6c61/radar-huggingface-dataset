# onnx-community/vit-face-emotion-recognition-ONNX

## Resumen

`onnx-community/vit-face-emotion-recognition-ONNX` es la version ONNX del modelo `jihedjabnoun/vit-face-emotion-recognition`, un Vision Transformer afinado para clasificar expresiones faciales en siete emociones: ira, disgusto, miedo, felicidad, neutral, tristeza y sorpresa. El modelo original lo desarrollo Jihed Jabnoun y esta pensado para ejecutarse en el navegador o en entornos JavaScript mediante Transformers.js, lo que lo convierte en una opcion practica para aplicaciones web de analisis de emociones en tiempo real.

La arquitectura parte de `google/vit-base-patch16-224`, un ViT base con parches de 16x16 y resolucion de entrada de 224x224, reentrenado sobre una combinacion de cuatro corpus publicos de reconocimiento de emociones (EmoSet, FER2013, RAF-DB y RAVDESS). El resultado es un clasificador de imagen de un solo paso, sin generacion de texto, con un peso de repositorio de aproximadamente 0,8 GB.

Su relevancia actual radica en la conversion a ONNX y la integracion con Transformers.js: permite desplegar inferencia de vision en el cliente sin backend Python, con licencia Apache 2.0 y sin restricciones de uso comercial. Es un modelo especializado, no un modelo de proposito general, y debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), base `google/vit-base-patch16-224` |
| Parametros totales | no disponible (el modelo base ViT-B/16 ronda los 86 M, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagen; entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | no aplica (imagen); la model card declara `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 0,8 GB); modelo base en PyTorch/safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT de tipo encoder puro: divide la imagen en parches de 16x16, los proyecta a embeddings, anade codificacion posicional y pasa la secuencia por bloques de atencion multi-cabeza. La cabeza de clasificacion produce siete logits, uno por emocion. No hay decoder ni generacion autoregresiva; la salida es una distribucion softmax sobre las siete clases.

El entrenamiento se realizo sobre 61.743 imagenes de entrenamiento y 10.909 de validacion, agregando EmoSet (21.420/3.780), FER2013 (24.038/4.235), RAF-DB (13.038/2.301) y RAVDESS (3.247/593). Se uso AdamW con learning rate 2e-5, batch 16, 4 epocas, weight decay 0.01 y 500 pasos de warmup, sobre una NVIDIA Tesla T4 en aproximadamente 2,5 horas. La distribucion de clases esta desbalanceada: felicidad concentra 14.395 imagenes frente a 3.760 de disgusto. No se documenta uso de RLHF ni DPO, algo esperable en un clasificador. La conversion a ONNX se hizo de forma automatica mediante el Space `onnx-community/convert-to-onnx`.

## Capacidades

- Clasificacion de imagenes de rostro en siete emociones: Anger, Disgust, Fear, Happiness, Neutral, Sadness, Surprise.
- Salida de probabilidades por clase (softmax) para umbralizar o combinar con logica de negocio.
- Inferencia en navegador y en Node.js via Transformers.js, sin backend Python.
- Ejecucion sobre ONNX Runtime (CPU o aceleracion WebGPU/WASM segun el runtime).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es multimodal generativo: no genera texto, audio ni descripciones.
- Capacidades multilingues no aplicables; la tarea es puramente visual.

## Casos de uso

- Analisis de experiencia de usuario en aplicaciones web: capturar fotogramas de la webcam y clasificar la emocion dominante en el cliente con Transformers.js, sin enviar imagenes al servidor y reduciendo coste y latencia.
- Moderacion de contenido en plataformas de video: prefiltrar clips donde aparezcan expresiones de miedo o ira para revision humana posterior, usando el modelo como primer nivel de triaje.
- Investigacion en psicologia y HCI: etiquetar corpus de expresiones faciales de forma automatica y comparar la distribucion emocional entre cohortes, con la ventaja de ejecutarse localmente y preservar la privacidad de los sujetos.
- Demos educativas de vision por computador: ejemplo didactico de pipeline `image-classification` en Transformers.js, con inferencia en el navegador y sin dependencias de servidor.
- Prototipado rapido de interfaces adaptativas: ajustar la UI (musica, tema, recomendaciones) segun la emocion detectada en una sesion de fotos o video corto.
- Automatizacion de etiquetado en pipelines de datos: clasificar lotes de imagenes de rostros para construir datasets de entrenamiento o validacion de otros modelos, aprovechando la licencia Apache 2.0.
- Filtrado en herramientas de accesibilidad: detectar expresiones de frustracion o confusion en sesiones de uso y disparar ayudas contextuales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Accuracy | 0,8295 |
| Macro F1-Score | 0,8251 |
| Macro Precision | 0,8288 |
| Macro Recall | 0,8222 |

Rendimiento por emocion (conjunto de validacion, 10.909 imagenes):

| Emocion | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| Anger | 0,827 | 0,799 | 0,813 | 1570 |
| Disgust | 0,869 | 0,835 | 0,852 | 629 |
| Fear | 0,786 | 0,743 | 0,764 | 1374 |
| Happiness | 0,926 | 0,914 | 0,920 | 2579 |
| Neutral | 0,767 | 0,820 | 0,793 | 1738 |
| Sadness | 0,760 | 0,798 | 0,779 | 1851 |
| Surprise | 0,867 | 0,846 | 0,856 | 1168 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo ONNX (0,8 GB) y la arquitectura ViT-B/16, el modelo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; A100, H100, RTX 4090, RTX 3060 o superiores son mas que suficientes.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050 y similares; tambien ejecuta en CPU.
- Opciones de despliegue: Transformers.js (navegador/Node), ONNX Runtime, y el modelo base en PyTorch con `transformers` (`ViTForImageClassification`).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del runtime (WASM, WebGPU, CUDA) y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit-face-emotion-recognition-ONNX (este) | no disponible (ViT-B/16) | 224x224 px | Accuracy 0,8295, macro F1 0,8251 | Apache 2.0 | ONNX + Transformers.js |
| jihedjabnoun/vit-face-emotion-recognition | no disponible (ViT-B/16) | 224x224 px | mismos resultados declarados | Apache 2.0 | PyTorch/safetensors |
| Otros clasificadores FER publicos (p. ej. basados en ResNet o EfficientNet) | variable | variable | no disponible | variable | variable |

No se dispone de datos verificables de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Sesgos heredados de los datasets de entrenamiento (EmoSet, FER2013, RAF-DB, RAVDESS); el rendimiento puede variar entre grupos demograficos.
- El desbalance de clases (felicidad 14.395 vs. disgusto 3.760) puede sesgar las predicciones hacia clases mayoritarias.
- Riesgo de confusion entre emociones sutiles o ambiguas: fear (F1 0,764) y sadness (F1 0,779) son las clases con peor rendimiento.
- Requiere imagenes claras, con el rostro prominente y en color RGB; no esta disenado para rostros pequenos, ocluidos o de perfil.
- La model card advierte explicitamente contra su uso en vigilancia o monitorizacion sin consentimiento.
- Implicaciones de privacidad al procesar imagenes faciales; conviene ejecutar en local o en el cliente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.
- No es un modelo generativo: no debe esperarse razonamiento, texto ni capacidades de agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onnx-community/vit-face-emotion-recognition-ONNX
- Modelo base: https://huggingface.co/jihedjabnoun/vit-face-emotion-recognition
- Space de conversion a ONNX: https://huggingface.co/spaces/onnx-community/convert-to-onnx
- Documentacion del pipeline `image-classification` en Transformers.js: https://huggingface.co/docs/transformers.js/api/pipelines#module_pipelines.ImageClassificationPipeline
- Modelo base de arquitectura: https://huggingface.co/google/vit-base-patch16-224
