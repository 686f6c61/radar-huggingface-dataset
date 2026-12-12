# wiltodelta/raiw-text-rewriter-4b-GGUF

## Resumen

RAIW Text Rewriter 4B es un modelo de reescritura de texto factual derivado de Qwen3.5-4B mediante un proceso de ajuste fino y DPO (el identificador interno del checkpoint es `qwen35-4b-v6-dpo`). Lo desarrolla el usuario independiente wiltodelta y su propósito declarado es reescribir textos preservando los hechos, con la particularidad de eliminar marcas de agua estilísticas típicas de texto generado por IA. Esta ficha cubre la variante cuantizada en GGUF, publicada para su uso con llama.cpp, Ollama y LM Studio.

El modelo base es Qwen3.5-4B, de licencia Apache 2.0, lo que se traslada a esta distribución. El repositorio GGUF ocupa 7,2 GB e incluye dos cuantizaciones: Q4_K_M (2,6 GiB) y Q8_0 (4,2 GiB). Con 4.205.751.296 parámetros, está pensado para ejecutarse en hardware de consumo, lo que lo sitúa en la categoría de modelos pequeños orientados a una tarea concreta más que a propósito general.

La relevancia actual del modelo radica en su nicho: la reescritura de contenido para eliminar patrones detectables de generación automática y la normalización de estilo en flujos editoriales multilingües. No obstante, la model card es muy escasa y no documenta datos de entrenamiento, benchmarks ni detalles del proceso de alineamiento, por lo que la evaluación debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits) y Q8_0 (8 bits) en este repo |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo original en safetensors) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su origen en Qwen3.5-4B, un transformer de 4.205.751.296 parámetros. El nombre del checkpoint (`qwen35-4b-v6-dpo`) indica que el ajuste incluyó una fase de optimización por preferencias (DPO), presumiblemente para alinear el estilo de reescritura con criterios de fidelidad factual y eliminación de marcas de agua de IA. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases previas de SFT.

Tampoco se documentan innovaciones técnicas propias (decodificación especulativa, atención lineal u otras). La única información verificable sobre el proceso es la relación con el modelo base y el tipo de alineamiento inferido del identificador del checkpoint.

## Capacidades

- Reescritura de texto con preservación de contenido factual, tarea principal del modelo.
- Eliminación de marcas de agua estilísticas asociadas a texto generado por IA (según los tags del repositorio).
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte multilingüe en nueve idiomas: inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano.
- Compatibilidad con endpoints y con el ecosistema llama.cpp/Ollama.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Normalización editorial: reescribir borradores generados por IA para que adopten un registro humano y consistente antes de publicarlos, aprovechando la función específica de eliminación de marcas de agua estilísticas.
- Localización de contenido: adaptar textos entre los nueve idiomas soportados manteniendo los hechos intactos, útil en equipos de traducción y marketing multilingüe.
- Reescritura de resúmenes y notas internas: transformar extractos automáticos en prosa legible para informes corporativos sin alterar cifras ni datos.
- Saneamiento de datasets: pasar textos sintéticos por el modelo para reducir patrones detectables por clasificadores de contenido IA antes de usarlos en entrenamiento o evaluación.
- Atención al cliente: reformular respuestas generadas por plantillas o por otros modelos para que suenen naturales y coherentes con la voz de marca.
- Publicación en hardware modesto: desplegar la variante Q4_K_M en estaciones de trabajo con 4-6 GB de VRAM para tareas de reescritura por lotes en local, sin depender de APIs externas.
- Preprocesado en pipelines de contenido: integrar el modelo vía Ollama o llama.cpp como paso de post-procesado de texto antes de su indexación o publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere 4-6 GB o más; Q8_0 requiere 6-8 GB o más (según la model card).
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en GPUs de consumo con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) y en GPUs profesionales como A100 o H100 sin problema de capacidad.
- Cabe en GPU de consumo: sí, ambas cuantizaciones caben en tarjetas de 8 GB; la Q4_K_M puede ejecutarse incluso en configuraciones de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/wiltodelta/raiw-text-rewriter-4b-GGUF:Q4_K_M`), LM Studio; también es compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RAIW Text Rewriter 4B (GGUF) | 4,2 B | no disponible | Apache 2.0 | GGUF | Especializado en reescritura y eliminación de marcas de agua |
| Qwen3.5-4B (base) | 4,2 B | no disponible | Apache 2.0 | safetensors | Modelo generalista del que deriva; sin ajuste específico de reescritura |
| Alternativas de reescritura de 3-8 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación con otros reescritores especializados no puede completarse con datos fiables a partir de la información disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al derivar de Qwen3.5-4B, es probable que herede sesgos del corpus original, pero no hay evidencia publicada al respecto.
- Riesgo de alucinación inherente a los modelos de 4 B: la reescritura puede introducir o alterar hechos, lo que contradice su propósito declarado; se recomienda verificación humana en contextos críticos.
- No se especifica la longitud de contexto, lo que impide planificar su uso con documentos largos sin pruebas empíricas.
- La cobertura de los nueve idiomas declarados no está cuantificada; el rendimiento en idiomas distintos del inglés puede ser desigual.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin validación comunitaria ni benchmarks independientes.
- El tag `remove-ai-watermarks` puede entrar en conflicto con políticas de plataformas que exigen declarar contenido generado por IA; su uso debe evaluarse según el contexto legal y ético de cada despliegue.
- No hay información sobre tool calling ni capacidades de agente, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Modelo base (safetensors): https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen3.5-4B
