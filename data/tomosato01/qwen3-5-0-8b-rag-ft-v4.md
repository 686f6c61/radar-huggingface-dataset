# tomosato01/qwen3.5-0.8b-rag-ft-v4

## Resumen

El modelo `tomosato01/qwen3.5-0.8b-rag-ft-v4` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario tomosato01 en Hugging Face. Se trata de un modelo de 852.985.920 parámetros (aproximadamente 0,85 mil millones) orientado específicamente a tareas de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés, desarrollado como proyecto final para un curso de LLM (LLM講座2 2026 最終課題).

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen, y ha sido especializado mediante LoRA (rango 16, tasa de aprendizaje 0,0001, una época) sobre conjuntos de datos de preguntas y respuestas en japonés: JEMHopQA, JSQuAD/JGLUE, NIILC QA y un conjunto de fragmentos derivados de Wikipedia japonesa. Los pesos LoRA se han fusionado con el modelo base, dando lugar a un checkpoint único en formato safetensors.

Su relevancia reside en que ejemplifica el patrón de especialización de modelos pequeños para pipelines RAG en idiomas distintos del inglés, con una licencia permisiva (Apache-2.0) que facilita su uso comercial y su despliegue en hardware modesto. El contexto de entrenamiento está alineado con el prompt de producción y con la condición de que el fragmento que contiene la respuesta aparezca entre los tres primeros recuperados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5) |
| Parametros totales | 852.985.920 (~0,85 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; se puede cuantizar a GGUF/AWQ mediante herramientas externas, no confirmado por el autor) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B es un transformer decoder-only de aproximadamente 0,85 mil millones de parámetros. Sobre él se aplicó un ajuste fino supervisado con LoRA de rango 16, tasa de aprendizaje 0,0001 y una única época, tras lo cual los pesos adaptadores se fusionaron con los del modelo base. No se especifica en la información disponible si se emplearon técnicas de alineación adicionales como RLHF o DPO, ni el número total de tokens de entrenamiento.

Los datos de entrenamiento provienen de cuatro fuentes en japonés, todas bajo licencia CC BY-SA 4.0: JEMHopQA (preguntas multihop), JSQuAD/JGLUE (comprensión lectora, filtrado a fragmentos que contienen la respuesta), NIILC QA y un conjunto de fragmentos de Wikipedia japonesa. Los ejemplos de entrenamiento se construyeron con el mismo prompt que se usa en producción y se restringieron a preguntas en las que el fragmento que contiene la respuesta aparecía entre los tres primeros recuperados, lo que alinea el entrenamiento con la distribución real del pipeline RAG.

## Capacidades

- Generación de texto en japonés condicionada a contexto recuperado (RAG).
- Respuesta a preguntas extractivas y de múltiples saltos sobre fragmentos de Wikipedia.
- Comprensión lectora sobre pasajes: el modelo está entrenado para localizar y sintetizar la respuesta a partir de los fragmentos proporcionados.
- Manejo de prompts con fragmentos recuperados en las primeras posiciones (hasta tres fragmentos relevantes).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del multihop de las preguntas de entrenamiento.
- Capacidad multilingüe limitada al japonés según la model card; no se declaran otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Atención al cliente en japonés sobre base documental: el modelo puede responder consultas utilizando fragmentos recuperados de una base de conocimiento, ya que ha sido entrenado con el mismo formato de prompt que emplearía el pipeline en producción.
- Sistemas de preguntas y respuestas sobre Wikipedia japonesa: adecuado para prototipos de QA extractivo y multihop, dado que JEMHopQA y JSQuAD forman parte de sus datos de entrenamiento.
- Asistentes de documentación interna: integrado en un pipeline RAG que recupere los tres fragmentos más relevantes, el modelo sintetiza respuestas a partir de manuales o políticas internas en japonés.
- Educación y tutoría automatizada: puede responder preguntas de comprensión lectora sobre textos proporcionados, un escenario alineado con el formato de JSQuAD.
- Búsqueda aumentada en aplicaciones de bajo coste: con menos de mil millones de parámetros, puede desplegarse en una sola GPU consumer o incluso en CPU con cuantización, lo que lo hace viable para entornos con recursos limitados.
- Evaluación de pipelines RAG: sirve como modelo de referencia para medir la calidad de la recuperación, ya que su entrenamiento asume que la respuesta está entre los tres primeros fragmentos.
- Filtrado y resumen de pasajes recuperados: puede condensar fragmentos largos de Wikipedia en respuestas breves en japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y KV cache.
- En fp16/bf16: aproximadamente 1,7 GB para pesos; en cuantización de 8 bits, en torno a 0,9 GB; en 4 bits, alrededor de 0,5 GB (estimaciones teóricas a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente para fp16; para cuantización 4 bits bastan GPUs con 2-4 GB.
- Cabe en GPU consumer y en CPU: por su tamaño, es apto para despliegue en portátiles y equipos sin GPU dedicada mediante cuantización.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y Transformers con safetensors; no se confirma compatibilidad específica con cada uno en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| tomosato01/qwen3.5-0.8b-rag-ft-v4 | ~0,85 B | No disponible | ja | Apache-2.0 | Fine-tuning RAG sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B (base) | ~0,85 B | No disponible | Multilingüe | Apache-2.0 | Modelo base sin especializar |
| Otros fine-tunes RAG en japonés de tamaño similar | No disponible | No disponible | ja | Variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en japonés; su rendimiento en otros idiomas no está documentado y previsiblemente será deficiente.
- Entrenado con la suposición de que el fragmento que contiene la respuesta está entre los tres primeros recuperados; si la recuperación falla, la calidad de las respuestas puede degradarse notablemente.
- Riesgo de alucinación inherente a los modelos de ~0,85 B parámetros, especialmente cuando el contexto recuperado no contiene la respuesta.
- No se documentan evaluaciones de sesgo; al entrenarse sobre Wikipedia y conjuntos de QA en japonés, puede heredar sesgos presentes en esas fuentes.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento están bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir-al-igual sobre el modelo derivado; conviene revisar la compatibilidad antes de un uso comercial.
- Proyecto académico (trabajo final de curso) con cero descargas y cero likes en el momento de la consulta; no hay evidencia de validación externa ni de uso en producción.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de pipelines con fragmentos largos.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomosato01/qwen3.5-0.8b-rag-ft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
