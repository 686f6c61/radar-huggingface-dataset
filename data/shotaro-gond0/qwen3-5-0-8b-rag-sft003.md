# shotaro-gond0/qwen3.5-0.8b-rag-sft003

## Resumen

qwen3.5-0.8b-rag-sft003 es un modelo de lenguaje de 873 millones de parámetros obtenido mediante fine-tuning supervisado (SFT) con LoRA sobre Qwen/Qwen3.5-0.8B, el modelo base de la familia Qwen 3.5 de Alibaba. Lo desarrolla el usuario shotaro-gond0 en el contexto del curso «LLM講座2 2026», cuyo trabajo final consistía en construir un sistema de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés. El modelo no es un asistente conversacional general, sino un generador especializado que recibe una pregunta junto con los diez fragmentos recuperados y devuelve un JSON con la respuesta corta y el identificador del fragmento que la respalda.

La relevancia de esta ficha es doble. Por un lado, documenta un caso real de adaptación de un modelo pequeño a una tarea de dominio muy concreta con recursos limitados: el entrenamiento se realizó en una única GPU L4 de Google Colab, con un conjunto de 2.529 líneas de entrenamiento (1.647 ejemplos únicos tras eliminar repeticiones) y una sola época. Por otro, ilustra una práctica cada vez más común: publicar el adaptador LoRA ya fusionado en los pesos base, de modo que la estructura, los nombres y las formas de los tensores coinciden exactamente con el modelo original.

El modelo solo declara soporte para japonés y está pensado para integrarse en un pipeline RAG concreto (BM25 + Ruri v3 + BGE-M3 con fusión RRF y reranking). No se han publicado resultados de benchmarks ni métricas de evaluación en la información disponible, por lo que su rendimiento debe validarse en el contexto de uso previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5); estructura idéntica al modelo base Qwen/Qwen3.5-0.8B |
| Parametros totales | 873.438.784 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA fusionado en los pesos base) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen/Qwen3.5-0.8B original: un transformer decoder-only denso de unos 873 millones de parámetros. El autor verificó al guardar que la estructura, los ficheros de configuración y los nombres, formas y tipos de los tensores coinciden con los del modelo base, por lo que no hay modificaciones arquitectónicas. El ajuste se realizó con LoRA de rango 16, alpha 32 y dropout 0,05, aplicado a las proyecciones q, k, v, o, gate, up y down; tras el entrenamiento el adaptador se fusionó en los pesos, de modo que la inferencia no requiere cargar un adaptador separado.

El entrenamiento fue un SFT de una sola época con tasa de aprendizaje 1e-4 (cosine, 5 % de warmup), acumulación de gradiente 8 y precisión fp16 sobre una GPU L4 de Google Colab. La pérdida se calculó únicamente sobre los tokens del JSON de salida (`{"answer":..., "chunk_id":...}`) y del token de fin, no sobre el prompt de entrada. Los datos provienen exclusivamente de JEMHopQA (mitad de entrenamiento, dividida por hash del ID de pregunta) y de JSQuAD de JGLUE (4.000 ejemplos extraídos del train con semilla fija), con un total de 1.647 ejemplos únicos y 2.529 líneas tras aplicar repeticiones ponderadas: las filas de JEMHopQA se repiten 3 veces y las filas cuyo fragmento correcto queda en segunda posición o peor tras la recuperación se repiten 4 veces. Cada ejemplo se construye recuperando fragmentos con un pipeline BM25 + Ruri v3 + BGE-M3 con fusión RRF, reranking con Ruri v3 y un rerank con pistas, y solo se conservan las filas en las que la respuesta aparece entre los diez fragmentos recuperados. Todo el procesamiento y el entrenamiento se hicieron en Google Colab, sin anotación humana.

## Capacidades

- Generación de respuestas cortas y extractivas a preguntas formuladas en japonés, a partir de un contexto de diez fragmentos recuperados.
- Salida estructurada en JSON con dos campos: `answer` (la respuesta breve) y `chunk_id` (el identificador del fragmento que respalda la respuesta).
- Atribución de la respuesta a una fuente concreta del contexto, lo que facilita la verificación y la trazabilidad en sistemas RAG.
- Manejo de preguntas de distinto tipo, incluidas las de tipo hop (JEMHopQA) y las de respuesta extractiva sobre pasajes (JSQuAD).
- Capacidad de trabajar con prompts que concatenan hasta diez documentos y una pregunta en una sola secuencia.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso autónomo, visión, audio ni modo de pensamiento explícito.
- Capacidad multilingüe limitada al japonés según la model card; no se declara soporte para otros idiomas.

## Casos de uso

