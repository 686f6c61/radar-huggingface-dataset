# obuladinnesai/claim-photo-integrity-detector-v1

## Resumen

Claim Photo Integrity Detector v1 es un clasificador de imágenes binario desarrollado por el usuario obuladinnesai que distingue entre fotografías auténticas de cámara y imágenes sintéticas generadas por IA. Está construido a partir de un Vision Transformer `google/vit-base-patch16-224` fine-tuneado con una cabeza de clasificación de dos clases, y está orientado específicamente a flujos de trabajo de siniestros de seguros: verificar la integridad de una foto antes de evaluar daños o predecir pérdida total (triaje FNOL con enfoque trust-first).

El modelo resuelve un problema acotado pero relevante en la industria aseguradora: la creciente llegada de imágenes generadas por modelos de difusión en reclamaciones. Con 85,8 millones de parámetros y un repo de 0,3 GB, es un modelo ligero y desplegable en infraestructura modesta. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Es relevante ahora porque los generadores de imagen han alcanzado un realismo que compromete la verificación manual de fotos en siniestros, y este checkpoint ofrece una primera línea de defensa automatizada. No obstante, su propia model card advierte que la v1 se entrenó con escenas generales, no con fotos de daños, y que existe una v2 especializada en preparación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224), `google/vit-base-patch16-224` con cabeza de clasificación de 2 clases |
| Parametros totales | 85.800.194 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | no disponible (clasificación de imagen, sin salida textual multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo ViT-Base con parches de 16x16 y resolución de entrada 224x224, partiendo del checkpoint preentrenado `google/vit-base-patch16-224`. Sobre la representación del token CLS se añade una cabeza de clasificación de dos clases que produce las etiquetas `real` y `ai_generated`. El tamaño total de 85,8 millones de parámetros es coherente con la configuración estándar de ViT-Base.

El fine-tuning se realizó sobre un subconjunto balanceado del dataset `Rajarshi-Roy-research/Defactify_Image_Dataset`, compuesto por fotos reales de MS-COCO frente a imágenes generadas por SD 2.1, SDXL, SD 3, DALL-E 3 y Midjourney v6. La model card remite al script de entrenamiento para la configuración exacta y las métricas, pero no se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un clasificador de este tipo). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación binaria de imágenes: distingue entre fotografía auténtica de cámara (`real`) e imagen generada por IA (`ai_generated`).
- Detección de imágenes sintéticas procedentes de generadores de difusión contemporáneos al entrenamiento (SD 2.1, SDXL, SD 3, DALL-E 3, Midjourney v6).
- Integración sencilla mediante `transformers.pipeline("image-classification")`.
- Salida con puntuaciones de confianza por clase, apta para umbrales configurables en producción.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de modo thinking.
- No procesa audio ni vídeo; únicamente imágenes.

## Casos de uso

- Triaje de siniestros en seguros (FNOL): el modelo actúa como filtro previo que marca fotos sospechosas de ser sintéticas antes de que un ajustador humano evalúe daños, reduciendo el riesgo de reclamaciones fraudulentas generadas con IA.
- Verificación de integridad documental en reclamaciones: integrado en el pipeline de recepción de fotos, permite etiquetar automáticamente cada imagen como auténtica o generada y derivar las dudosas a revisión manual.
- Automatización de colas de revisión: con 85,8 M de parámetros y 0,3 GB de pesos, puede desplegarse en CPU o GPU de gama baja para clasificar lotes de fotos en segundos, priorizando las que requieren inspección humana.
- Detección de imágenes sintéticas en peritajes de daños: aunque la v1 no está especializada en fotos de daños, puede usarse como señal complementaria dentro de un flujo más amplio que incluya el modelo v9 de localización de manipulaciones del mismo autor.
- Auditoría de datasets de imágenes: útil para equipos que construyen datasets de siniestros y necesitan filtrar imágenes generadas por IA que se hayan colado en la recolección.
- Prototipado rápido de sistemas antifraude: gracias a la licencia Apache 2.0 y a la simplicidad de la API de `transformers`, sirve para validar la viabilidad de un detector de imágenes sintéticas antes de invertir en modelos especializados.
- Filtrado en plataformas de contenido: cualquier sistema que reciba imágenes de usuarios y necesite una primera señal de autenticidad puede emplear este clasificador como capa de cribado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al script de entrenamiento para las métricas exactas, pero no se incluyen cifras de precisión, recall, F1 ni comparaciones con otros detectores en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (85,8 M de parámetros, ~0,34 GB de pesos); en fp16 o int8 se reduce a ~0,17 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobradamente suficiente; también funciona en CPU para lotes pequeños.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline de image-classification), ONNX Runtime, TorchScript, o servidores de inferencia como TorchServe; no se documenta soporte específico para vLLM, llama.cpp u Ollama (herramientas orientadas a LLM, no a clasificadores de imagen).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Claim Photo Integrity Detector v1 | 85,8 M | Imagen 224x224 | Clasificación real vs IA | Apache 2.0 | Hugging Face |
| Car Damage Photo Integrity v9 (mismo autor) | no disponible | no disponible | Localización de manipulaciones en fotos de daños | no disponible | Hugging Face |
| Detectores genéricos de deepfake basados en ViT/CNN | variable | variable | Detección de imágenes sintéticas | variable | múltiples repositorios |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, tarea y licencia; no se han publicado métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La v1 se entrenó con escenas generales, no con fotos de daños de siniestros; el autor anuncia una v2 especializada en fotos de reclamaciones reales frente a manipuladas.
- Como todo detector de imágenes IA, la precisión se degrada frente a generadores más recientes que los presentes en los datos de entrenamiento (SD 2.1, SDXL, SD 3, DALL-E 3, Midjourney v6).
- No constituye prueba legal de fraude; la model card lo describe explícitamente como una señal de triaje para ajustadores humanos.
- Riesgo de falsos positivos y falsos negativos no cuantificado en la información disponible.
- No se documentan sesgos conocidos por tipo de escena, iluminación, resolución o procedencia geográfica de las imágenes.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad de validar el modelo en su dominio concreto antes de producción.
- Sin soporte de texto, audio ni vídeo; su ámbito es exclusivamente la clasificación de imágenes estáticas.
- El repositorio tiene 51 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obuladinnesai/claim-photo-integrity-detector-v1
- Modelo v9 de localización de manipulaciones (mismo autor): https://huggingface.co/obuladinnesai/car-damage-photo-integrity-v9
- Repositorio del toolkit: https://github.com/saiobuladinne/claim-photo-toolkit
- Dataset de entrenamiento: https://huggingface.co/datasets/Rajarshi-Roy-research/Defactify_Image_Dataset
- Modelo base: https://huggingface.co/google/vit-base-patch16-224
- API de descargas: https://huggingface.co/api/models/obuladinnesai/claim-photo-integrity-detector-v1?expand[]=downloadsAllTime
