# qualcomm/OpenAI-Clip

## Resumen

`qualcomm/OpenAI-Clip` es una exportación optimizada del modelo CLIP de OpenAI (ViT-B/16) publicada por Qualcomm para su despliegue en dispositivos con hardware Qualcomm (Snapdragon, Dragonwing, QCS). CLIP combina un codificador de imagen basado en transformer ViT con un codificador de texto tipo transformer causal, y proyecta ambos a un espacio latente compartido para tareas de aprendizaje zero-shot, clasificación de imagen y búsqueda multimodal texto-imagen.

El repositorio no contiene los pesos originales en formato de entrenamiento, sino artefactos pre-exportados en ONNX, QNN_DLC y TFLITE, compilados y perfilados mediante Qualcomm AI Hub Workbench con QAIRT 2.51. El modelo base tiene 150 millones de parámetros, entrada de imagen de 224x224 y una longitud de contexto de texto de 77 tokens, con un tamaño en coma flotante de 571 MB.

Su relevancia radica en que permite ejecutar CLIP en la NPU de dispositivos móviles y de borde con latencias del orden de 14-34 ms en chipsets Qualcomm de gama alta, lo que habilita clasificación de imagen y recuperación multimodal en local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP: codificador de imagen ViT-B/16 + codificador de texto transformer causal, con proyección a espacio latente compartido |
| Parametros totales | 150M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens (texto) |
| Tipos de cuantizacion | float y w8a16 (según artefacto publicado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (artefactos pre-exportados); pesos PyTorch vía librería ai-hub-models |
| Resolucion de entrada de imagen | 224x224 |
| Tamano en coma flotante | 571 MB |
| Tamano del repositorio | 49.9 GB |
| Runtime / SDK | QAIRT 2.51, ONNX Runtime 1.30.0 |
| Unidad de computo principal | NPU (Qualcomm Hexagon) en la mayoria de configuraciones; CPU en SA8650P y SA8255P |

## Arquitectura y entrenamiento

CLIP (Contrastive Language-Image Pre-Training) emplea un codificador visual ViT-B/16 que procesa parches de 16x16 sobre imágenes de 224x224 y un codificador de texto transformer causal que procesa hasta 77 tokens. Ambos codificadores generan embeddings que se alinean mediante un objetivo contrastivo sobre pares imagen-texto, lo que permite clasificación zero-shot comparando la imagen con descripciones textuales en el espacio latente.

Esta ficha corresponde a la implementación de OpenAI-Clip referenciada en el repositorio oficial de OpenAI y exportada por Qualcomm. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada. La innovación principal de esta versión es la optimización para NPU Qualcomm: compilación con QAIRT, cuantización w8a16 y exportación a ONNX, QNN_DLC y TFLITE con shapes fijos.

## Capacidades

- Clasificación de imagen zero-shot mediante comparación de embeddings imagen-texto.
- Generación de embeddings visuales y textuales en un espacio latente compartido.
- Recuperación multimodal texto-imagen y imagen-texto (búsqueda semántica).
- Codificador de imagen independiente (`image_encoder`) exportado por separado para extracción de características visuales.
- Procesamiento de texto hasta 77 tokens por secuencia.
- Ejecución en NPU de dispositivos Qualcomm con latencias de milisegundos.
- No dispone de generación de texto libre, tool calling, razonamiento multi-paso ni modo thinking; es un modelo de representación multimodal, no un LLM generativo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación de imagen en el dispositivo: usar el modelo para etiquetar imágenes en aplicaciones móviles comparando el embedding visual con una lista de prompts textuales, sin enviar datos a la nube y con latencias de 14-34 ms en NPU.
- Búsqueda semántica en galerías locales: indexar los embeddings de imagen generados por `image_encoder` y recuperar imágenes mediante consultas de texto en el espacio latente compartido.
- Filtrado y moderación de contenido visual: clasificar imágenes en categorías predefinidas mediante prompts textuales para detectar contenido no deseado en pipelines de subida de usuario.
- Asistencia a la accesibilidad: generar descripciones o etiquetas de escenas capturadas por la cámara del dispositivo para aplicaciones de lectura de entorno.
- Automatización industrial en el borde: inspección visual de piezas o productos en dispositivos con chipset Qualcomm, aprovechando la ejecución en NPU y el bajo consumo.
- Clasificación zero-shot con categorías dinámicas: al no requerir reentrenamiento, permite cambiar el conjunto de etiquetas modificando los prompts de texto, útil en aplicaciones con taxonomías variables.
- Extracción de características visuales para modelos downstream: usar `image_encoder` como backbone congelado para tareas de clasificación o detección en dispositivos de borde.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (accuracy, recall, etc.) sobre datasets estándar como ImageNet, COCO o Flickr30k. Sí publica métricas de rendimiento de inferencia por dispositivo y runtime:

| Modelo | Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|---|
| OpenAI-Clip | ONNX | float | QCS8450 | 33.154 | 1 - 704 | NPU |
| OpenAI-Clip | ONNX | float | Dragonwing IQ-X7181 | 26.868 | 295 - 295 | NPU |
| OpenAI-Clip | ONNX | float | Dragonwing Q-8750 | 14.082 | 0 - 757 | NPU |
| OpenAI-Clip | ONNX | w8a16 | QCS8450 | 32.618 | 1 - 706 | NPU |
| OpenAI-Clip | ONNX | w8a16 | Dragonwing IQ-X7181 | 24.433 | 174 - 174 | NPU |
| OpenAI-Clip | ONNX | w8a16 | Dragonwing Q-7790 | 41.12 | 1 - 632 | NPU |
| OpenAI-Clip | ONNX | w8a16 | Dragonwing Q-8750 | 13.874 | 0 - 590 | NPU |
| OpenAI-Clip | QNN_DLC | float | QCS8450 | 33.703 | 0 - 660 | NPU |
| OpenAI-Clip | QNN_DLC | float | Dragonwing IQ-X7181 | 28.3 | 1 - 1 | NPU |
| OpenAI-Clip | QNN_DLC | float | Dragonwing Q-8750 | 14.298 | 0 - 480 | NPU |
| OpenAI-Clip | QNN_DLC | w8a16 | Dragonwing IQ-X7181 | 27.873 | 0 - 0 | NPU |
| OpenAI-Clip | QNN_DLC | w8a16 | Dragonwing Q-8750 | 15.065 | 0 - 561 | NPU |
| OpenAI-Clip | TFLITE | float | SA8650P | 520.632 | 11 - 35 | CPU |
| OpenAI-Clip | TFLITE | float | SA8255P | 520.632 | 11 - 35 | CPU |
| OpenAI-Clip | TFLITE | float | QCS8450 | 34.813 | 0 - 659 | NPU |
| OpenAI-Clip | TFLITE | float | Dragonwing Q-8750 | 16.054 | 0 - 492 | NPU |
| image_encoder | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 5.524 | 0 - 304 | NPU |
| image_encoder | ONNX | float | Snapdragon 8 Elite For Galaxy | 6.982 | 1 - 307 | NPU |
| image_encoder | ONNX | float | Snapdragon X2 Elite | 5.559 | 2 - 2 | NPU |
| image_encoder | ONNX | float | Snapdragon X Elite | 14.065 | 170 - 170 | NPU |
| image_encoder | ONNX | float | Snapdragon 8 Gen 1 | 17.028 | 1 - 451 | NPU |
| image_encoder | ONNX | float | Dragonwing IQ-8275 | 16.305 | 1 - 5 | NPU |
| image_encoder | ONNX | float | Dragonwing QCS8550 (Proxy) | 13.402 | 0 - 194 | NPU |
| image_encoder | ONNX | float | QCS8450 | 17.028 | 1 - 451 | NPU |
| image_encoder | ONNX | float | Dragonwing IQ-9075 | 16.556 | 1 - 5 | NPU |
| image_encoder | ONNX | float | Dragonwing IQ-X7181 | 14.065 | 170 - 170 | NPU |

No se han publicado resultados de benchmarks de precisión en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 571 MB en coma flotante para el modelo completo; en w8a16 el footprint se reduce aproximadamente a la mitad (la memoria pico reportada en NPU oscila entre 0 y 757 MB según chipset y runtime).
- GPU recomendadas: no aplica; el modelo está optimizado para NPU Qualcomm (Hexagon) y CPU. No se proporcionan datos para GPU NVIDIA/AMD.
- Cabe en hardware de borde: sí, en chipsets Qualcomm Snapdragon (8 Gen 1, 8 Elite, X Elite, X2 Elite), Dragonwing (IQ-8275, IQ-9075, IQ-X7181, Q-7790, Q-8750) y QCS (QCS8450, QCS8550).
- Opciones de despliegue: ONNX Runtime (con QAIRT 2.51), QNN_DLC (Qualcomm Neural Network), TFLITE, y exportación personalizada mediante la librería `ai-hub-models` de Qualcomm.
- Latencia: 5.5-17 ms para `image_encoder` en NPU de gama alta; 14-41 ms para el modelo completo en NPU; 520 ms en CPU para SA8650P/SA8255P.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Disponibilidad | Optimizacion de borde |
|---|---|---|---|---|---|
| qualcomm/OpenAI-Clip (ViT-B/16) | 150M | 77 tokens | MIT | Hugging Face (artefactos ONNX/QNN/TFLITE) | Sí, NPU Qualcomm |
| openai/clip-vit-base-patch16 | 150M | 77 tokens | MIT | Hugging Face (PyTorch) | No específica |
| openai/clip-vit-large-patch14 | ~428M | 77 tokens | MIT | Hugging Face (PyTorch) | No específica |
| SigLIP (google/siglip-base-patch16-224) | ~203M | 64 tokens | Apache 2.0 | Hugging Face | No específica |

La diferencia clave frente a las versiones originales de OpenAI y SigLIP es la disponibilidad de artefactos compilados y cuantizados para NPU Qualcomm, con métricas de latencia y memoria por chipset. En precisión zero-shot, la model card no aporta datos comparativos.

## Limitaciones y advertencias

- El modelo es un codificador multimodal, no un generador de texto: no produce respuestas libres ni razonamiento multi-paso.
- Longitud de contexto de texto limitada a 77 tokens, lo que restringe prompts largos y descripciones extensas.
- Los artefactos publicados tienen shapes fijos (224x224 de imagen, 77 tokens de texto); para otras resoluciones o longitudes hay que reexportar con `ai-hub-models`.
- La cuantización w8a16 puede degradar ligeramente la precisión respecto a float; la model card no cuantifica esa pérdida.
- Sesgos conocidos: no se documentan en la información proporcionada, pero CLIP hereda los sesgos de su dataset de entrenamiento original (no detallado aquí).
- Riesgo de alucinación en clasificación zero-shot: las etiquetas textuales mal formuladas producen predicciones erróneas; conviene calibrar prompts.
- Restricciones de licencia: MIT, permite uso comercial con atribución; no obstante, los artefactos QNN_DLC y TFLITE pueden estar sujetos a los términos de Qualcomm AI Hub y QAIRT.
- El repositorio ocupa 49.9 GB por incluir múltiples artefactos por runtime y chipset; no es necesario descargarlo completo para usar una configuración concreta.
- Idiomas soportados no disponibles: el comportamiento multilingüe del codificador de texto no está documentado en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/OpenAI-Clip
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/openai_clip
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio ai-hub-models (OpenAI-Clip): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/openai_clip
- Implementación original de OpenAI CLIP: https://github.com/openai/CLIP/
- Paper CLIP (arXiv:2103.00020): https://arxiv.org/abs/2103.00020
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
