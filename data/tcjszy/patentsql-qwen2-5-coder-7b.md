# tcjszy/PatentSQL-Qwen2.5-Coder-7B

## Resumen

PatentSQL-Qwen2.5-Coder-7B es un modelo de lenguaje especializado en text-to-SQL y generación de Query DSL para Elasticsearch, orientado a la consulta de bases de datos de patentes chinas. Lo desarrolla el usuario tcjszy y parte del modelo base Qwen/Qwen2.5-Coder-7B-Instruct, sobre el que se aplica un ajuste fino supervisado con Unsloth, cuantización 4-bit QLoRA y enmascaramiento de pérdida solo en la respuesta (response-only loss masking). El resultado es un modelo de 7.615.616.512 parámetros que traduce lenguaje natural en chino a sentencias SQL ejecutables sobre MySQL 8.0 y a JSON de consulta para Elasticsearch 8.x.

El modelo resuelve un problema concreto de ingeniería: la construcción fiable de consultas analíticas sobre un esquema de datos de patentes con múltiples tablas, enumeraciones con jerga interna, cálculos de tasas de concesión y agregaciones facetadas. Frente al modelo base sin ajustar, la model card reporta una mejora de la tasa de SQL válido del 70,83 % al 96,67 % y de la exactitud de ejecución (EX) del 17,5 % al 87,5 % en un conjunto de evaluación independiente de 120 consultas SQL y 40 consultas ES DSL ejecutadas contra una base real de 20.000 patentes.

Es relevante para equipos que necesitan desplegar un agente de consulta de datos de forma privada y de bajo coste: el modelo se distribuye con licencia Apache 2.0, admite ejecución en CPU mediante una versión GGUF Q4_K_M de 4,68 GB y expone una cadena de razonamiento en chino antes de emitir el código final. Su ámbito es acotado (dominio de patentes, idiomas chino e inglés, dos motores concretos), lo que conviene tener en cuenta al evaluar su adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA sobre Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | 4-bit QLoRA durante el entrenamiento; GGUF Q4_K_M publicado (4,68 GB); safetensors en bfloat16 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, inicializado desde Qwen2.5-Coder-7B-Instruct (7.615.616.512 parámetros). El ajuste se realizó con Unsloth en configuración 4-bit QLoRA, es decir, los pesos base se congelan en precisión reducida y se entrenan adaptadores de bajo rango. Se aplicó response-only loss masking, de modo que la pérdida se calcula únicamente sobre los tokens de la respuesta (la cadena de razonamiento y el SQL o JSON generados), no sobre el prompt del sistema ni la pregunta del usuario. Esto concentra el aprendizaje en el formato de salida deseado.

Los datos de entrenamiento proceden del dataset publicado tcjszy/cn-patent-text2sql-es-dataset, construido a partir de 100.000 registros de patentes chinas públicas y desensibilizadas, según la model card. El modelo aprende a emitir primero un bloque de razonamiento en chino con la descomposición del criterio de negocio y la localización de campos, y después un bloque de código ejecutable (SQL o JSON). No se documentan en la información disponible detalles sobre volumen total de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO; el procedimiento descrito es ajuste supervisado (SFT).

## Capacidades

- Generación de SQL para MySQL 8.0: consultas con JOIN entre múltiples tablas, decodificación de enumeraciones con jerga interna, cálculo de tasas de concesión y de validez, y uso de funciones de ventana.
- Generación de Query DSL para Elasticsearch 8.x: `multi_match` con pesos, cláusulas `bool` de exclusión, agregaciones `terms` y `date_histogram`.
- Cadena de razonamiento explícita mediante etiquetas think: primero analiza el criterio de negocio y la localización de campos en chino, después emite el código.
- Formato de salida estructurado: bloques de código SQL delimitados y JSON para ES DSL.
- Integración en pipelines de agentes: la model card describe su uso junto con enrutado de intención (MySQL frente a ES), barreras de seguridad contra inyección (prohibición de escrituras, bloqueo de inyección multi-sentencia, adición automática de `LIMIT`, lista blanca de 42 campos en ES) y un bucle de autorreparación try-catch sobre errores de ejecución.
- Capacidades multilingües limitadas a chino e inglés, con el chino como idioma principal de interacción y de datos.
- No se documentan capacidades de visión, audio ni tool calling genérico más allá del flujo de agente descrito.

## Casos de uso

- Asistente interno de consulta de patentes: un analista formula en chino preguntas como el número de invenciones válidas en una provincia y el modelo genera el SELECT con los filtros de estado y la regla `is_del = 0`, listo para ejecutar contra MySQL.
- Panel de estadísticas de concesión: cálculo de tasas de concesión y de validez mediante agregaciones y funciones de ventana, adecuado para informes periódicos sobre carteras de patentes.
- Búsqueda facetada sobre Elasticsearch: generación de consultas `multi_match` con pesos y agregaciones `terms` y `date_histogram` para explorar patentes por clasificación IPC, fecha o solicitante.
- Agente conversacional de datos con enrutado de intención: el modelo se integra detrás de un router que decide entre MySQL y ES y aplica barreras de seguridad antes de ejecutar la consulta.
- Autorreparación de consultas en producción: el bucle try-catch captura el error de la base de datos y realimenta al modelo para que corrija la sentencia, reduciendo la intervención manual.
- Despliegue privado en entornos con requisitos de confidencialidad: la versión GGUF Q4_K_M permite ejecución en CPU o en una sola GPU dentro de la red corporativa, sin enviar datos a servicios externos.
- Prototipado rápido de interfaces de consulta en lenguaje natural sobre catálogos de patentes, usando el espacio de demostración en Hugging Face como referencia de integración.

