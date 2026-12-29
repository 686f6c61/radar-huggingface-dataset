# shadow-cann/hispark-modelzoo-facenet

## Resumen

FaceNet es un modelo de reconocimiento facial y extracción de características basado en una red neuronal convolucional profunda que opera de extremo a extremo. Desarrollado originalmente por Google (Florian Schroff, Dmitry Kalenichenko y James Philbin) y aquí redistribuido como parte del catálogo de modelos de HiSilicon (HiSpark ModelZoo), transforma una imagen de rostro de 160 x 160 píxeles en un vector de embedding compacto de dimensión fija, entrenado con pérdida de triplas (Triplet Loss).

La relevancia de esta ficha concreta radica en que el repositorio no distribuye pesos PyTorch genéricos, sino modelos compilados (formato `.om`, modelo offline de Ascend/HiSilicon) optimizados para las NPU Hi3403V100 (SVP_NNN y NNN) y Hi3516CV610 de HiSilicon, con soporte para OpenHarmony y Linux. El modelo ocupa 23,469 millones de parámetros y computa 2,854 GFLOPs por inferencia, lo que lo sitúa en la gama de modelos de visión de borde (edge AI) destinados a identificación y verificación en dispositivos con recursos limitados.

El repositorio indica explícitamente que los ficheros están destinados únicamente a fines de aprendizaje y evaluación («该模型仅供学习»), por lo que no debe considerarse un artefacto listo para producción sin revisión de licencia y validación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN profunda (tipo Inception-ResNet según el linaje estándar de FaceNet; no se detalla en la model card del repositorio) |
| Parámetros totales | 23,469 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 160 x 160) |
| Tipos de cuantización | FP16, A16W8, A8W8 (versiones `.om` compiladas para NPU) |
| Idiomas soportados | zh (etiqueta del repo; el modelo no procesa texto, la etiqueta refleja el idioma de la documentación) |
| Licencia | no disponible en la model card; se referencia la licencia de facenet-pytorch en el repositorio upstream |
| Formato de pesos | Modelos compilados `.om` (offline model HiSilicon); no se publican pesos safetensors/GGUF/PyTorch |

## Arquitectura y entrenamiento

FaceNet es una red convolucional profunda que mapea directamente una imagen facial a un vector de embedding de dimensión fija (típicamente 128 dimensiones en el diseño original). El entrenamiento se realiza con Triplet Loss: se muestrea un ancla, un positivo de la misma identidad y un negativo de identidad distinta, y se optimiza para que la distancia intra-clase sea menor que la distancia inter-clase con un margen. Esto permite tanto verificación (¿son la misma persona?) como identificación y recuperación por similitud.

La model card del repositorio no detalla el número de tokens de entrenamiento (no aplicable), la composición del dataset de entrenamiento ni si hubo etapas de ajuste adicionales. Los ficheros compilados sugieren que las variantes para Hi3516CV610 se entrenaron o evaluaron sobre VGGFace2 (el nombre del fichero incluye `vggface2`), pero no se aportan métricas ni hiperparámetros. No se menciona RLHF, DPO ni innovaciones como decodificación especulativa o atención lineal, por lo que se tratan como no disponibles.

## Capacidades

- Extracción de embeddings faciales de 160 x 160 píxeles en un vector de dimensión fija.
- Verificación de identidad (comparación uno a uno mediante distancia entre embeddings).
- Identificación y recuperación de rostros (comparación uno a muchos por similitud).
- Reconocimiento facial de extremo a extremo sin etapas manuales de detección de características.
- Ejecución en NPU HiSilicon (Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610) con modelos compilados.
- Soporte de sistemas OpenHarmony y Linux.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multilingües de texto (es un modelo puramente de visión).

## Casos de uso

