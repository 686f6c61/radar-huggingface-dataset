# UWGZQ/ConCor-2-2B

## Resumen
ConCor-2-2B es un modelo multimodal de grounding vision-lenguaje desarrollado por el grupo de investigación RAIVN Lab (Universidad de Washington), con autoría de Ziqi Gao, Jieyu Zhang y colaboradores. Se construye sobre el backbone Qwen3.5-2B y formula el grounding como una correspondencia bidireccional de conceptos: dada una imagen o vídeo junto con su texto asociado, predice el conjunto completo de correspondencias entre fragmentos de texto y aquello a lo que se refieren, sin recibir indicaciones de qué fragmentos deben ser anclados.

La innovación principal de esta segunda versión (ConCor-2) es la extensión respecto a ConCor-1: pasa de imágenes a vídeos y de objetos a acciones. El modelo no genera texto; se ejecuta como un encoder no autorregresivo sobre los tokens visuales, el texto y un conjunto de tokens puente aprendibles: 380 tokens puente de objeto (cada uno con una puntuación, una máscara de texto y una máscara de instancia por fotograma) y 33 tokens puente de acción (con puntuación, máscara de texto y máscara temporal sobre los fotogramas).

Es relevante ahora porque cubre tareas de segmentación referida, segmentación de vocabulario abierto, grounding temporal y segmentación de instancias en vídeo en una única pasada forward, compitiendo con pipelines especializados ad hoc. Con 2.249 millones de parámetros y licencia Apache 2.0, es un checkpoint pequeño frente a modelos de grounding más pesados, aunque su publicación (diciembre de 2026) es todavía muy reciente y apenas tiene tracción en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con tokens puente (backbone Qwen3.5-2B, ejecutado como encoder no autorregresivo) |
| Parámetros totales | 2.249.011.520 (aprox. 2,25 mil millones, según metadatos del Hub) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (vídeo muestreado a 1 fps; número máximo de fotogramas no indicado) |
| Tipos de cuantización | no disponible (backbone en bfloat16 y cabezas de predicción en float32 según la model card) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte del backbone Qwen3.5-2B y lo reutiliza como encoder no autorregresivo sobre tres flujos de entrada: los tokens visuales (imagen o vídeo muestreado a 1 fps), los tokens de texto y un conjunto de tokens puente aprendibles. Cada token puente de objeto (380 en total) actúa como candidato de correspondencia objeto: emite una puntuación de existencia, una máscara sobre los tokens de texto y una máscara de instancia para cada fotograma de entrada. Los 33 tokens puente de acción funcionan de forma análoga, pero su máscara espacial se sustituye por una máscara temporal sobre los fotogramas, de modo que las acciones quedan ancladas a segmentos temporales.

El backbone presenta capas de atención completa y capas de atención lineal, esta última acelerable con `causal-conv1d`; la model card no detalla la proporción ni el detalle de esas capas. El entrenamiento usa el dataset propio UWGZQ/ConCor-2-Data y este checkpoint corresponde al paso 40.000 de un run con un calendario de learning rate que finaliza en el paso 50.000. La model card no indica número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO (probablemente no procede, al no generar texto). Tampoco se documenta cómo se incorpora el módulo visual ni su configuración.

## Capacidades
- Construcción de correspondencias entre texto y vídeo/imagen en una sola pasada forward, sin selección previa de fragmentos a anclar.
- Generación de máscaras de instancia por fotograma a partir de una imagen con caption, una expresión referida o una lista de categorías (segmentación de vocabulario abierto).
- Segmentación referida por expresión («the large brown bear in the foreground»).
- Grounding temporal: segmentación de acciones en vídeo en segmentos de tiempo en segundos.
- Segmentación de instancias de objeto en vídeo y seguimiento implícito a lo largo de la secuencia (máscara tridimensional fotogramas × altura × anchura).
- Clasificación de ausencia: una categoría que no aparece en la imagen no produce correspondencia.
- Funcionamiento como extractor de características (pipeline `image-segmentation`, `feature-extraction` en sus tags).
- No genera texto libre ni mantiene conversación; no está orientado a tool calling ni a agentes.
- No hay soporte multilingüe declarado más allá del inglés.

## Casos de uso
- Anotación automática de vídeos de deporte o acciones humanas: el modelo devuelve objetos con máscaras por fotograma y acciones con segmentos temporales, reduciendo el etiquetado manual de instantáneas y clips.
- Segmentación abierta de vocabulario en catálogos y comercio electrónico: dar una lista de categorías («silla . mesa . lámpara . perro») y obtener las máscaras de las entidades presentes y la ausencia de las que no están en la imagen.
- Generación de máscaras para datos de entrenamiento en pipelines de visión: usar las correspondencias como pseudoetiquetas para tareas de segmentación de instancias, detección referida o grounding temporal.
- Edición guiada por lenguaje sobre imagen y vídeo: la máscara de instancia producida por una expresión referida permite aplicar efectos, desenfoque o reemplazo de fondo a la región exacta que nombra el texto.
- Búsqueda y recuperación de instantes concretos en archivos de vídeo: consultar con una descripción de acción y obtener los segmentos temporales donde sucede, útil para logueo de eventos o análisis de grabaciones.
- Auditar consistentemente groundings de modelos generativos: servir de verificador semántico de que una frase producida por otro modelo corresponde realmente a una región de la imagen.
- Análisis de escenas naturales y vídeos de fauna: anclar nombres de animales y acciones al espacio y al tiempo para estudios de comportamiento o inventario de especies.
- Prototipado de asistentes visuales de baja latencia: con 2,25 mil millones de parámetros cabe en GPU de consumo y se puede ejecutar en entornos de investigación con presupuesto reducido frente a modelos más grandes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no proporciona tablas numéricas y su sección de resultados se remite al repositorio de código.

