# richardyoung/gemma-4-31B-it-ARA-heretic

## Resumen

`richardyoung/gemma-4-31B-it-ARA-heretic` es un fine-tune del modelo multimodal `google/gemma-4-31B-it` publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" o "decensored", es decir, un modelo al que se le ha aplicado una técnica de edición de pesos (abliteration) para eliminar o reducir los mecanismos de rechazo aprendidos durante el ajuste de instrucciones, con el objetivo de obtener respuestas sin las restricciones típicas de seguridad del modelo original.

El modelo conserva la arquitectura y capacidades del Gemma 4 31B instruct base: es un modelo multimodal de tipo image-text-to-text (procesa imágenes y texto y genera texto), con aproximadamente 31.000 millones de parámetros según el nombre del checkpoint. El repositorio ocupa 62,6 GB en formato safetensors, lo que es coherente con pesos en precisión alta (bf16/fp16) para un modelo de ese tamaño.

Su relevancia es limitada pero específica: está orientado a investigadores y desarrolladores que necesitan estudiar el comportamiento de modelos sin capas de rechazo, evaluar sesgos residuales tras la abliteración o realizar experimentos de red-teaming controlados. El acceso está restringido (gated) y la licencia declarada es Apache 2.0, aunque el modelo base tiene sus propias condiciones de uso que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 |
| Parametros totales | ~31B (según nombre del checkpoint; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta además a las condiciones del modelo base) |
| Formato de pesos | safetensors (transformers) |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-31B-it |
| Tamano del repositorio | 62,6 GB |
| Acceso | Restringido (gated) en Hugging Face |
| Descargas / likes | 74 descargas, 2 likes |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it`, un modelo multimodal de la familia Gemma 4 de Google que acepta entradas de imagen y texto y produce texto. La arquitectura exacta (número de capas, cabezas de atención, tipo de atención, codificador visual) no está detallada en la información disponible; el tag `gemma4` y el pipeline `image-text-to-text` confirman la familia y la modalidad.

El proceso de adaptación es una abliteración ("heretic", "abliterated", "decensored"): una técnica de edición de pesos que identifica la dirección de activación asociada al rechazo y la proyecta fuera de los pesos, reduciendo la probabilidad de respuestas de negativa sin reentrenar el modelo desde cero. Los tags incluyen `reproducible`, lo que sugiere que el autor documenta o publica el procedimiento. No se dispone de datos sobre el número de tokens adicionales de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO posteriores a la abliteración. Los tags incluyen tres referencias arXiv (2607.02770, 2611.17846, 2612.06673), presumiblemente relacionadas con la metodología, aunque su contenido no está en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Comprensión de imágenes combinada con texto (pipeline `image-text-to-text`), heredada del modelo base.
- Razonamiento, código y matemáticas como capacidades del Gemma 4 31B-it base (no verificadas específicamente tras la abliteración).
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones que el modelo base declinaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Investigación sobre abliteración y seguridad: el modelo sirve para estudiar cómo cambia la distribución de respuestas al eliminar la dirección de rechazo, comparando salidas con el Gemma 4 31B-it original en un conjunto fijo de prompts.
- Red-teaming controlado: evaluar la robustez de filtros y clasificadores propios frente a un modelo sin capas de rechazo, en entornos aislados y con supervisión.
- Análisis de sesgos residuales: medir si la abliteración afecta de forma desigual a distintos temas o grupos, usando el modelo como objeto de estudio y no como producto final.
- Experimentos de alineación: generar pares de respuestas (base vs. abliterado) para entrenar o validar clasificadores de seguridad y modelos de recompensa.
- Evaluación de capacidades multimodales tras edición de pesos: comprobar si la comprensión de imágenes se degrada al aplicar la abliteración, con tareas de image-text-to-text.
- Docencia y formación en seguridad de IA: demostrar de forma práctica qué es la abliteración y sus límites, siempre en entornos cerrados y con acceso restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (31B parámetros), en bf16/fp16 se requerirían del orden de 62 GB solo de pesos, más overhead de activaciones y KV cache; en cuantizaciones de 8 bits o 4 bits el requisito bajaría sustancialmente, pero no se ofrecen cuantizaciones en el repositorio.
- GPU recomendadas: no disponible. Por tamaño, encajaría en GPUs de 80 GB (A100, H100) en precisión alta, o en configuraciones multi-GPU.
- Cabe en consumer GPU: no en una sola GPU de consumo en precisión alta; requeriría cuantización o reparto entre varias GPU, sin datos confirmados.
- Opciones de despliegue: el repo usa `transformers` y safetensors; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-ARA-heretic | ~31B | no disponible | imagen + texto | Apache 2.0 | Restringido (gated) |
| google/gemma-4-31B-it (base) | ~31B | no disponible | imagen + texto | condiciones de Gemma | Público/gated según política de Google |
| Otras variantes abliterated de la familia Gemma | no disponible | no disponible | texto o multimodal | variable | variable |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce los rechazos pero no elimina necesariamente sesgos ni comportamientos dañinos; puede aumentar la probabilidad de contenido inapropiado o factualmente incorrecto.
- Riesgo de alucinación: no cuantificado; al ser un fine-tune de edición de pesos, el riesgo es al menos el del modelo base, y potencialmente mayor si la edición degrada capacidades.
- No hay datos sobre idiomas soportados ni longitud de contexto; no asumir las cifras del modelo base sin verificarlas.
- Licencia: el repo declara Apache 2.0, pero el modelo base Gemma tiene sus propias condiciones de uso que prevalecen; revisar antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su distribución y despliegue automatizado.
- Uso responsable: no apto para producción en aplicaciones orientadas al usuario final sin filtros adicionales; su propósito principal es la investigación.
- El recuento de parámetros no está verificado y no debe inferirse VRAM a partir del tamaño del repo sin comprobación previa.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-ARA-heretic
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Referencias arXiv citadas en los tags (contenido no verificado): arxiv:2607.02770, arxiv:2611.17846, arxiv:2612.06673