## Benchmarks y rendimiento

Resultados de la model card sobre un conjunto de evaluación independiente no visto en entrenamiento: 120 consultas de patentes para MySQL y 40 para ES DSL, ejecutadas contra una base real de 20.000 patentes públicas chinas.

| Evaluacion | SQL valido | Exactitud de ejecucion (EX) | Conformidad con lista blanca ES | Consistencia de ejecucion ES | Tiempo medio (ms) |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B base (sin ajuste) | 70,83 % | 17,5 % | 67,5 % | 2,5 % | 2269,2 |
| PatentSQL-7B (SFT) | 96,67 % | 87,5 % | 100,0 % | 77,5 % | 2041,7 |
| PatentSQL-7B + agente (barreras y autorreparacion) | 96,67 % | 87,5 % | 100,0 % | 77,5 % | 2197,4 |

La model card atribuye más del 50 % de los errores SQL a comparación estricta de columnas (el modelo proyecta solo las columnas pedidas y la respuesta de referencia incluye columnas auxiliares de ordenación), y la mayoría de los errores ES a diferencias en los nombres de los buckets de agregación pese a coincidir el total de aciertos; afirma una exactitud semántica de ES superior al 90 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 15,3 GB en bfloat16 (tamaño del repo de 15,2 GB); aproximadamente 5 GB con la cuantización GGUF Q4_K_M de 4,68 GB.
- GPU recomendadas: una GPU de 24 GB (RTX 4090, L4, A10) basta para bfloat16; A100 o H100 para mayor throughput y lotes grandes. La versión Q4_K_M cabe en GPUs de consumo de 8 GB y en CPU.
- Cabe en GPU de consumo: sí, con la versión GGUF Q4_K_M en GPUs de 8 GB o mediante ejecución en CPU.
- Opciones de despliegue: Transformers con `device_map="auto"`, llama.cpp y Ollama (comando `ollama run hf.co/tcjszy/PatentSQL-Qwen2.5-Coder-7B-GGUF:Q4_K_M`), y servidores compatibles con GGUF. No se documenta soporte específico para vLLM o TGI en la información disponible.
- Latencia y throughput: la model card reporta un tiempo medio de 2041,7 ms por consulta en la configuración de evaluación descrita; no se detalla el hardware empleado ni el throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PatentSQL-Qwen2.5-Coder-7B | 7,6 B | no disponible | Text-to-SQL MySQL y ES DSL para patentes chinas, con razonamiento | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | no disponible | Modelo general de código y texto, base de este ajuste | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 B | no disponible | Modelo general de código de menor tamaño | Apache 2.0 | Hugging Face |

La comparación con alternativas especializadas en text-to-SQL de dominio general no está disponible en la información proporcionada. El contraste más directo y documentado es frente al modelo base sin ajustar, cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- Dominio acotado: el ajuste está orientado a esquemas de patentes chinas y a los motores MySQL 8.0 y Elasticsearch 8.x; su rendimiento fuera de ese esquema o de esos motores no está documentado.
- Idiomas: solo chino e inglés, con el chino como idioma principal; el rendimiento en castellano no está evaluado.
- Alucinación de esquema: como todo modelo text-to-SQL, puede referenciar columnas o tablas inexistentes; la model card recomienda validación contra el esquema y el bucle de autorreparación.
- Ambigüedad temporal en lenguaje natural: la model card reconoce errores en límites de fecha, por ejemplo generar `> '2019-12-31'` en lugar de `>= '2019-01-01'` para "después de 2019".
- Errores de generalización de reglas: en una minoría de casos (3,3 % de errores duros según la model card) aplica la regla `is_del = 0` de la tabla principal a tablas de diccionario.
- Dependencia de barreras externas: las garantías de seguridad (prohibición de escrituras, bloqueo de inyección, `LIMIT` automático, lista blanca de campos) las aporta el pipeline de agente, no el modelo por sí solo; no debe conectarse directamente a una base de datos sin esas capas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre exactitud en dominios distintos del evaluado.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; al entrenarse sobre patentes chinas públicas, puede heredar sesgos de cobertura y terminología de esa fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tcjszy/PatentSQL-Qwen2.5-Coder-7B
- Versión GGUF: https://huggingface.co/tcjszy/PatentSQL-Qwen2.5-Coder-7B-GGUF
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/tcjszy/cn-patent-text2sql-es-dataset
- Demostración interactiva: https://huggingface.co/spaces/tcjszy/patent-data-agent
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