## Requisitos de hardware
- VRAM estimada: para el backbone en bfloat16 y cabezas en float32, el peso ronda los 4,5-5 GB; el pico de memoria para vídeo a 1 fps y resolución estándar es no disponible en la información proporcionada.
- GPU recomendadas: A100, H100 y GPUs de clase RTX 4090 son adecuadas por el respaldo de Flash Attention 2. En GPU de consumo más modesta con 8-12 GB también puede caber en bfloat16, aunque la model card no publica cifras de consumo.
- Capacidad en GPU de consumo: caber, cabe en GPUs de 8-16 GB de VRAM con el peso en bfloat16; el número de fotogramas de vídeo y su resolución determinan el pico.
- Opciones de despliegue: Hugging Face Transformers 5.3.0 con `trust_remote_code=True` (el repo incluye `configuration_concor.py`, `modeling_concor.py` y `processing_concor.py`); `attn_implementation="flash_attention_2"` con `flash-attn>=2.8.0`; `causal_conv1d>=1.4.0` para aceleración de las capas de atención lineal; `decord` para leer ficheros de vídeo. No se declara compatibilidad con vLLM, llama.cpp u Ollama, y al no ser un modelo generativo no encaja en los pipelines habituales de chat inference.
- Latencia y throughput estimados: no disponible en la información proporcionada; la model card no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConCor-2-2B | 2,25 mil millones | imagen o vídeo (1 fps) + texto | grounding objeto y acción, segmentación referida, temporal | Apache 2.0 | Hub: UWGZQ/ConCor-2-2B |
| ConCor-2-0.8B | no disponible | no disponible | ídem, variante pequeña | no disponible en esta búsqueda | Hub: UWGZQ/ConCor-2-0.8B |
| ConCor-2-4B | no disponible | no disponible | ídem, variante mayor | no disponible en esta búsqueda | Hub: UWGZQ/ConCor-2-4B |
| ConCor-1 | no disponible | imagen + texto | grounding en imagen (sin vídeo ni acciones) | no disponible en esta búsqueda | Hub: UWGZQ/ConCor-1 |
| Qwen3.5-2B (modelo base) | aprox. 2 mil millones | depende de la versión | modelo general multimodal/LLM; no grounding específico | no disponible en esta búsqueda | Hub: Qwen/Qwen3.5-2B |

El resto de comparables de la categoría (p. ej. modelos referidos a grounding como GLIP, GroundingDINO o similares) no aparecen en la información proporcionada, por lo que no se incluyen cifras que no se puedan verificar.

## Limitaciones y advertencias
- Solo inglés: el texto de entrada (captions, expresiones, categorías) debe estar en inglés según los metadatos; otros idiomas no están soportados declaradamente.
- No es un modelo generativo: no produce respuestas en texto, no mantiene diálogo y no aplica a tareas de chat, tool calling ni razonamiento textual.
- Riesgo de alucinación: no aplica en el sentido de generar texto inventado, pero los tokens puente pueden devolver correspondencias con puntuación baja para objetos o acciones ausentes; el uso de umbrales de puntuación no está documentado en la ficha.
- Cobertura del dominio: el modelo está entrenado con el dataset propio UWGZQ/ConCor-2-Data, cuya composición no se documenta; el comportamiento en dominios muy alejados (microscopía, radiología, gráficos sintéticos) es incierto.
- Muestreo de vídeo fijo a 1 fps: acciones muy rápidas o con cambios de estado en menos de un segundo pueden quedar mal segmentadas temporalmente.
- El checkpoint es el paso 40.000 de un calendario de 50.000 pasos, lo que sugiere entrenamiento no finalizado; puede haber degradación de calidad frente al checkpoint final.
- Número máximo de fotogramas y de tokens de texto no documentado, lo que complica dimensionar entornos de producción con vídeos largos.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar la licencia del backbone Qwen3.5-2B y del dataset de entrenamiento, no detalladas en esta ficha.
- Repositorio con `custom_code`: la carga exige `trust_remote_code=True`, lo que implica ejecutar código arbitrario del repositorio; en producción conviene auditar y fijar una revisión concreta.
- El Hub indica 0 descargas y 0 likes en la fecha de redacción: no hay evidencia pública de validación por la comunidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/UWGZQ/ConCor-2-2B
- Dataset: https://huggingface.co/datasets/UWGZQ/ConCor-2-Data
- Variante 0.8B: https://huggingface.co/UWGZQ/ConCor-2-0.8B
- Variante 4B: https://huggingface.co/UWGZQ/ConCor-2-4B
- Versión anterior: https://huggingface.co/UWGZQ/ConCor-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GitHub (código, entrenamiento y evaluación): https://github.com/RAIVNLab/ConCor
