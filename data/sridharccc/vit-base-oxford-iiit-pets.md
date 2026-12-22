# Sridharccc/vit-base-oxford-iiit-pets

## Resumen

`Sridharccc/vit-base-oxford-iiit-pets` es un modelo de clasificación de imágenes basado en un fine-tuning de `google/vit-base-patch16-224`, el Vision Transformer (ViT) de Google con parches de 16x16 píxeles y resolución de entrada de 224x224. Lo publica el usuario Sridharccc en Hugging Face como un experimento de ajuste sobre el dataset Oxford-IIIT Pets, un conjunto de aproximadamente 7.349 imágenes de razas de perros y gatos repartidas en 37 clases.

El modelo resuelve una tarea acotada: clasificar una imagen de mascota en una de las 37 razas del dataset. Es relevante únicamente como referencia práctica de fine-tuning de ViT con la librería `transformers` y el `Trainer`, no como un modelo de propósito general. Con 85,8 millones de parámetros y una licencia Apache 2.0, es ligero y desplegable en hardware modesto, pero su alcance está estrictamente limitado al dominio de razas de mascotas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch size 16, resolución 224x224) |
| Parametros totales | 85.827.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/vit-base-patch16-224`, un Vision Transformer de 12 capas con dimensión oculta de 768, 12 cabezas de atención y 85,8 millones de parámetros. La imagen se divide en parches de 16x16 píxeles (196 parches para entradas de 224x224) que se proyectan linealmente y se procesan como una secuencia con un token de clase para la clasificación final.

El fine-tuning se realizó sobre el dataset `pcuenq/oxford-pets` con los siguientes hiperparámetros: learning rate 0.0003, batch de entrenamiento de 16, batch de evaluación de 8, semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal y 5 épocas (1.850 pasos). Se entrenó con Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. No se documenta el número de tokens de entrenamiento (no aplica en visión) ni si hubo aumento de datos o técnicas adicionales.

## Capacidades

- Clasificación de imágenes de mascotas en 37 razas de perros y gatos (dataset Oxford-IIIT Pets).
- Inferencia de imagen única con pipeline `image-classification` de `transformers`.
- Integración con la API de Hugging Face (`endpoints_compatible`).
- No soporta texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un modelo generativo ni multimodal: no produce descripciones ni responde preguntas sobre la imagen.

## Casos de uso

- Clasificación de razas en una aplicación de identificación de mascotas: el modelo recibe una foto y devuelve las probabilidades sobre las 37 clases del dataset; es adecuado por su tamaño reducido (85,8 M de parámetros) y su precisión de 0,9526 en validación.
- Filtrado automatizado en un sistema de gestión de imágenes de refugios o clínicas veterinarias: etiquetar automáticamente fotos de animales para organizar archivos, aprovechando la inferencia rápida en GPU consumer.
- Prototipado de pipelines de visión en investigación: punto de partida para comparar técnicas de fine-tuning de ViT o para transferir el enfoque a otros datasets de clasificación fina.
- Docencia y demostraciones de `transformers` y `Trainer`: el modelo sirve como ejemplo reproducible de ajuste de un ViT con hiperparámetros documentados y curva de entrenamiento publicada.
- Benchmark interno de despliegue: validar latencia y throughput de ViT-Base en distintos backends (PyTorch, ONNX, TensorRT) antes de escalar a modelos mayores.
- Clasificación en dispositivos con recursos limitados: al ser un ViT-Base, cabe en GPUs de gama media y puede ejecutarse en CPU para lotes pequeños, útil en aplicaciones de borde con baja carga.

## Benchmarks y rendimiento

El autor declara resultados en el conjunto de evaluación del dataset Oxford-IIIT Pets (no se publican resultados en el `model-index`, que aparece vacío). Los datos de la model card son:

| Metrica | Valor |
|---|---|
| Accuracy (evaluación final) | 0,9350 |
| Loss (evaluación final) | 0,2070 |

Evolución por época según la model card:

| Epoca | Training Loss | Validation Loss | Accuracy |
|---|---|---|---|
| 1 | 0,3835 | 0,2594 | 0,9364 |
| 2 | 0,2205 | 0,1867 | 0,9486 |
| 3 | 0,1624 | 0,1688 | 0,9540 |
| 4 | 0,1378 | 0,1605 | 0,9526 |
| 5 | 0,1259 | 0,1593 | 0,9526 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc. no aplican a un modelo de clasificación de imágenes) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 350 MB en FP32 (85,8 M de parámetros x 4 bytes) más el overhead de activaciones, aproximadamente 0,5-1 GB en total para batch pequeño.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y también en CPU para inferencia puntual.
- Cabe en GPU consumer sin problema: sí, en cualquier GPU moderna con 2 GB o más.
- Opciones de despliegue: pipeline de `transformers`, `optimum` (ONNX Runtime), TorchScript, TensorRT; también es compatible con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un ViT-Base, se espera inferencia en decenas de milisegundos por imagen en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sridharccc/vit-base-oxford-iiit-pets | 85,8 M | Imagen 224x224 | Accuracy 0,935-0,953 en Oxford-IIIT Pets | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224 | 85,8 M | Imagen 224x224 | Modelo base preentrenado en ImageNet-21k; sin fine-tuning específico en Oxford Pets | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | Imagen 224x224 | Preentrenado en ImageNet-21k; requiere fine-tuning para la tarea | Apache 2.0 | Hugging Face |
| timm/vit_base_patch16_224 | 85,8 M | Imagen 224x224 | Pesos ImageNet-1k; sin fine-tuning en Oxford Pets | Apache 2.0 | Hugging Face / timm |

La comparativa se limita a variantes del mismo backbone ViT-Base; no se dispone de datos de benchmarks de los modelos alternativos sobre Oxford-IIIT Pets en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica las 37 razas de perros y gatos del dataset Oxford-IIIT Pets; fuera de ese dominio las predicciones no son fiables.
- Riesgo de alucinación de etiquetas: siempre devolverá una de las 37 clases, incluso ante imágenes que no sean mascotas, sin mecanismo de rechazo.
- No es un modelo generativo ni multimodal: no permite descripciones, preguntas ni razonamiento sobre la imagen.
- Sesgos del dataset: Oxford-IIIT Pets tiene una distribución concreta de razas e imágenes; el rendimiento puede degradarse con fotos de otras condiciones de iluminación, ángulo o razas no representadas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no documenta términos adicionales ni garantías; conviene verificar el cumplimiento de la licencia del dataset origen.
- Model card incompleta: las secciones "Model description", "Intended uses & limitations" y "Training and evaluation data" aparecen como "More information needed".
- Sin soporte multilingüe ni de texto: no aplica para tareas de lenguaje.
- El `model-index` no contiene resultados de benchmarks declarados; los únicos datos disponibles son los de la tabla de entrenamiento de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Sridharccc/vit-base-oxford-iiit-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224
- Dataset: https://huggingface.co/datasets/pcuenq/oxford-pets
