# shotaro-gond0/qwen3.5-0.8b-rag-sft002

## Resumen

qwen3.5-0.8b-rag-sft002 es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B (Apache-2.0), desarrollado por el usuario shotaro-gond0 como proyecto final del curso «LLM講座2 2026». El objetivo concreto es la generación de respuestas extractivas sobre un corpus RAG de Wikipedia en japonés: el modelo recibe una pregunta junto con los diez fragmentos recuperados de mayor relevancia y devuelve un JSON con la respuesta corta y el identificador del fragmento que la sustenta.

El modelo conserva exactamente la arquitectura, los ficheros de configuración y la forma y tipo de los pesos del modelo base; solo se han reemplazado los pesos por la versión fusionada tras el entrenamiento LoRA. Cuenta con 873.438.784 parámetros totales en formato safetensors y un repositorio de 1,8 GB.

Su relevancia es acotada pero clara: demuestra un flujo completo de ajuste supervisado para una tarea de question answering con citación de fuentes en japonés, sobre un modelo de menos de mil millones de parámetros, entrenado íntegramente en Google Colab (L4). Es un artefacto de investigación y docencia, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B) |
| Parámetros totales | 873.438.784 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el modelo base podría admitir cuantizaciones estándar, pero no se documenta) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3.5-0.8B, un transformer decoder-only de 873 millones de parámetros. El autor indica explícitamente que la estructura, los ficheros de configuración y los nombres, formas y tipos de los pesos son idénticos a los del modelo original, verificado en el momento del guardado. No se documenta ninguna modificación arquitectónica.

El entrenamiento consistió en un SFT con LoRA (r=16, alpha=32, dropout=0.05) aplicado a las proyecciones q/k/v/o/gate/up/down_proj, con fusión posterior de los adaptadores. La pérdida se calculó únicamente sobre la posición del JSON de salida (`{"answer":..., "chunk_id":...}`) y del token de fin. Se usó tasa de aprendizaje 1e-4 con schedule cosine y 5 % de warmup, acumulación de gradientes de 8, una época y precisión fp16, todo en Google Colab con GPU L4. El conjunto de entrenamiento consta de 1.647 ejemplos tras eliminar repeticiones (231 de JEMHopQA y 1.416 de JSQuAD, con 50 reservados para validación, semilla 42); las filas de JEMHopQA se repitieron tres veces. Cada ejemplo se construyó recuperando fragmentos con un pipeline híbrido (BM25 + Ruri v3 + BGE-M3 con fusión RRF, reranking con Ruri v3 y reranking con pistas), conservando solo las filas cuya respuesta aparecía entre los diez fragmentos recuperados.

## Capacidades

- Generación de respuestas extractivas cortas a partir de un contexto de diez fragmentos recuperados.
- Salida estructurada en JSON con dos campos: `answer` (la respuesta) y `chunk_id` (el fragmento que la sustenta).
- Citación de la fuente dentro del contexto proporcionado, lo que permite trazabilidad en pipelines RAG.
- Comprensión lectora en japonés sobre texto de Wikipedia.
- Capacidad de respuesta a preguntas de tipo multi-hop, gracias a la inclusión de ejemplos de JEMHopQA en el entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: limitada al japonés según la model card.

## Casos de uso

- Question answering sobre Wikipedia en japonés: el modelo está entrenado específicamente para recibir una pregunta y diez fragmentos y devolver la respuesta junto con el `chunk_id` de la fuente, lo que encaja directamente en un pipeline RAG de dominio enciclopédico.
- Sistemas RAG con trazabilidad de fuentes: la salida JSON con identificador de fragmento permite auditar de qué documento proviene cada respuesta, útil en entornos donde se exige citación.
- Preguntas multi-hop en japonés: la inclusión de JEMHopQA en el entrenamiento lo hace adecuado para preguntas que requieren combinar información de varios fragmentos.
- Prototipado docente y experimental: al ejecutarse en una GPU L4 de Colab y ocupar 1,8 GB en safetensors, sirve para experimentar con pipelines RAG completos sin infraestructura dedicada.
- Evaluación de recuperadores: al devolver el `chunk_id` utilizado, puede emplearse como componente de un banco de pruebas para medir la calidad del recuperador subyacente.
- Extracción de respuestas en bases de conocimiento japonesas: para tareas de lectura comprensiva sobre corpus documentales en japonés con contexto acotado a diez pasajes.
- Integración en el cuaderno `rag_submit.ipynb`: el autor documenta su uso sustituyendo el campo `GENERATOR` del pipeline de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB para contexto moderado (estimación, no dato del autor).
- Entrenamiento realizado en una GPU L4 de Google Colab, lo que confirma que el ajuste cabe en hardware de gama media en la nube.
- GPU consumer: al tratarse de un modelo de 873 millones de parámetros, cabe holgadamente en GPUs consumer con 8 GB o más (RTX 3060, 4060, 4070, etc.), aunque no se documentan pruebas concretas.
- Opciones de despliegue: no se documentan explícitamente; el autor indica integración mediante Transformers en el cuaderno `rag_submit.ipynb`. No hay confirmación de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen3.5-0.8b-rag-sft002 | 873 M | no disponible | ja | Apache-2.0 | SFT LoRA para RAG extractivo en japonés |
| Qwen/Qwen3.5-0.8B (base) | 873 M | no disponible | multilingüe (según modelo base) | Apache-2.0 | Modelo generalista sin ajuste |
| Alternativas de QA japonés de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para la tarea de RAG extractivo sobre Wikipedia en japonés; su uso fuera de ese formato (preguntas sin contexto, generación libre, otros idiomas) probablemente degrade su comportamiento.
- El conjunto de entrenamiento es muy reducido (1.647 ejemplos tras filtrado), lo que limita la generalización.
- Riesgo de alucinación: aunque el formato de salida incluye el `chunk_id`, no se garantiza que la respuesta esté siempre sustentada por el fragmento citado.
- Sesgos: no se documenta ningún análisis de sesgos; al derivar de Wikipedia en japonés, puede heredar los sesgos de cobertura y redacción de esa fuente.
- Limitación idiomática: solo se declara japonés; no se ha evaluado su rendimiento en castellano ni en otras lenguas.
- Licencia Apache-2.0 para los pesos, pero los datos de entrenamiento (JSQuAD/JGLUE y JEMHopQA) están bajo CC BY-SA 4.0, lo que impone obligaciones de atribución y compartir igual sobre los datos derivados; conviene revisar la procedencia documentada en `DATA_PROVENANCE.md` antes de un uso comercial.
- Es un artefacto de curso académico con 43 descargas y 0 likes en el momento de la consulta; no hay validación externa de su calidad.
- No hay información sobre el contexto máximo soportado, lo que impide planificar despliegues con prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shotaro-gond0/qwen3.5-0.8b-rag-sft002
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Procedencia de datos (referenciada en la model card): `DATA_PROVENANCE.md` en el repositorio del modelo
