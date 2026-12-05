# retogo/qwen3.5-0.8b-rag-sft-open

## Resumen

retogo/qwen3.5-0.8b-rag-sft-open es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario retogo en el marco del curso "LLM講座2 2026" (asignatura final centrada en RAG sobre Wikipedia). El modelo está especializado en responder preguntas de tipo extractivo y multihop en japonés cuando se le proporciona contexto documental recuperado, es decir, en el patrón típico de un sistema de generación aumentada por recuperación (RAG). Con 873.438.784 parámetros reales según los pesos safetensors, es un modelo de escala muy pequeña, pensado para ejecutarse en hardware modesto.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de ajuste fino de un modelo Qwen3.5 de 0,8B para una tarea concreta (question answering sobre Wikipedia japonesa); por otro, ilustra el ecosistema de modelos derivados que aparecen alrededor de las familias Qwen y que a menudo carecen de documentación técnica detallada. El modelo se distribuye con licencia Apache-2.0 y pesos en formato safetensors, con un repositorio de 21,0 GB que incluye los checkpoints de entrenamiento además de los pesos finales.

La información pública disponible es escasa: no hay pipeline declarado, no se listan idiomas soportados en los metadatos y no se han publicado resultados de benchmarks. La model card está redactada en japonés y describe el proceso de entrenamiento y las fuentes de datos, pero no detalla hiperparámetros, número de tokens de entrenamiento ni configuración de LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de Qwen/Qwen3.5-0.8B; no se detalla en la model card) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible en metadatos; el entrenamiento y los datasets son predominantemente en japones |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 629f6d6f2a2c337637dfc74da2faa031cc991cc1) |
| Tamano del repositorio | 21,0 GB |
| Descargas | 219 |
| Fecha de creacion | 2026-11-24 |
| Ultima actualizacion | 2026-11-29 |

## Arquitectura y entrenamiento

El modelo conserva la estructura del modelo base Qwen/Qwen3.5-0.8B, según indica explícitamente la model card ("構造は元モデルと同一", la estructura es idéntica al modelo original). No se especifica si el ajuste se realizó mediante LoRA integrado o mediante entrenamiento de todos los parámetros; la model card menciona ambas posibilidades sin aclarar cuál se aplicó finalmente. Tampoco se detallan hiperparámetros de entrenamiento, número de épocas, tasa de aprendizaje ni número total de tokens vistos.

El entrenamiento se realizó sobre una mezcla de datasets de question answering en japonés: JSQuAD y JGLUE (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), NIILC QA (CC BY-SA 4.0), JEMHopQA (CC BY-SA 4.0), cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y TyDi QA (Apache-2.0). Además, se generaron preguntas sintéticas con el propio Qwen3.5-0.8B, concretamente cuestiones que comparan fechas de nacimiento de personas en los artículos de un conjunto de chunks distribuido (derivado de Wikipedia japonesa, CC BY-SA 4.0). El proceso de curación consistió en combinar cada pregunta con los resultados de búsqueda sobre los chunks y conservar mecánicamente solo aquellas preguntas cuyo material de referencia recuperado contenía la respuesta correcta. Este filtrado convierte el entrenamiento en una tarea de lectura comprensiva condicionada al contexto recuperado, alineada con el uso en producción de un pipeline RAG.