- Verificación de identidad en dispositivos de acceso: el sistema compara el embedding de una captura en vivo con el embedding de referencia y acepta o rechaza según un umbral de distancia, ejecutando todo en la NPU Hi3516CV610 de una cerradura inteligente.
- Control de acceso en edificios con OpenHarmony: los terminales basados en Hi3403V100 ejecutan el modelo `.om` en local para abrir tornos sin enviar imágenes a la nube, reduciendo latencia y exposición de datos biométricos.
- Recuperación de personas en bases de datos de videos de vigilancia: se indexan los embeddings de fotogramas clave y se consulta por similitud para localizar apariciones de un individuo en archivos históricos.
- Agrupación de álbumes fotográficos: el modelo agrupa automáticamente caras similares en un dispositivo de borde, permitiendo etiquetar personas sin subir fotos a servidores externos.
- Autenticación en aplicaciones de banca o servicios públicos sobre Linux embebido: se usa verificación 1:1 con umbral calibrado para confirmar la identidad del usuario en terminales de bajo consumo.
- Validación de identidad en kioscos de registro: se compara la foto del documento con una captura en vivo para detectar suplantaciones mediante la distancia entre embeddings.
- Prototipado e investigación educativa: al ser un modelo «solo para aprendizaje», sirve para estudiar el pipeline completo de compilación PyTorch → `.om` y evaluar cuantizaciones A16W8/A8W8 en placas HiSilicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU HiSilicon Hi3403V100 (variantes SVP_NNN y NNN) y Hi3516CV610. No se documenta ejecución en GPU convencional (NVIDIA, AMD) ni en CPU genérica, aunque podría requerir conversión adicional.
- VRAM/memoria: no disponible. El repositorio ocupa 0,2 GB en total, lo que acota el tamaño de los artefactos compilados, pero no se publica la memoria de trabajo en inferencia.
- GPU recomendadas: no disponibles; el diseño está orientado a NPU HiSilicon, no a GPU de servidor.
- Compatibilidad con GPU de consumo: no disponible; no se indica soporte para RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: ejecución mediante los modelos `.om` compilados en el entorno HiSilicon (HiSpark/OpenHarmony/Linux). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no aplicables a este modelo).
- Latencia y throughput estimados: no disponibles. El coste computacional de 2,854 GFLOPs por inferencia permite estimar que es adecuado para tiempo real en NPU de borde, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FaceNet (este repo, HiSpark) | 23,469 M | Imagen 160 x 160 | FP16, A16W8, A8W8 (`.om`) | no disponible (referencia a facenet-pytorch) | Repositorio HF y GitCode HiSpark |
| facenet-pytorch (upstream) | ~23,5 M (Inception-ResNet-v1) | Imagen 160 x 160 | PyTorch FP32/FP16 | MIT (según LICENSE.md referenciado) | GitHub / PyPI |
| ArcFace (reconocimiento facial) | ~43,6 M (ResNet-50) | Imagen 112 x 112 | PyTorch / ONNX | distinta según implementación | Varios repositorios |
| InsightFace (modelos varios) | variable (desde ~1 M) | 112 x 112 | ONNX, RKNN | MIT en su mayoría | GitHub |

La comparación con ArcFace e InsightFace es aproximada: no se dispone de benchmarks del repositorio para contrastar precisión (verificación LFW, por ejemplo) ni de las condiciones de entrenamiento de cada alternativa.

## Limitaciones y advertencias

- Licencia no disponible en la model card; el repositorio referencia la licencia de facenet-pytorch (MIT) pero no confirma que los artefactos `.om` redistribuidos queden cubiertos por ella. Verificar antes de uso comercial.
- La model card afirma explícitamente que el modelo es «solo para aprendizaje» (仅供学习), por lo que no debe desplegarse en producción sin revisión legal y técnica.
- Sesgos conocidos: no hay evaluación publicada sobre sesgos por etnia, género o edad; los modelos FaceNet originales muestran disparidades de precisión entre demografías, pero no se aportan datos para esta versión.
- Riesgo de alucinación: no aplica como modelo de lenguaje; el riesgo equivalente es el de falsos positivos/negativos en la comparación de embeddings, que depende del umbral elegido y no está calibrado en la documentación.
- Limitaciones de contexto o idioma: la entrada es una imagen 160 x 160; no se documenta el pipeline de detección y alineación facial previo, que es crítico para el rendimiento del modelo. La etiqueta de idioma `zh` se refiere a la documentación, no a capacidades del modelo.
- El repositorio mide 0,2 GB y contiene tres ficheros `.om` compilados; no se distribuyen pesos originales en PyTorch, lo que dificulta la reproducción y el ajuste fino.
- No se publican métricas de precisión, por lo que no es posible establecer umbrales de confianza sin evaluación propia.
- Es un modelo espejo (mirror) creado desde un portal de HiSilicon; puede contener ficheros con nombres en chino y metadatos inconsistentes.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-facenet
- Portal card (metadata mirror): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lrhfs3dh2000
- Repositorio upstream HiSpark ModelZoo: https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/recognition/FaceNet
- Referencia de licencia (facenet-pytorch): https://github.com/timesler/facenet-pytorch/blob/master/LICENSE.md
