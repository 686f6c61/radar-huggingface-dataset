# ReijiReijiReiji/qwen3.5-0.8b-rag-sft-s1x-g3d70-g3dx30

## Resumen

El modelo `qwen3.5-0.8b-rag-sft-s1x-g3d70-g3dx30` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ReijiReijiReiji. Se trata de un modelo especializado en una tarea muy concreta: dado un conjunto de documentos (pasajes o chunks) y una pregunta, generar un JSON con la respuesta y el identificador del chunk que la contiene. Es, por tanto, un modelo orientado a sistemas de generación aumentada por recuperación (RAG) sobre corpus en japonés.

El modelo se ha construido mediante la media ponderada de pesos de dos adaptaciones LoRA entrenadas por separado sobre un mismo checkpoint intermedio (`qwen3.5-0.8b-rag-sft-s1x`): un 70 % del modelo `g3d` y un 30 % del modelo `g3dx`. No se ha realizado entrenamiento adicional al calcular esta media. La arquitectura es idéntica a la del modelo base Qwen3.5-0.8B, con 873 millones de parámetros totales.

Su relevancia es acotada pero específica: demuestra una técnica de merging de adaptadores para consolidar comportamientos complementarios en un único modelo pequeño (menos de 1.000 millones de parámetros) que puede desplegarse en hardware modesto para tareas de extracción de respuestas con atribución de fuente, un componente habitual en pipelines RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (idéntica a Qwen/Qwen3.5-0.8B) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible (entrenado con datos en japonés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3.5-0.8B, un transformer de 873 millones de parámetros. El modelo resultante no introduce cambios estructurales: la model card indica explícitamente que la estructura es idéntica a la del modelo base. El proceso de construcción parte de un checkpoint intermedio (`qwen3.5-0.8b-rag-sft-s1x`, revisión 03be745a), sobre el que se entrenaron por separado dos adaptadores LoRA que después se fusionaron y se promediaron con pesos 0.70/0.30.

El entrenamiento es un SFT (supervised fine-tuning) orientado a una tarea de extracción estructurada: a partir de documentos (chunks de Wikipedia en japonés) y una pregunta, el modelo debe emitir un JSON con las claves `answer` y `chunk_id`. Los datos de entrenamiento provienen de varias fuentes: `cl-nagoya/auto-wiki-qa` (CC BY-SA 4.0), JSQuAD/JGLUE (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JEMHopQA (CC BY-SA 4.0) y un conjunto de chunks distribuido en el curso "LLM講座2 2026" derivado de Wikipedia en japonés (CC BY-SA 4.0). Parte de las preguntas de entrenamiento fueron generadas por un modelo derivado del propio Qwen3.5-0.8B (`qwen3.5-0.8b-qg`). No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de JSON estructurado con las claves `answer` y `chunk_id` a partir de pasajes y una pregunta.
- Extracción de respuestas con atribución de fuente (identificación del chunk que contiene la respuesta).
- Procesamiento de texto en japonés (corpus de entrenamiento basado en Wikipedia japonesa y datasets de QA japoneses).
- Tarea de question answering extractivo sobre contexto proporcionado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del japonés.
- No se documenta modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Pipelines RAG sobre Wikipedia en japonés: el modelo recibe los chunks recuperados por un retriever y una pregunta, y devuelve la respuesta junto con el identificador del chunk de origen, lo que permite citar la fuente en la interfaz de usuario.
- Sistemas de búsqueda con atribución: al devolver `chunk_id` junto a la respuesta, facilita la verificación manual o automática de la evidencia utilizada, algo crítico en entornos donde se exige trazabilidad.
- Extracción de respuestas en asistentes documentales internos: para corpus japoneses de manuales o bases de conocimiento, el modelo puede integrarse como etapa final de un pipeline que ya ha filtrado los pasajes relevantes.
- Evaluación de retrievers: al estar entrenado para mapear pregunta a chunk, puede usarse como componente de un banco de pruebas para medir si el retriever devuelve los pasajes correctos.
- Prototipado en hardware modesto: con menos de 900 millones de parámetros, puede ejecutarse en GPU de consumo para experimentación rápida en tareas de QA extractivo.
- Generación de datasets de QA anotados: el formato JSON de salida permite construir conjuntos de datos de entrenamiento o evaluación con pares pregunta-respuesta-fuente de forma semiautomática.
- Filtrado de contexto en sistemas de recuperación: puede emplearse para seleccionar, entre varios chunks candidatos, aquel que contiene la respuesta, reduciendo el contexto enviado a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp32) los 873 millones de parámetros ocupan aproximadamente 3,5 GB; en fp16/bf16, unos 1,75 GB; en cuantización de 8 bits, alrededor de 0,9 GB; en 4 bits, en torno a 0,5 GB. Estas cifras son estimaciones por tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; para cuantizaciones de 8 o 4 bits, GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas con 4 GB o más de VRAM en fp16, y en tarjetas con 2-4 GB en cuantización.
- Opciones de despliegue: al ser un modelo con arquitectura Qwen3.5 y pesos safetensors, es compatible con frameworks estándar como Transformers, vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y TGI. No se documentan configuraciones específicas probadas por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3.5-0.8b-rag-sft-s1x-g3d70-g3dx30 | 873 M | no disponible | Apache-2.0 | Hugging Face (24 descargas) | Especializado en QA extractivo con chunk_id sobre japonés |
| Qwen/Qwen3.5-0.8B | 873 M (aprox.) | no disponible | Apache-2.0 | Hugging Face | Modelo base generalista; no especializado en salida JSON con atribución |
| ReijiReijiReiji/qwen3.5-0.8b-rag-sft-s1x | no disponible | no disponible | Apache-2.0 | Hugging Face | Checkpoint intermedio del que derivan los adaptadores promediados |
| ReijiReijiReiji/qwen3.5-0.8b-qg | no disponible | no disponible | no disponible | Hugging Face | Modelo derivado usado para generar preguntas de entrenamiento |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para una tarea muy estrecha (salida JSON con `answer` y `chunk_id`); su uso fuera de ese formato o dominio probablemente produzca resultados deficientes.
- El corpus de entrenamiento es en japonés, por lo que el rendimiento en otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación: al ser un modelo de 873 millones de parámetros, puede generar respuestas plausibles pero incorrectas, o identificar un `chunk_id` erróneo; la atribución de fuente debe validarse en producción.
- No se documentan sesgos conocidos, pero los datasets de origen (Wikipedia y QA japoneses) pueden introducir sesgos propios de esas fuentes.
- La licencia del modelo es Apache-2.0, pero los datos de entrenamiento incluyen material con licencias CC BY-SA 4.0 y CC BY-SA 3.0, lo que puede imponer obligaciones de atribución y compartir-al-igual sobre obras derivadas; conviene revisar la compatibilidad para uso comercial.
- Parte de las preguntas de entrenamiento fueron generadas sintéticamente por otro modelo, lo que puede introducir artefactos o errores sistemáticos en los datos.
- No se documenta la longitud de contexto soportada, lo que impide garantizar el comportamiento con pasajes largos.
- El modelo tiene muy poca tracción (24 descargas, 0 likes) y no se han publicado evaluaciones independientes; debe tratarse como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReijiReijiReiji/qwen3.5-0.8b-rag-sft-s1x-g3d70-g3dx30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint intermedio: https://huggingface.co/ReijiReijiReiji/qwen3.5-0.8b-rag-sft-s1x
- Modelo promediado g3d: https://huggingface.co/ReijiReijiReiji/qwen3.5-0.8b-rag-sft-s1x-g3d
- Modelo promediado g3dx: https://huggingface.co/ReijiReijiReiji/qwen3.5-0.8b-rag-sft-s1x-g3dx
- Modelo generador de preguntas: https://huggingface.co/ReijiReijiReiji/qwen3.5-0.8b-qg
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