No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT, ni innovaciones arquitectónicas propias más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto y respuesta a preguntas extractivas en japonés sobre documentos proporcionados en el contexto.
- Question answering multihop: el dataset JEMHopQA incluido en el entrenamiento entrena preguntas que requieren combinar información de varias entidades o pasajes.
- Comparación de atributos entre entidades (por ejemplo, fechas de nacimiento de personas distintas) a partir de los chunks recuperados.
- Robustez ante contexto recuperado: el filtrado de entrenamiento garantiza que el modelo ha visto ejemplos donde la respuesta está en el material de referencia.
- Capacidades heredadas del modelo base Qwen3.5-0.8B (generación general, instrucciones), aunque el ajuste fino puede haber estrechado su distribución hacia la tarea RAG.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-step general: no disponible; el multihop está acotado a la tarea de QA sobre documentos.
- Capacidades multilingües: no documentadas; el entrenamiento es casi exclusivamente en japonés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- **Sistema RAG sobre Wikipedia japonesa**: el caso de uso central para el que fue entrenado. Se recuperan chunks relevantes con un retriever (por ejemplo, búsqueda BM25 o embeddings) y se pasan al modelo junto con la pregunta; el modelo genera la respuesta extractiva. Es adecuado porque el entrenamiento se hizo exactamente con ese formato de prompt.
- **Asistente de consulta documental interna**: desplegado sobre una base de documentos corporativos en japonés, el modelo puede responder preguntas concretas citando el pasaje recuperado. Su tamaño reducido permite ejecutarlo en una sola GPU de gama media o incluso en CPU con cuantización.
- **Verificación de datos biográficos**: las preguntas sintéticas de comparación de fechas de nacimiento lo hacen útil para tareas de extracción y comparación de atributos de personas en enciclopedias o bases de datos estructuradas semiestructuradas.
- **Prototipado rápido de pipelines RAG**: al ser un modelo de 0,8B con licencia Apache-2.0, sirve como componente de bajo coste para validar arquitecturas de recuperación antes de escalar a modelos mayores.
- **Evaluación de retrievers**: al estar entrenado para responder solo cuando el contexto contiene la respuesta, puede usarse como señal para medir la calidad de un retriever (si el modelo falla, probablemente el contexto recuperado no era suficiente).
- **Procesamiento por lotes de QA sobre corpus**: con 873 millones de parámetros, es viable ejecutar millones de preguntas sobre un corpus japonés en clústeres modestos, con throughput alto comparado con modelos de 7B o superiores.
- **Educación y experimentación**: el modelo y su model card documentan un flujo completo de ajuste fino para una asignatura, lo que lo convierte en un ejemplo didáctico reproducible para cursos de NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con pesos en fp16, aproximadamente 1,75 GB solo para los pesos (873M × 2 bytes); en fp32, unos 3,5 GB. En cuantización de 8 bits, alrededor de 0,9 GB, y en 4 bits, unos 0,45 GB, aunque el modelo no publica variantes GGUF oficiales.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM para fp16 (GTX 1650, RTX 3050, T4). Para mayor throughput, RTX 4090, A10G, L4 o A100.
- **Cabe en GPU de consumo**: sí, en la práctica totalidad de GPU consumer modernas, incluidas las integradas con suficiente memoria compartida en CPU.
- **Opciones de despliegue**: transformers con safetensors (formato nativo publicado); vLLM y TGI son compatibles con arquitecturas Qwen, aunque no hay confirmación explícita para esta revisión concreta de Qwen3.5; llama.cpp y Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada. Por el tamaño, se espera latencia de decodificación muy baja (del orden de decenas de milisegundos por token en GPU moderna), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| retogo/qwen3.5-0.8b-rag-sft-open | 873M | no disponible | Apache-2.0 | Hugging Face | Ajuste SFT para RAG en japones |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache-2.0 (presumible, no confirmado) | Hugging Face | Modelo generalista sin ajuste RAG |
| Modelos QA japoneses de tamano similar | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de resultados de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación cualitativa más directa es con el modelo base, del que este es un ajuste fino especializado.

## Limitaciones y advertencias

- **Idioma**: el entrenamiento es casi exclusivamente en japonés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente para tareas de QA extractivo.
- **Sesgos**: los datasets de origen (Wikipedia japonesa, JGLUE, JaQuAD, etc.) heredan los sesgos de sus fuentes, incluyendo sesgo de representación de personalidades y temas. No se documenta ningún proceso de mitigación.
- **Alucinación**: aunque el entrenamiento filtró ejemplos donde la respuesta estaba en el contexto recuperado, el modelo sigue siendo un generador autoregresivo y puede producir respuestas no respaldadas por el contexto, especialmente si la recuperación falla.
- **Dependencia del retriever**: el rendimiento en producción depende críticamente de la calidad del sistema de recuperación; el modelo no está diseñado para responder sin contexto documental.
- **Falta de documentación**: no se especifican hiperparámetros, número de tokens de entrenamiento, configuración de LoRA ni evaluación. Esto dificulta la reproducibilidad y la estimación de riesgos.
- **Licencia y datos**: el modelo se distribuye como Apache-2.0, pero los datasets de entrenamiento tienen licencias CC BY-SA (3.0 y 4.0) y Apache-2.0. El uso comercial del modelo es posible según la licencia del modelo, pero la obligación de atribución de las fuentes de datos subyacentes debe evaluarse con cuidado.
- **Repositorio de 21 GB**: incluye checkpoints de entrenamiento además de los pesos finales; conviene descargar solo los archivos necesarios para evitar consumo innecesario de almacenamiento.
- **Madurez**: modelo con 219 descargas y 0 likes, publicado en el contexto de un curso; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/retogo/qwen3.5-0.8b-rag-sft-open
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Dataset JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Dataset NIILC QA: https://github.com/mynlp/niilc-qa
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
