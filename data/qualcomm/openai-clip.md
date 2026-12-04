# qualcomm/OpenAI-Clip

## Resumen

OpenAI-Clip es una exportación optimizada del modelo CLIP (Contrastive Language-Image Pre-Training) original de OpenAI, publicada por Qualcomm para su despliegue en dispositivos con hardware Snapdragon y otros chipsets de la compañía. CLIP combina un codificador visual basado en un transformer tipo ViT y un codificador de texto basado en un modelo de lenguaje causal, lo que permite obtener representaciones conjuntas de imagen y texto útiles para tareas de clasificación y aprendizaje zero-shot.

El checkpoint empleado es ViT-B/16, con 150 millones de parámetros y una resolución de entrada de 224x224 píxeles. El contexto de texto está limitado a 77 tokens. Qualcomm distribuye los pesos ya exportados a formatos ONNX, QNN_DLC y TFLITE, además de ofrecer la librería AI Hub Models para reexportar con configuraciones personalizadas.

La relevancia de esta ficha radica en que no se trata del modelo CLIP original entrenado por OpenAI, sino de una versión empaquetada y cuantizada (float y w8a16) para ejecución eficiente en NPU de dispositivos móviles y edge. Esto lo hace adecuado para aplicaciones de visión por computador en tiempo real sobre hardware Qualcomm, con latencias de inferencia del orden de 14 a 34 milisegundos según el chipset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP: codificador visual ViT-B/16 + codificador de texto transformer causal |
| Parametros totales | 150M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens (texto) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE; repositorio en PyTorch |
| Resolucion de imagen | 224x224 |
| Tamano del modelo (float) | 571 MB |
| Tamano del repositorio | 49.9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP original: un codificador de imagen ViT-B/16 que procesa parches de 16x16 sobre imágenes de 224x224, y un codificador de texto basado en un transformer causal con contexto máximo de 77 tokens. Ambos codificadores proyectan sus salidas a un espacio latente compartido, lo que permite calcular similitudes imagen-texto y realizar clasificación zero-shot mediante prompts textuales.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens utilizados, ni si hubo etapas de RLHF o DPO. Qualcomm no ha reentrenado el modelo: su aportación consiste en la exportación, compilación y perfilado sobre Qualcomm AI Hub Workbench, con cuantización w8a16 y optimización para NPU. La innovación técnica destacable es el pipeline de despliegue multi-runtime (ONNX Runtime, QNN y TFLite) con métricas de latencia y memoria pico publicadas por chipset.

## Capacidades

- Clasificación de imágenes, incluida clasificación zero-shot mediante descripciones textuales.
- Generación de embeddings conjuntos de imagen y texto para búsqueda y recuperación multimodal.
- Emparejamiento imagen-texto (image-text matching) y cálculo de similitud semántica.
- Inferencia optimizada en NPU de chipsets Qualcomm (Snapdragon, Dragonwing, QCS, SA).
- Ejecución con cuantización w8a16 para reducir huella de memoria.
- Exportación a múltiples runtimes: ONNX, QNN_DLC y TFLITE.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo de representación, no un LLM generativo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles: el modelo puede etiquetar imágenes en el dispositivo con latencias de 14 a 34 ms en NPU, adecuado para apps de galería o cámara que necesitan categorización en tiempo real sin enviar datos a la nube.
- Búsqueda visual por texto: generar embeddings de imágenes y consultas textuales para implementar búsqueda semántica dentro de una app, aprovechando el espacio latente compartido de CLIP.
- Moderación de contenido en edge: clasificar imágenes subidas por usuarios contra categorías predefinidas mediante prompts textuales, con inferencia local que evita costes de servidor.
- Asistencia a personas con discapacidad visual: describir o clasificar escenas capturadas por la cámara del móvil usando zero-shot, con la ventaja de ejecutarse íntegramente en el dispositivo.
- Automatización industrial con cámaras: clasificación de defectos o categorías de producto en dispositivos con chipsets Qualcomm (QCS8450, SA8650P), donde la latencia de 26 ms permite inspección en línea.
- Sistemas de recomendación visual: extraer embeddings de imágenes de catálogo para similitud y agrupación, ejecutables en el propio dispositivo o en servidores con aceleradores Qualcomm.
- Filtrado y organización de fotos en wearables y cámaras inteligentes: el modelo cabe en configuraciones de memoria pico inferiores a 700 MB, compatible con hardware embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, ImageNet, etc.) en la información disponible. Sí se publican métricas de latencia y memoria pico por chipset y runtime:

