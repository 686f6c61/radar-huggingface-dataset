# ynaru1203/gemma-4-26b-a4b-it-heretic

## Resumen

Gemma 4 26B A4B IT — Heretic es una modificación comunitaria del modelo multimodal google/gemma-4-26B-A4B-it, publicada por el usuario ynaru1203 en Hugging Face. El sufijo "Heretic" hace referencia a una técnica de ablación de direcciones de rechazo (refusal directions) en el espacio de activaciones, orientada a reducir la tasa de respuestas evasivas del modelo base sin reentrenar los pesos de forma convencional. El pipeline declarado es image-text-to-text, por lo que el modelo conserva la capacidad de procesar imágenes y texto de entrada.

El repositorio se encuentra en estado de procesamiento: la model card indica explícitamente que los archivos definitivos y los resultados finales se añadirán tras completar la ejecución. El peso real registrado en safetensors es de 25.805.933.872 parámetros, con un tamaño de repositorio de 51,6 GB, lo que sugiere pesos en precisión bf16 o fp16. La nomenclatura "26B A4B" del modelo base apunta a una arquitectura de mezcla de expertos con aproximadamente 4 mil millones de parámetros activos por token, aunque este dato no se confirma de forma explícita en la información disponible.

La relevancia actual del modelo radica en su doble naturaleza: por un lado, explora la viabilidad de modificar el comportamiento de rechazo de un modelo multimodal de gran tamaño mediante edición de activaciones; por otro, su licencia Apache 2.0 (heredada del modelo base) facilita su uso comercial, algo poco habitual en modelos de esta escala. No obstante, al tratarse de una modificación no oficial de Google, su fiabilidad en producción debe evaluarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); presumiblemente MoE según la nomenclatura A4B del modelo base, no confirmado en la información disponible |
| Parámetros totales | 25.805.933.872 |
| Parámetros activos | no disponible (la nomenclatura A4B sugiere ~4B activos, sin confirmación explícita) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repositorio contiene safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su carácter multimodal (entrada de imagen y texto) y de la nomenclatura "26B A4B", que en la familia Gemma sugiere una mezcla de expertos con aproximadamente 26 mil millones de parámetros totales y 4 mil millones activos por token. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La modificación Heretic no consiste en un fine-tuning supervisado al uso, sino en una intervención sobre las activaciones internas. La model card documenta los parámetros del ensayo 232 de 260: ablación aplicada entre las capas 15 y 28, con un peso de preservación de comportamiento correcto de 0,2585, un peso de dirección de mal comportamiento de 0,0002, un peso relativo de corrección excesiva de 0,8618 y un recuento de vecinos de 11. Estos hiperparámetros describen únicamente ese ensayo concreto y no deben interpretarse como garantía de comportamiento general.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base IT.
- Procesamiento de imágenes como entrada (pipeline image-text-to-text), con generación de descripciones, respuestas a preguntas visuales y razonamiento sobre contenido gráfico.
- Reducción de respuestas de rechazo: la evaluación de Heretic reporta 7 rechazos sobre 100 prompts en el conjunto de prueba específico de la herramienta.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales con entrada visual: el modelo puede recibir capturas de pantalla, fotografías o diagramas junto con texto y mantener una conversación multi-turno sobre ellos, aprovechando su pipeline image-text-to-text.
- Moderación y análisis de contenido con menor fricción: al reducir la tasa de rechazos, resulta útil en tareas de clasificación o descripción de contenido sensible donde el modelo base tendería a evadirse, siempre con supervisión humana.
- Generación de documentación técnica a partir de imágenes: por ejemplo, describir diagramas de arquitectura, esquemas eléctricos o interfaces de usuario y convertirlos en texto estructurado.
- Investigación sobre alineación y seguridad: el modelo sirve como objeto de estudio para analizar cómo la ablación de direcciones de rechazo afecta al comportamiento del modelo y qué coste tiene en divergencia KL (0,0280 en el ensayo documentado).
- Prototipado de aplicaciones multimodales con licencia permisiva: la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin las restricciones de uso de otras familias, sujeto a validación propia.
- Evaluación comparativa de técnicas de edición de modelos: permite contrastar los resultados de Heretic frente al modelo base en conjuntos de prompts propios, midiendo rechazos y calidad de respuesta.
- Extracción de información de documentos escaneados: transcripción y resumen de formularios, facturas o informes con imágenes adjuntas, en un pipeline de transformers estándar.

## Benchmarks y rendimiento

La model card solo reporta la evaluación interna de Heretic sobre su conjunto de 100 prompts, correspondiente al ensayo 232 de 260. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MMMU u otros) en la información disponible.

| Métrica (evaluación Heretic, 100 prompts) | Resultado |
|---|---:|
| Rechazos | 7 / 100 |
| Divergencia KL | 0,0280 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 52 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 64-80 GB para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2× RTX 4090 de 24 GB con tensor parallelism) para precisión completa.
- GPU de consumo: no cabe en una sola GPU de consumo en bf16; sería necesaria cuantización a 8 o 4 bits (no publicada en el repositorio) para intentar encajar en 24 GB, con pérdida de calidad no evaluada.
- Opciones de despliegue: transformers es la librería declarada; vLLM, TGI o llama.cpp no están confirmados para esta arquitectura concreta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma 4 26B A4B IT — Heretic (este) | 25,8B | no disponible | Apache 2.0 | Modificación comunitaria con ablación de rechazos |
| google/gemma-4-26B-A4B-it | ~26B (A4B) | no disponible | Apache 2.0 | Modelo base oficial de Google, sin modificar |
| Otros modelos de escala similar | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Repositorio incompleto: la model card indica que el procesamiento y la evaluación están en curso y que los archivos definitivos se añadirán después; los pesos actuales podrían no corresponder a la versión final.
- Modificación no oficial: no es un lanzamiento de Google y no cuenta con su validación ni soporte.
- La reducción de rechazos puede aumentar la probabilidad de generar contenido dañino, inexacto o inapropiado en dominios sensibles; requiere filtros y supervisión adicionales en producción.
- Los resultados de Heretic (7/100 rechazos, KL 0,0280) provienen de un conjunto de prueba específico de la herramienta y de un único ensayo; no garantizan comportamiento en otros prompts.
- Riesgo de alucinación: no evaluado en la información disponible, pero inherente a los modelos generativos de esta escala.
- Sesgos conocidos: no documentados para esta modificación; se heredan los del modelo base, no especificados.
- Idiomas y longitud de contexto: no disponibles, lo que impide planificar despliegues multilingües o con ventanas largas sin pruebas propias.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base y de las dependencias.
- Estado de descargas y comunidad: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ynaru1203/gemma-4-26b-a4b-it-heretic
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper, blog, repositorio o demo de Heretic: no disponible en la información proporcionada.
