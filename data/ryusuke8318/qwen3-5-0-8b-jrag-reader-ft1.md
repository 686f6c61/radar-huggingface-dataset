# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-ft1

## Resumen

Qwen3.5-0.8B-JRAG-Reader-ft1 es un ajuste fino completo (full fine-tuning, todos los parámetros, learning rate 1e-05, una época) del modelo Qwen/Qwen3.5-0.8B, publicado por el usuario ryusuke8318. Está diseñado como "lector" (reader) para tareas de RAG sobre la Wikipedia en japonés: recibe una pregunta junto con fragmentos de contexto recuperados y devuelve un JSON con la respuesta y el identificador del fragmento (`chunk_id`) que la respalda.

El modelo tiene 873.438.784 parámetros (aproximadamente 0,87 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 1,8 GB. Se entrenó para el concurso final del curso "LLM講座2 2026", una competición de RAG en la que un sistema de búsqueda recupera artículos de Wikipedia japonesa y el modelo debe responder con base en ellos.

Su relevancia radica en que ejemplifica el patrón de modelos pequeños (sub-1B) especializados en lectura extractiva con citación de fuente, un componente útil en pipelines RAG donde se prioriza el coste, la latencia y la trazabilidad de la evidencia frente a la generación abierta.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; arquitectura exacta no disponible), multimodal image-text-to-text según metadatos del Hub |
| Parámetros totales | 873.438.784 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | No disponible en metadatos; el entrenamiento y la evaluación se centran en japonés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se somete a un ajuste fino completo de todos los parámetros, con learning rate de 1e-05 durante una época. La arquitectura subyacente es la de la familia Qwen3.5; los metadatos del Hub lo etiquetan tanto como `text-generation` como `image-text-to-text`, aunque la model card lo describe exclusivamente como lector de RAG textual.

Los datos de entrenamiento proceden de JSQuAD (JGLUE, split train), JEMHopQA (split train), JaQuAD (split train), cl-nagoya/auto-wiki-qa y el conjunto de fragmentos distribuido en el concurso (derivado de Wikipedia japonesa). Además, se sintetizaron preguntas de dos etapas concatenando mecánicamente preguntas existentes mediante el título del artículo, sin generación por LLM ni corrección manual. El formato de entrada replica el `answer_prompt` del notebook de entrega del concurso, y la salida esperada es un JSON con las claves `"answer"` y `"chunk_id"`. No se menciona el uso de RLHF, DPO ni datos de preferencia.

## Capacidades

- Generación de texto condicionada a contexto recuperado (lectura extractiva sobre fragmentos de Wikipedia).
- Respuesta en formato JSON estructurado con `answer` y `chunk_id`, lo que permite citar el fragmento de evidencia.
- Manejo de preguntas de dos etapas (preguntas compuestas generadas por concatenación de preguntas simples mediante el título del artículo).
- Capacidad multilingüe: no disponible en metadatos; el entrenamiento se orienta al japonés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; solo cubre el patrón de lectura en dos etapas mencionado.
- Capacidades de visión o audio: no disponibles (aunque los metadatos incluyen la etiqueta `image-text-to-text`, la model card no describe uso multimodal).
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Sistemas de preguntas y respuestas sobre Wikipedia japonesa: el modelo recibe pregunta más fragmentos recuperados y devuelve la respuesta con el `chunk_id` de respaldo, integrándose como etapa "reader" de un pipeline RAG.
- Asistentes con citación de fuentes: al devolver siempre el identificador del fragmento usado, permite mostrar al usuario la evidencia exacta y auditar respuestas en entornos documentales.
- Búsqueda interna sobre corpus documentales en japonés: con 0,87B parámetros y licencia Apache-2.0, es viable para despliegues on-premise de bajo coste en empresas con documentación nipona.
- Evaluación de pipelines de recuperación: al aislar la etapa de lectura, permite medir la calidad del retriever (si el `chunk_id` devuelto coincide con el fragmento relevante) sin interferencia de generación libre.
- Prototipado educativo e investigación en RAG: el modelo documenta todo el proceso de datos y evaluación, sirviendo como referencia reproducible para experimentos con modelos sub-1B.
- Procesamiento por lotes de preguntas sobre artículos: al ser ligero, puede ejecutarse en CPU o GPU modesta para anotar conjuntos de preguntas con respuestas y evidencias extraídas.
- Base para ajustes adicionales en dominios concretos: su licencia permisiva y tamaño reducido facilitan el reentrenamiento sobre corpus propios en japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en FP16/BF16, aproximadamente 1,8 GB para pesos más overhead de activaciones; en cuantización 8 bits, alrededor de 0,9-1,2 GB; en 4 bits, en torno a 0,5-0,8 GB (estimaciones basadas en los 873 millones de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en FP16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque para un modelo de este tamaño las opciones consumer son suficientes.
- Cabe en GPU consumer sin problema; también es viable en CPU con llama.cpp u Ollama si se convierte a GGUF (no se publican GGUF oficiales).
- Opciones de despliegue: transformers (formato original), y conversión a vLLM, TGI, llama.cpp u Ollama si se requiere cuantización (no verificadas por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-ft1 | 873M | No disponible | Apache-2.0 | Ajuste fino especializado en lectura RAG sobre Wikipedia japonesa; salida JSON con `chunk_id` |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Apache-2.0 | Modelo base generalista; no entrenado para el formato JSON de lectura ni para el corpus japonés específico |
| Modelos reader de RAG sub-1B en japonés | No disponible | No disponible | No disponible | No se han identificado alternativas comparables en la información proporcionada |

## Limitaciones y advertencias

- Está especializado para una tarea muy concreta (lectura de fragmentos de Wikipedia japonesa en formato `answer_prompt`); fuera de ese formato y dominio su rendimiento puede degradarse.
- Riesgo de alucinación: aunque se entrena para citar `chunk_id`, no hay garantía de que la respuesta esté respaldada por el fragmento; se recomienda validar la coincidencia en producción.
- Idiomas: no se dispone de datos sobre el soporte multilingüe; el entrenamiento se centra en japonés, por lo que el uso en castellano u otros idiomas no está verificado.
- Sesgos: los datos de entrenamiento provienen de Wikipedia japonesa y de conjuntos derivados, por lo que hereda los sesgos y la cobertura temática de esas fuentes.
- Licencia: el modelo es Apache-2.0, pero los datos de entrenamiento incluyen conjuntos con licencias CC BY-SA 3.0 y 4.0 (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa); conviene revisar las obligaciones de atribución y compartición derivadas de esas licencias si se redistribuyen datos derivados.
- Formato de salida estricto: no devuelve JSON válido fuera del esquema esperado; se necesita parseo defensivo.
- No se han publicado benchmarks ni evaluación independiente, por lo que la calidad real del modelo en producción debe validarse con un conjunto propio.
- No hay cuantizaciones oficiales publicadas; cualquier cuantización es responsabilidad del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-ft1
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
