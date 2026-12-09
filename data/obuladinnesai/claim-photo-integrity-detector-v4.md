# obuladinnesai/claim-photo-integrity-detector-v4

## Resumen

Claim Photo Integrity Detector v4 es un clasificador de imágenes basado en Vision Transformer (ViT) desarrollado por el usuario obuladinnesai, orientado a la detección de fotografías generadas por IA o manipuladas en el contexto de tramitación de siniestros de seguros. El modelo no genera texto ni razona: recibe una imagen y devuelve una clasificación binaria o probabilística sobre su integridad, actuando como señal de triaje para que un revisor humano decida si una foto adjunta a una reclamación es auténtica o sintética.

La versión v4 corrige un fallo de la v3: al no incluir rostros humanos fotorrealistas generados por IA en su conjunto de datos de ejemplos falsos, la v3 había aprendido el atajo "persona = real" y dejaba pasar retratos sintéticos con una tasa del 91,83 % clasificados como reales. La v4 incorpora unos 5.000 rostros generados (2.500 de StyleGAN y 2.500 de difusión) para cubrir tanto generadores GAN como de difusión, y añade unos cientos de caras IA al conjunto de validación para que las métricas midan de verdad la detección de rostros.

Con 85,8 millones de parámetros y un repositorio de 0,3 GB, es un modelo ligero que puede ejecutarse en CPU o en GPUs de consumo, lo que lo hace adecuado para integrarse en pipelines de verificación documental a escala. Su relevancia actual radica en la proliferación de generadores de imagen de alta calidad que facilitan el fraude en reclamaciones de seguros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer (ViT) de aproximadamente 85,8 millones de parámetros, ajustado para clasificación de imágenes. La model card no detalla la configuración exacta del backbone (número de capas, dimensión de embeddings, resolución de entrada o tamaño de parche). El pipeline declarado es `image-classification`.

El entrenamiento parte de la versión v3 y continúa el ajuste fino con un conjunto de datos falsos ampliado: se añadieron unas 5.000 caras generadas por IA, compuestas por 2.500 rostros StyleGAN (procedentes del dataset 140k Real and Fake Faces, espejo en Hugging Face) y 2.500 rostros de difusión (DeepFakeFace, variantes text2img e insight). El objetivo explícito fue cubrir familias de generadores GAN y de difusión, ya que los detectores entrenados solo con una de ellas fallan ante la otra. También se añadieron unos cientos de caras IA al conjunto de validación. Los datasets de referencia son Defactify_Image_Dataset, TheKernel01/140k-Real-and-Fake-Faces y OpenRL/DeepFakeFace.

Se mantiene la aumentación de datos aplicada en el entrenamiento: recompresión JPEG, ruido, desenfoque, variaciones de brillo y contraste, y volteos. La model card no especifica el número de tokens de entrenamiento (no aplica), la composición completa del dataset, ni si se emplearon técnicas de RLHF o DPO (no procede en un clasificador).

## Capacidades

- Clasificación de imágenes para detectar contenido generado por IA o manipulado.
- Detección específica de rostros sintéticos, tanto de generadores GAN (StyleGAN) como de difusión.
- Discriminación entre fotografías reales y sintéticas en el contexto de documentación de siniestros.
- Actúa como señal de triaje binaria o probabilística para revisión humana.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking mode), visión de vídeo ni audio.

## Casos de uso

- Triaje de fotos en reclamaciones de seguros: el modelo clasifica las imágenes adjuntas a un siniestro y marca como sospechosas las que presentan indicios de generación por IA, priorizando la revisión manual de un ajustador.
- Verificación de daños en automóviles: integrado en el flujo de peritaje, permite descartar imágenes sintéticas de daños antes de que un perito dedique tiempo a evaluarlas.
- Detección de retratos sintéticos en documentación de identidad: gracias al entrenamiento específico con StyleGAN y difusión, puede señalar selfies o retratos generados que acompañan a una reclamación.
- Filtrado previo en pipelines de procesamiento documental: al ser un modelo ligero (85,8 M de parámetros), puede ejecutarse como paso previo en lote sobre miles de imágenes antes de pasarlas a modelos más costosos.
- Auditoría de siniestros históricos: permite revisar retroactivamente grandes volúmenes de fotos archivadas para detectar casos en los que se colaron imágenes sintéticas.
- Control de calidad en plataformas de gestión de siniestros: como capa de validación en la subida de imágenes, alertando al usuario o al gestor cuando la foto no supera el umbral de integridad.
- Investigación en detección de deepfakes: sirve como línea base ligera para comparar con detectores más pesados en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una tasa del 91,83 % de caras IA clasificadas como reales en la versión v3, pero no proporciona métricas de precisión, recall, F1 ni AUC para la v4.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para 85,8 M de parámetros; en la práctica, unos pocos cientos de MB con pesos en safetensors.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona correctamente en NVIDIA T4, RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline de Transformers (`pipeline("image-classification")`), integración en servicios con FastAPI o similar; no se documentan opciones específicas para vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Claim Photo Integrity Detector v4 | 85,8 M | no aplica | Clasificación real/falso en seguros | Apache 2.0 | Hugging Face |
| Car Damage Photo Integrity v9 | no disponible | no aplica | Localización de falsificaciones en fotos de daños de coche | no disponible | Hugging Face |
| Detectores genéricos de deepfakes (p. ej. basados en ViT o CNN) | variable | no aplica | Detección de caras sintéticas | variable | variable |

La model card menciona explícitamente el modelo Car Damage Photo Integrity v9 del mismo autor como alternativa para detección de ediciones y mapas de calor de manipulación en fotos de daños de automóvil. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Es una señal de triaje para revisión humana, no una prueba de fraude; no debe usarse como decisión automática.
- La precisión se degrada ante generadores más recientes que los datos de entrenamiento.
- La v3 mostraba un sesgo claro ("persona = real") que la v4 intenta corregir, pero persiste el riesgo de falsos negativos en rostros sintéticos de nuevas familias de generadores.
- Riesgo de alucinación no aplica (no genera texto), pero sí de clasificaciones erróneas con alta confianza.
- No se documentan sesgos demográficos ni de otro tipo en la model card.
- Las licencias de los datasets de entrenamiento deben verificarse antes de uso comercial: 140k es CC y DeepFakeFace es OpenRAIL, según advierte el propio autor.
- El modelo no está pensado para otros dominios fuera de la integridad de fotos en reclamaciones; su uso en contextos distintos no está validado.
- Con solo 38 descargas y 0 likes, la validación comunitaria es mínima.

## Enlaces

- [Hugging Face: obuladinnesai/claim-photo-integrity-detector-v4](https://huggingface.co/obuladinnesai/claim-photo-integrity-detector-v4)
- [API de Hugging Face para métricas de descargas](https://huggingface.co/api/models/obuladinnesai/claim-photo-integrity-detector-v4?expand[]=downloadsAllTime)
- [Repositorio GitHub: claim-photo-toolkit](https://github.com/saiobuladinne/claim-photo-toolkit)
- [Modelo relacionado: Car Damage Photo Integrity v9](https://huggingface.co/obuladinnesai/car-damage-photo-integrity-v9)
- [Dataset: Rajarshi-Roy-research/Defactify_Image_Dataset](https://huggingface.co/datasets/Rajarshi-Roy-research/Defactify_Image_Dataset)
- [Dataset: TheKernel01/140k-Real-and-Fake-Faces](https://huggingface.co/datasets/TheKernel01/140k-Real-and-Fake-Faces)
- [Dataset: OpenRL/DeepFakeFace](https://huggingface.co/datasets/OpenRL/DeepFakeFace)
