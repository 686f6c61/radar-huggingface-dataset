# turkishai/Mergen-TR-Qwen3.5-9B

## Resumen
Mergen-TR-Qwen3.5-9B es un modelo de 9.400 millones de parámetros enfocado en turco, con capacidad de razonamiento y modo híbrido de pensamiento. Lo desarrolla el usuario dogukanvzr y este repositorio (turkishai/Mergen-TR-Qwen3.5-9B) es un espejo comunitario que no modifica los pesos, solo añade atribución y documentación de licencia. Está construido sobre Qwen/Qwen3.5-9B mediante post-entrenamiento sobre un corpus curado en turco.

El problema que resuelve es el bajo rendimiento de los modelos abiertos en tareas de razonamiento en turco: según la model card, alcanza 74.3 en el leaderboard público Turkish-MMLU y 84.4 en el benchmark académico TurkishMMLU (cadena de pensamiento), cifras que sitúan a un modelo de 9B al nivel de modelos abiertos de 27B-70B. Es relevante porque ofrece esta compuerta de calidad con licencia Apache 2.0, pesos en safetensors y compatibilidad con transformers y vLLM.

Incluye torre de visión en el checkpoint (pipeline `image-text-to-text` en los metadatos), aunque la documentación disponible se centra en texto y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5, con torre de visión; no se detallan más detalles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card reporta inferencia en bf16 con vLLM) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
No se proporcionan detalles arquitectónicos más allá de que deriva de Qwen3.5-9B y de que el repositorio contiene pesos de un modelo de lenguaje más una torre de visión. Hay constancia de una corrección de nombres de tensores en la revisión re-subida el 2026-12-10: los pesos de lenguaje estaban anidados bajo el prefijo triple `model.language_model.language_model.language_model.*` y la torre de visión bajo `model.language_model.visual.*`, lo que hacía que transformers inicializase los pesos aleatoriamente y que vLLM rechazase el checkpoint. Los valores no cambiaron; solo los nombres.

El entrenamiento consistió en post-entrenamiento sobre un corpus curado en turco orientado a razonamiento matemático, cadena de pensamiento y generación en turco, preservando los conocimientos en turco del modelo base. La model card no especifica el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO. Tampoco documenta innovaciones como decodificación especulativa o atención lineal. La evaluación se realizó con el modo de pensamiento activado (`enable_thinking=True`), decodificación greedy (`do_sample=False`, `repetition_penalty=1.05`) y presupuestos de generación de 8192 tokens (Turkish-MMLU) y 16384 (TurkishMMLU académico y GSM8K-TR).

## Capacidades
- Generación de texto en turco y razonamiento matemático con cadena de pensamiento explícita.
- Modo híbrido de pensamiento: admite razonamiento visible con etiquetas think y modo sin pensamiento.
- Conversación multi-turno con formato de chat.
- Fuerte rendimiento académico en ciencias y humanidades (según la card, matemáticas, física, geografía y química en el rango alto de 80/90).
- Soporte de visión incluido en el checkpoint (`image-text-to-text` en metadatos), aunque no detallado en la card.
- Tool calling y function calling: no disponible en la información.
- Agentes y razonamiento multi-paso: no documentado de forma explícita.
- Inglés y otros idiomas: no disponible; los metadatos declaran únicamente turco.

## Casos de uso
- Tutoría y práctica de matemáticas escolares en turco: el modelo está ajustado con GSM8K-TR y obtiene 87.5 en ese benchmark, por lo que sirve para generar explicaciones paso a paso y problemas resueltos en turco.
- Evaluación educativa y generación de preguntas tipo test: su resultado en Turkish-MMLU (74.3) y TurkishMMLU (84.4) lo hace adecuado para construir bancos de preguntas académicas y corregir respuestas en varias asignaturas.
- Asistente conversacional en turco para atención al cliente: el pipeline `text-generation` con formato de chat permite gestionar conversaciones; sin embargo, al no estar documentada la longitud de contexto, conviene limitar el histórico de turnos en producción.
- Procesado de documentos turcos con razonamiento: resumen, extracción de información y preguntas sobre contratos o informes administrativos en turco, aprovechando el modo de pensamiento para tareas complejas.
- Generación de contenido editorial en turco: redacción de artículos, comunicados o descripciones con instrucciones y formato de chat.
- Integración en pipelines con vLLM: la card indica que la revisión actual carga correctamente en transformers y vLLM; es adecuado como servicio HTTP de generación en bf16 en infraestructura con GPU de 24 GB o más.
- Tareas con imagen: el repositorio expone torre de visión, pero la documentación no describe el uso ni la calidad; no debería emplearse este caso en producción sin validación previa.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalle |
|---|---|---|
| Turkish-MMLU (leaderboard, 6.200 preguntas) | 74.3 publicado; 75.5 re-medido en pesos corregidos dentro de la card | Muestra evaluada n=1895, thinking ON, greedy |
| TurkishMMLU (Yüksel et al. 2024), CoT | 84.4 publicado; 85.1 re-medido dentro de la card | Conjunto completo de 900 preguntas |
| GSM8K-TR | 87.5 publicado; 86.3 re-medido dentro de la card | n=256, +1.2 sobre el base |