| Runtime | Precision | Chipset | Latencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Gen 3 Mobile | 18.48 | 1 - 713 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 3 Mobile | 16.901 | 0 - 699 | NPU |
| ONNX | float | Dragonwing Q-8750 | 14.082 | 0 - 757 | NPU |
| ONNX | w8a16 | Dragonwing Q-8750 | 13.874 | 0 - 590 | NPU |
| QNN_DLC | float | Dragonwing Q-8750 | 14.298 | 0 - 480 | NPU |
| QNN_DLC | w8a16 | Dragonwing Q-8750 | 15.065 | 0 - 561 | NPU |
| TFLITE | float | Snapdragon 8 Gen 3 Mobile | 21.145 | 0 - 689 | NPU |
| TFLITE | float | SA8650P | 520.632 | 11 - 35 | CPU |

## Requisitos de hardware

- VRAM/memoria: el modelo float ocupa 571 MB de pesos; la memoria pico medida en NPU oscila entre 480 y 757 MB según chipset y runtime. La variante w8a16 reduce la memoria pico hasta unos 561-590 MB en los chipsets medidos.
- GPU recomendadas: no aplica en el contexto de Qualcomm; el modelo está optimizado para NPU de chipsets Snapdragon 8 Gen 3, Snapdragon 8 Elite, Dragonwing Q-8750, QCS8450, SA8650P, SA8255P e IQ-X7181.
- Cabe en hardware móvil y edge: sí, en los chipsets Qualcomm listados; no está pensado para GPU de escritorio (A100, H100, RTX 4090), aunque los pesos ONNX podrían ejecutarse en otras plataformas sin las optimizaciones de NPU.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm AI Engine Direct (QAIRT 2.51) con QNN_DLC, y TFLite. La librería AI Hub Models permite reexportar con pesos personalizados y formas de entrada propias.
- Latencia: entre 13.9 y 34.8 ms en NPU según chipset y precisión; en CPU (SA8650P con TFLITE float) sube a 520 ms, lo que evidencia la dependencia de la NPU para tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| qualcomm/OpenAI-Clip (ViT-B/16) | 150M | 77 tokens | MIT | Hugging Face + Qualcomm AI Hub | CLIP optimizado para NPU Qualcomm |
| CLIP ViT-B/16 original (OpenAI) | 150M | 77 tokens | MIT | GitHub openai/CLIP | Pesos PyTorch sin optimizar |
| CLIP ViT-L/14 (OpenAI) | ~428M | 77 tokens | MIT | GitHub openai/CLIP | Mayor precisión, más coste computacional |
| SigLIP (Google) | variable (Base ~203M) | variable | Apache 2.0 | Hugging Face | Alternativa multimodal con sigmoid loss |

La comparativa se limita a modelos de la misma familia o tarea (embedding imagen-texto); no se dispone de datos de precisión comparada en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni razona; solo genera embeddings y puntuaciones de similitud.
- Contexto de texto muy corto (77 tokens), lo que limita prompts descriptivos largos.
- Resolución de imagen fija de 224x224; puede perder detalle en imágenes de alta resolución sin preprocesado adecuado.
- Riesgo de sesgos heredados del dataset de entrenamiento original de CLIP (no documentado en esta ficha); CLIP es conocido por sesgos de género, raza y cultura, aunque no se detallan aquí.
- Riesgo de alucinación en clasificación zero-shot: las etiquetas textuales mal formuladas producen predicciones erróneas.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base de OpenAI y de los assets descargados desde Qualcomm AI Hub.
- El repositorio de 49.9 GB incluye múltiples exportaciones; no todo ese tamaño corresponde a un único conjunto de pesos desplegable.
- Las latencias publicadas dependen de versiones concretas de SDK (QAIRT 2.51, ONNX Runtime 1.30.0) y pueden variar con actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/OpenAI-Clip
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/openai_clip
- Repositorio AI Hub Models en GitHub: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/openai_clip
- Implementación original de CLIP en OpenAI: https://github.com/openai/CLIP/
- Paper de CLIP (arXiv:2103.00020): https://arxiv.org/abs/2103.00020
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro en Qualcomm: https://myaccount.qualcomm.com/signup
