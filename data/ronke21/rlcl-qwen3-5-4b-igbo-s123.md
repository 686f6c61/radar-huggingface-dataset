# ronke21/rlcl-Qwen3.5-4B-igbo-s123

## Resumen

rlcl-Qwen3.5-4B-igbo-s123 es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario ronke21 en Hugging Face. El nombre del repositorio sugiere un experimento de aprendizaje continuo o regularización contra el olvido catastrófico (las siglas "rlcl" y el tag "forgetting" apuntan a esta línea de investigación), especializado en el idioma igbo. El modelo se distribuye como un merge de adaptadores LoRA sobre el modelo base, en formato safetensors y compatible con la librería transformers.

Con 4.659.865.088 parámetros (~4,66 mil millones), hereda la arquitectura y las capacidades del Qwen3.5-4B original: un transformer multimodal de tipo image-text-to-text, orientado a conversación. Al tratarse de un fine-tune de un modelo base reciente, la relevancia principal reside en su condición de experimento de investigación sobre retención de conocimiento multilingüe tras un ajuste específico, más que en un uso de producción general.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. No se han publicado datos sobre licencia, idiomas soportados ni resultados de benchmarks en la información disponible, por lo que muchas especificaciones quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible (el nombre indica especialización en igbo; el modelo base es multilingüe) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de ajuste | LoRA mergeado (tag "lora-merged") |
| Acceso | Restringido (gated) |
| Tamano del repo | 9,3 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto y genera texto. Sobre esa base se aplicó un ajuste fino mediante LoRA, cuyos adaptadores se han fusionado en los pesos finales (tag "lora-merged"), dando lugar a un checkpoint único de ~4,66 mil millones de parámetros en safetensors. El pipeline declarado es image-text-to-text y los tags incluyen "conversational", lo que indica que conserva la interfaz de chat del modelo base.

El nombre del repositorio ("rlcl-...-igbo-s123") y el tag "forgetting" apuntan a un experimento de ajuste específico para igbo orientado a estudiar el olvido catastrófico o la retención de capacidades tras el fine-tune; "s123" podría corresponder a una semilla o a una configuración concreta del experimento. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de la fusión de LoRA. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), por lo que puede responder a consultas que incluyan imágenes.
- Especialización declarada en igbo, aunque no se documenta el alcance real de la mejora ni el nivel de competencia resultante.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el modelo base podría tenerlo, pero no se confirma para este fine-tune).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles más allá de la indicación de especialización en igbo.
- Modo thinking, visión o audio: la visión se deduce del pipeline image-text-to-text; no hay confirmación de modo thinking ni de audio.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como checkpoint de estudio para medir cuánto conocimiento general del Qwen3.5-4B se conserva tras un ajuste específico en igbo, comparando métricas antes y después del merge de LoRA.
- Procesamiento de texto en igbo: generación y resumen de contenido en este idioma en entornos de investigación o prototipado, siempre que se valide la calidad real del fine-tune.
- Experimentos de adaptación lingüística de bajo coste: al ser un merge de LoRA sobre un modelo de ~4,66 B, puede desplegarse en hardware modesto para probar técnicas de ajuste eficiente en lenguas de bajos recursos.
- Evaluación de modelos multimodales en lenguas africanas: permite analizar cómo se comporta un modelo image-text-to-text del base Qwen3.5 cuando se especializa en igbo, por ejemplo en tareas de descripción de imágenes con texto en ese idioma.
- Reproducción de pipelines de ajuste: el repositorio documenta la metodología (LoRA mergeado, tags de olvido) y puede utilizarse como referencia para replicar el experimento con otras lenguas o semillas.
- Docencia y formación: útil como ejemplo práctico de fine-tuning con LoRA y de los compromisos entre especialización y retención de capacidades generales en un modelo de 4 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 9,3 GB solo para los pesos (4,66 B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 12-16 GB para contexto moderado.
- Cuantización a 8 bits: aproximadamente 5 GB de pesos, viable en GPUs consumer de 8-12 GB.
- Cuantización a 4 bits: aproximadamente 2,5-3 GB de pesos, viable en GPUs de 6-8 GB, aunque no se han publicado GGUF ni otras cuantizaciones oficiales para este checkpoint.
- GPUs recomendadas: A100 o H100 para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 para fp16 con margen; RTX 4060 Ti 16 GB o similares para cuantización 8 bits.
- Cabe en GPUs consumer: sí, especialmente con cuantización; en fp16 requiere al menos 12 GB de VRAM.
- Opciones de despliegue: transformers (librería declarada), además de vLLM, TGI o llama.cpp si se generan conversiones compatibles (no publicadas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen3.5-4B-igbo-s123 | ~4,66 B | no disponible | no disponible | Restringido (gated) | Fine-tune LoRA mergeado sobre Qwen3.5-4B, especializado en igbo |
| Qwen/Qwen3.5-4B | ~4 B (según modelo base) | no disponible | no disponible en esta ficha | Público (según repositorio original) | Modelo base multimodal image-text-to-text del que deriva |
| Alternativas de ~4 B con especialización lingüística | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación con otras alternativas de la misma categoría (fine-tunes de ~4 B para lenguas de bajos recursos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso automatizado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue en producción.
- Idiomas no documentados: aunque el nombre indica especialización en igbo, no se especifica qué otros idiomas conserva ni con qué calidad.
- Riesgo de olvido catastrófico: el propio tag "forgetting" sugiere que el ajuste puede haber degradado capacidades generales del modelo base; se recomienda evaluar tareas generales antes de usarlo.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; no hay datos de evaluación que lo cuantifiquen.
- Sin benchmarks publicados: no hay evidencia de rendimiento que respalde afirmaciones de calidad.
- Sin cuantizaciones oficiales: el despliegue eficiente en hardware limitado requiere generar conversiones propias (GGUF, AWQ, etc.) y validarlas.
- Sesgos: no documentados; los sesgos del modelo base y los del corpus de ajuste en igbo pueden propagarse sin control conocido.
- Contexto máximo no disponible: no se puede planificar el uso con documentos largos sin verificarlo empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen3.5-4B-igbo-s123
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
