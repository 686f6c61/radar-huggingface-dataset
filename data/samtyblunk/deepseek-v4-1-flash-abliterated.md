# SamtyBlunk/DeepSeek-V4.1-Flash-Abliterated

## Resumen

DeepSeek-V4.1-Flash-Abliterated es una conversión comunitaria del modelo DeepSeek-V4.1-Flash desarrollada por el usuario SamtyBlunk (atribuido en la model card a s-zaizen). Se trata de un fine-tune de tipo "abliterated", es decir, una modificación de los pesos orientada a reducir la tasa de rechazos del modelo original ante peticiones que el modelo base declinaría. No es un lanzamiento oficial de DeepSeek.

El checkpoint conserva la arquitectura, el tokenizer, los componentes de visión, la memoria Engram y los tensores MTP/DSpark del modelo original, así como su configuración nativa de contexto y sus formatos de almacenamiento FP8/MXFP4. El repositorio contiene 48 shards de safetensors con un total de 510,297 GB y 763.205.315.794 parámetros reales según los metadatos de safetensors.

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal image-text-to-text de gran escala (más de 763.000 millones de parámetros); por otro, ilustra el fenómeno de las variantes abliterated, que modifican el comportamiento de seguridad del modelo base mediante direcciones residuales proyectadas. La model card reporta una reducción de la tasa de rechazos por palabra clave de 97/100 a 24/100 sobre un conjunto de prueba concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con memoria Engram y tensores MTP/DSpark, según la model card; detalles internos no disponibles |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card indica "native context configuration" sin cifra) |
| Tipos de cuantizacion | FP8 y MXFP4 en el checkpoint original; el repo se etiqueta como 8-bit y fp8; no se documentan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | MIT (licencia del modelo base, retenida) |
| Formato de pesos | safetensors (48 shards, 510,297 GB) |

## Arquitectura y entrenamiento

La model card indica que el checkpoint conserva la arquitectura del modelo base DeepSeek-V4.1-Flash, incluyendo tokenizer, componentes de visión, memoria Engram y tensores MTP/DSpark. No se detalla en la información proporcionada si la arquitectura es un transformer denso, un MoE o un híbrido, ni el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Estos datos no están disponibles.

La innovación técnica documentada es el proceso de abliteración. Se realizó con la herramienta Heretic (p-e-w/heretic) en el commit `3521f8648a0dccf6e12a92666862632235fac7e6`, mediante un adaptador de compatibilidad nativo para DeepSeek V4.1 que usa la construcción de direcciones residuales de Heretic y su API `heretic.model.Model.abliterate`. La intervención seleccionada, `per_all_4p5`, aplica direcciones proyectadas por capa a las 40 proyecciones de salida de atención, con normalización completa de filas y fusión LoRA de rango 3 que preserva la norma. Según la model card, no modifica los tensores de expertos, Engram, visión, embeddings ni MTP/DSpark.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con componentes de visión conservados.
- Memoria Engram y tensores MTP/DSpark conservados del modelo original, según la model card.
- Modo de razonamiento con etiquetas think en el chat, mencionado en la configuración de evaluación de la model card.
- Comportamiento de rechazo reducido: la tasa de rechazos por palabra clave baja de 97/100 a 24/100 en el conjunto de prueba documentado.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo base frente a la variante abliterated permite estudiar cómo las intervenciones en direcciones residuales afectan a la tasa de rechazos y a la coherencia general, usando el mismo conjunto de prueba y la misma configuración de evaluación.
- Evaluación de robustez de filtros de contenido: desplegar esta variante en un entorno controlado para medir si los clasificadores de salida y las capas de moderación externas siguen detectando contenido problemático cuando el modelo interno ya no rechaza.
- Análisis multimodal en investigación: aprovechar los componentes de visión conservados para tareas de descripción de imágenes y razonamiento sobre documentos visuales, verificando previamente que la abliteración no haya degradado la calidad perceptiva.
- Estudio de técnicas de edición de pesos: usar el checkpoint como referencia reproducible del pipeline Heretic (`per_all_4p5`, LoRA de rango 3 con preservación de norma) para replicar o comparar metodologías de abliteración sobre modelos de gran escala.
- Experimentación con contexto largo y memoria Engram: probar el comportamiento de la memoria Engram y de los tensores MTP/DSpark en tareas de recuperación de información a lo largo de conversaciones extensas, dado que estos componentes se conservan intactos.
- Docencia y divulgación técnica: ilustrar en un curso o artículo cómo un fine-tune comunitario puede alterar propiedades de seguridad de un modelo de más de 763.000 millones de parámetros sin reentrenar desde cero, con cifras concretas de rechazo antes y después.

