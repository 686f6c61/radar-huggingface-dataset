# ThakiCloud/SKILLRET-Edge-109M

## Resumen

SKILLRET-Edge-109M es un modelo de embeddings tipo bi-encoder de 109,5 millones de parámetros, desarrollado por ThakiCloud y afinado a partir de Snowflake/snowflake-arctic-embed-m. Su tarea no es la generación de texto, sino la recuperación de habilidades (skill retrieval): dado un catálogo de skills descritas en lenguaje natural y una petición del usuario, devolver la habilidad más adecuada. Está pensado para ejecutarse en CPU junto al agente, sin depender de GPU.

El modelo se obtiene por destilación de conocimiento desde un profesor mayor, ThakiCloud/SKILLRET-Embedding-0.6B, con un peso de destilación de 0,7 y una pérdida InfoNCE multi-positiva sobre 1-3 ejemplos correctos por consulta. En el split de test público de ThakiCloud/SKILLRET (4.392 consultas y 6.006 skills) alcanza un NDCG@10 de 79,18, ligeramente por encima del profesor (78,48), aunque esa diferencia no se ha validado con una prueba pareada y no debe interpretarse como ventaja significativa.

Su relevancia actual reside en la eficiencia: el checkpoint fp16 ocupa 219 MB y las variantes cuantizadas bajan hasta 68,4 MB en int3, manteniendo el NDCG@10 en 78,04. Esto permite integrar la selección de herramientas en agentes desplegados en entornos con recursos limitados, incluidos dispositivos de borde, con latencia baja y sin infraestructura de aceleración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder (BERT), base Snowflake/snowflake-arctic-embed-m |
| Parametros totales | 109.482.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | max_length=256 en evaluacion (no se especifica el maximo de entrenamiento) |
| Tipos de cuantizacion | fp16, int8/g16, int4/g16, int3/g16 (INT2/ternario solo probado en el profesor, no en este modelo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; libreria sentence-transformers; compatible con text-embeddings-inference y endpoints |
| Pooling | CLS, embeddings normalizados L2 |
| Prefijo de consulta | Vacio (consultas codificadas sin instruccion; ver query_prefix.json) |
| Tamano en disco | 219,0 MB fp16; 136,9 MB int8/g16; 82,0 MB int4/g16; 68,4 MB int3/g16 |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

Se trata de un bi-encoder basado en BERT, derivado por fine-tuning de Snowflake/snowflake-arctic-embed-m. Codifica consultas y descripciones de skills de forma independiente y compara sus representaciones mediante similitud coseno tras normalización L2, usando pooling CLS. La ventana de evaluación es de 256 tokens, suficiente para descripciones de habilidades y peticiones cortas.

El entrenamiento combina destilación de conocimiento desde ThakiCloud/SKILLRET-Embedding-0.6B con kd_weight=0,7 y una pérdida InfoNCE multi-positiva sobre 1-3 ejemplos correctos por consulta, durante 12 épocas con schedule coseno. La época se seleccionó sobre un holdout disjunto por skill, sin tocar el split de test. El dataset empleado es ThakiCloud/SKILLRET. Un detalle crítico documentado por el autor: el prefijo de consulta debe ser idéntico en entrenamiento y evaluación; un desajuste produjo una variación de +8,84 pp en un mismo checkpoint y generó un falso resultado en el que la cuantización parecía superar a fp16.

## Capacidades

- Recuperación de skills: dado un catálogo de habilidades y una petición en lenguaje natural, devuelve las más relevantes mediante similitud de embeddings.
- Feature extraction: genera embeddings de frases para búsqueda semántica y ranking.
- Integración en agentes: selección de herramientas en pipelines de agentes multi-paso.
- Ejecución en CPU y en dispositivo: el tamaño reducido permite inferencia local junto al agente.
- Cuantización agresiva con pérdida mínima: int8 e int4 mantienen el NDCG@10 de fp16; int3 cede 1,14 pp.
- Búsqueda en catálogos grandes: evaluado sobre 6.006 skills con 4.392 consultas.
- Idiomas: únicamente inglés.
- No soporta generación de texto, tool calling nativo, visión ni audio: es un modelo de embeddings, no un LLM.

## Casos de uso

- Selección de herramientas en agentes: antes de ejecutar una acción, el agente codifica la petición del usuario y la compara contra el catálogo de skills para elegir la adecuada; el modelo cabe en CPU y no compite por GPU con el LLM principal.
- Enrutamiento de peticiones en asistentes: clasificar la intención del usuario y dirigirla al módulo o skill correcto en arquitecturas de microservicios.
- Despliegue en dispositivos de borde: con 68,4 MB en int3 o 82,0 MB en int4, puede ejecutarse en portátiles, mini-PC o entornos sin GPU para asistentes locales.
- Búsqueda semántica sobre documentación de APIs: indexar descripciones de endpoints y recuperar el más relevante para una consulta en lenguaje natural.
- Filtrado previo en pipelines RAG de agentes: reducir el conjunto de skills candidatas antes de una etapa más costosa, aprovechando su bajo coste de inferencia.
- Servicio de embeddings en producción: desplegable con text-embeddings-inference o mediante endpoints compatibles, con requisitos de memoria mínimos.
- Evaluación y benchmarking interno: modelo de referencia ligero para comparar estrategias de recuperación sin incurrir en costes de GPU.

## Benchmarks y rendimiento

Resultados sobre el split de test público ThakiCloud/SKILLRET (revisión a050ad2, 4.392 consultas / 6.006 skills), métrica NDCG@10:

| Variante | Tamano en disco | NDCG@10 | vs profesor |
|---|---|---|---|
| SKILLRET-Embedding-0.6B (profesor) | 1191,6 MB | 78,48 | — |
| fp16 | 219,0 MB | 79,18 ± 0,42 | 100,9% |
| int8 / g16 | 136,9 MB | 79,18 ± 0,42 | 100,9% |
| int4 / g16 | 82,0 MB | 79,21 ± 0,42 | 100,9% |
| int3 / g16 | 68,4 MB | 78,04 ± 0,44 | 99,4% |

El error estándar de la media por consultas es de aproximadamente ±0,42-0,45; diferencias por debajo de 1 pp no deben interpretarse como rankings. La ventaja de 0,70 pp sobre el profesor no se ha sometido a prueba pareada. No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de la recuperación de skills (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM: no requiere GPU; el checkpoint fp16 ocupa 219 MB y las variantes cuantizadas entre 68,4 y 136,9 MB, por lo que la inferencia en CPU es viable con pocos cientos de MB de RAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) acelera la codificación por lotes, pero no es necesaria; también funciona en A100/H100 para despliegues de alto throughput.
- GPU consumer: cabe holgadamente en cualquier GPU consumer e incluso en iGPU y dispositivos de borde.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, endpoints compatibles; cuantización int8/int4/int3 disponible.
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible; el autor reporta latencias del profesor por separado, pero no se detallan aquí.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NDCG@10 (SkillRet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKILLRET-Edge-109M | 109,5 M | 256 (eval) | 79,18 | Apache 2.0 | Hugging Face |
| SKILLRET-Embedding-0.6B (profesor) | no disponible (aprox. 0,6 B) | no disponible | 78,48 | no disponible | Hugging Face |
| Snowflake/snowflake-arctic-embed-m (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de la base sin fine-tuning ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta consultas ni descripciones en castellano u otros idiomas.
- Tarea específica: no genera texto ni realiza razonamiento; únicamente produce embeddings para recuperación.
- Contrato de prefijo: las consultas deben codificarse sin prefijo de instrucción; un desajuste entre entrenamiento y evaluación puede alterar los resultados hasta 8,84 pp.
- Diferencia con el profesor no validada: la ventaja de 0,70 pp sobre el profesor no se ha comprobado con prueba pareada; no debe citarse como superioridad significativa.
- Split de referencia: la model card del paper de SkillRet reporta un split de 4.997 consultas / 6.660 skills que no está en el dataset público; no deben convertirse cifras entre ambos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la recuperación puede devolver una skill incorrecta si la descripción del catálogo es ambigua o el vocabulario difiere del de entrenamiento.
- Cuantización: int3 supone una pérdida real de 1,14 pp; INT2/ternario no se ha validado en este modelo.
- Sesgos: no documentados en la información disponible; al entrenarse solo con el dataset ThakiCloud/SKILLRET, puede heredar los sesgos de composición de dicho catálogo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Modelo profesor: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-0.6B
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-m
- Blog técnico (inglés): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog técnico (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- Paper de referencia: arXiv 2605.05726
- Paper de referencia: arXiv 2609.16391