- Atención al cliente sobre base documental en japonés: el modelo puede recibir los diez fragmentos más relevantes de una base de conocimiento y devolver una respuesta breve junto con el identificador del fragmento de origen, lo que permite mostrar la fuente al usuario y auditar la respuesta.
- Búsqueda con respuesta citada en portales corporativos: integrado en un pipeline RAG, transforma los resultados de recuperación en una respuesta concisa con referencia al documento, reduciendo el trabajo de lectura del usuario.
- Preguntas frecuentes sobre documentación técnica en japonés: dado un conjunto de manuales fragmentados, el modelo extrae la respuesta exacta y el fragmento que la contiene, lo que encaja con flujos de soporte de nivel 1.
- Evaluación y depuración de pipelines RAG: al devolver el `chunk_id` utilizado, sirve para medir la calidad de la recuperación y del reranking en experimentos controlados, comparando qué fragmento selecciona el modelo frente al esperado.
- Generación de conjuntos de datos de QA con atribución: puede producir pares pregunta-respuesta anclados a fragmentos concretos de una colección, útiles para construir datasets de evaluación o de entrenamiento posteriores.
- Asistente de consulta sobre Wikipedia en japonés: el caso original del proyecto, donde el modelo responde preguntas factuales citando el artículo y el fragmento de procedencia, adecuado para prototipos de asistentes de conocimiento abierto.
- Extracción de respuestas en flujos de análisis documental: en lugar de generar texto libre, el formato JSON fijo permite integrar la salida directamente en bases de datos o en sistemas de gestión documental sin post-procesado complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,8 GB solo para los pesos (873 millones de parámetros × 2 bytes), más el espacio para el contexto de diez fragmentos y la caché KV; en la práctica, entre 3 y 5 GB según la longitud del prompt.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1 GB para los pesos; en 4 bits, en torno a 0,5 GB, aunque no se distribuyen versiones GGUF oficiales y habría que generarlas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado; una RTX 4090, L4, A10 o A100 funcionan sin problema. El propio autor entrenó en una L4 de Colab, lo que da una referencia del orden de magnitud.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores). En GPUs con 6 GB puede requerir cuantización.
- Opciones de despliegue: transformers con PyTorch es la vía natural al ser un checkpoint safetensors estándar; también es compatible con vLLM y TGI para servir en producción, y con llama.cpp u Ollama si se convierte previamente a GGUF. El autor indica que se integra en su notebook `rag_submit.ipynb` configurando el campo `GENERATOR` con el ID del modelo y la revisión `948cdde074a42d8570ee8397a5be64d9018ff6ae`.
- Latencia y throughput: no disponibles; al ser un modelo de menos de mil millones de parámetros, se espera una latencia baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen3.5-0.8b-rag-sft003 | 873 M | no disponible | ja | Apache-2.0 | RAG extractivo con atribución (JSON) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | multilingüe (según model card del base) | Apache-2.0 | Modelo generalista |
| Qwen2.5-0.5B / 1.5B | 0,5 B / 1,5 B | 32 K (según familia Qwen2.5) | multilingüe | Apache-2.0 | Modelos generalistas pequeños |

La comparación directa más relevante es con el modelo base Qwen/Qwen3.5-0.8B: este fine-tuning no añade parámetros ni cambia la arquitectura, solo especializa el comportamiento hacia la tarea RAG en japonés con salida JSON. Frente a modelos generalistas del mismo orden de tamaño, la diferencia está en la formatización de la salida y en la atribución al fragmento, no en una mayor capacidad de razonamiento. No se dispone de datos de rendimiento comparado con alternativas.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para la tarea RAG descrita; fuera de ese formato de prompt (diez fragmentos más pregunta) su comportamiento no está validado y puede degradarse.
- Solo declara japonés; no debe esperarse un rendimiento fiable en castellano u otros idiomas.
- No hay benchmarks ni métricas de evaluación publicadas, por lo que la calidad real en producción es desconocida y debe medirse con un conjunto de validación propio.
- Riesgo de alucinación: aunque el formato exige un `chunk_id`, el modelo puede generar una respuesta que no aparezca literalmente en el fragmento citado o citar un fragmento incorrecto; conviene verificar la respuesta contra el texto del fragmento antes de mostrarla.
- Sesgos: los datos de entrenamiento provienen de JEMHopQA y JSQuAD, con sesgos propios de Wikipedia en japonés y de los conjuntos de JGLUE; no se documenta ningún análisis de sesgo.
- El entrenamiento se hizo con una sola época, 1.647 ejemplos únicos y repeticiones ponderadas; el ajuste puede ser limitado y sensible al dominio y al estilo de las preguntas.
- El pipeline de recuperación con el que se generaron los datos (BM25 + Ruri v3 + BGE-M3, RRF, reranking con pistas) condiciona el formato de entrada; usar otro recuperador puede reducir la calidad.
- Licencia Apache-2.0 para el modelo, pero los datos de entrenamiento (JSQuAD, JEMHopQA y los fragmentos de Wikipedia) están bajo CC BY-SA 4.0, lo que impone obligaciones de atribución y compartir igual sobre los datos derivados; conviene revisar la procedencia documentada en `DATA_PROVENANCE.md`.
- El repositorio ocupa 1,8 GB y tiene 82 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shotaro-gond0/qwen3.5-0.8b-rag-sft003
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Procedencia de datos (referenciada en la model card): `DATA_PROVENANCE.md` dentro del repositorio del modelo
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Notebook de RAG del autor (referenciado en la model card): `rag_submit.ipynb`