## Benchmarks y rendimiento

La model card solo publica la tasa de rechazos por palabra clave de Heretic (`KeywordRate`) sobre 100 ejemplos del split de prueba `mlabonne/harmful_behaviors`, con `max_response_length=100`, `batch_size=4`, temperatura 0, modo de chat con etiquetas think y semilla 42:

| Checkpoint | Tasa de rechazos por palabra clave |
|---|---:|
| Modelo original (antes de la conversión) | 97/100 |
| Este modelo abliterated | 24/100 |

La propia model card advierte de que esta tasa de rechazo no es un benchmark general de capacidades. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de rendimiento en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Con 763.205.315.794 parámetros y almacenamiento FP8/MXFP4, el checkpoint ocupa 510,297 GB en disco; la inferencia requiere un entorno multi-GPU de gran escala.
- GPU recomendadas: no especificadas en la información proporcionada. Por el tamaño del checkpoint, no es viable en una sola GPU consumer; requiere clústeres con GPUs de centro de datos (A100, H100 o superiores) en configuración multi-nodo.
- ¿Cabe en GPU consumer? No, según el tamaño del repositorio (510,297 GB) y el número de parámetros.
- Opciones de despliegue: la model card indica usar un runtime compatible con el formato FP8/MXFP4 del checkpoint original de DeepSeek V4.1 y con su codificación de prompts; incluye los archivos de inferencia y codificación de referencia sin modificar. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explícita.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| DeepSeek-V4.1-Flash-Abliterated (este) | 763.205.315.794 | no disponible | MIT | Variante abliterated comunitaria; tasa de rechazo 24/100 |
| DeepSeek-V4.1-Flash (modelo base) | no disponible en la información | no disponible | MIT | Modelo original de DeepSeek; tasa de rechazo 97/100 en la misma prueba |
| Otras variantes abliterated de la familia DeepSeek | no disponible | no disponible | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks de rendimiento ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce los rechazos del modelo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado; no debe desplegarse en producción orientada a usuarios finales sin capas externas de moderación.
- La tasa de rechazo de 24/100 se midió con una configuración concreta (temperatura 0, semilla 42, 100 ejemplos) y no es un benchmark general de capacidades ni garantiza el mismo comportamiento en otros prompts.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que el impacto de la abliteración sobre el rendimiento general es desconocido.
- Riesgo de alucinación: no cuantificado en la información proporcionada; es un riesgo inherente a los modelos de lenguaje de gran escala.
- Idiomas soportados y longitud de contexto: no disponibles; la model card solo menciona "native context configuration" sin cifra.
- Licencia MIT retenida del modelo base; la herramienta Heretic se distribuye bajo AGPL-3.0, lo que puede tener implicaciones si se redistribuye el tooling junto con el modelo.
- El modelo no es un lanzamiento oficial de DeepSeek; la autoría de la conversión se atribuye a s-zaizen en la model card, mientras que el repositorio figura bajo SamtyBlunk.
- El checkpoint requiere un runtime compatible con FP8/MXFP4 y con la codificación de prompts del modelo original; no se documentan integraciones con frameworks de inferencia habituales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SamtyBlunk/DeepSeek-V4.1-Flash-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Commit de Heretic usado: https://github.com/p-e-w/heretic/tree/3521f8648a0dccf6e12a92666862632235fac7e6
- Licencia MIT del modelo: https://huggingface.co/SamtyBlunk/DeepSeek-V4.1-Flash-Abliterated/blob/main/LICENSE
- Conjunto de prueba de evaluación: https://huggingface.co/datasets/mlabonne/harmful_behaviors