Según la model card, el 17% de generaciones en Turkish-MMLU y el 25% en el benchmark académico superan los 4096 tokens, por lo que presupuestos de generación más cortos subestiman el resultado. La propia card advierte que las comparaciones con modelos competidores no se hicieron con el mismo harness (los rivales de Turkish-MMLU proceden del leaderboard oficial, mayoritariamente Q4 GGUF; los cerrados de TurkishMMLU provienen de la tabla CoT del paper).

## Requisitos de hardware
- VRAM estimada: en bf16, los 9.409 millones de parámetros ocupan aproximadamente 18,8 GB de pesos; la model card indica que el tamaño del repo es de 18.8 GB. La VRAM total depende del KV cache y del presupuesto de contexto, no disponible.
- GPU recomendadas: la card documenta la ejecución con vLLM y greedy; no especifica modelos de GPU. Por tamaño de bf16, son adecuadas GPU de 24 GB o superiores (RTX 4090, L40S, A100 40/80 GB, H100).
- En consumer GPU: cabe en una RTX 4090 (24 GB) en bf16 si el contexto es moderado; el modo de pensamiento con 8192-16384 tokens generados aumenta el uso de memoria y el tiempo. La necesidad de cuantización no está documentada.
- Despliegue: transformers (`AutoModelForCausalLM`, `AutoModelForImageTextToText`) y vLLM; la card advierte que la primera revisión de pesos no cargaba en ninguno de los dos y que la revisión actual sí lo hace.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

Según los datos de la model card, frente a modelos comparables en Turkish-MMLU:

| Modelo | Parámetros | Turkish-MMLU | Licencia |
|---|---|---|---|
| Mergen-TR-Qwen3.5-9B | 9.4B | 74.3 | Apache 2.0 |
| Qwen3 14B | 14B | 71.7 | no disponible en la información |
| Gemma 2 27B | 27B | 72.1 | no disponible en la información |
| Llama 3.1 70B | 70B | 70.4 | no disponible en la información |
| Gemma 3 27B | 27B | 75.1 | no disponible en la información |

Y frente a modelos cerrados en TurkishMMLU (CoT, según el paper de origen): Claude 3 Opus 81.8 y GPT-4 Turbo 79.2, por debajo del 84.4 del modelo. La propia card recalca que estas filas comparativas no se obtuvieron con el mismo harness.

## Limitaciones y advertencias
- Idioma: la model card declara únicamente turco; no hay información sobre calidad en castellano, inglés u otros idiomas.
- Punto débil declarado: lengua y literatura turcas es el área con peor resultado por asignatura, y queda como objetivo futuro.
- Sesgos: no documentados en la información disponible.
- Alucinaciones: no documentadas; un modelo con modo de pensamiento requiere presupuestos de generación amplios, y respuestas truncadas pueden quedar ilegibles.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el autor original debe citarse; se trata de un espejo comunitario que no ha modificado pesos.
- Revisión de pesos: la primera subida tenía los nombres de tensor mal anidados; si se ha fijado una revisión antigua, transformers y vLLM fallaban o cargaban pesos aleatorios. Usar la revisión corregida.
- Contexto: la longitud máxima de contexto no está publicada, por lo que no se puede asumir soporte de ventanas largas.
- Visión: aunque el checkpoint incluye torre de visión y el pipeline se declara `image-text-to-text`, no hay evaluación ni instrucciones de uso multimodal en la card.
- Reproducibilidad: compara contra valores del leaderboard oficial y del paper sin compartir harness; no se han publicado resultados con el mismo protocolo para los rivales.

## Enlaces
- Hugging Face: https://huggingface.co/turkishai/Mergen-TR-Qwen3.5-9B
- Repositorio original: https://huggingface.co/dogukanvzr/Mergen-TR-Qwen3.5-9B
- Revisión específica del original citada en la card: https://huggingface.co/dogukanvzr/Mergen-TR-Qwen3.5-9B/tree/8219cfd713d38e1837a2d4fbb5d80508bf017e1a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper de referencia (identificador arXiv de los tags): arXiv:2407.12402
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
