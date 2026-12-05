# ThakiCloud/SKILLRET-Edge-22M

## Resumen

SKILLRET-Edge-22M es un bi-encoder de 22,7 millones de parámetros desarrollado por ThakiCloud para la recuperación de habilidades (skill retrieval) en agentes basados en LLM. Su función es, dada una petición en lenguaje natural, seleccionar la habilidad correcta dentro de un catálogo de miles de entradas. Deriva por destilación de conocimiento del modelo profesor ThakiCloud/SKILLRET-Embedding-0.6B, que a su vez parte de Snowflake/snowflake-arctic-embed-xs, y está pensado para ejecutarse en CPU junto al propio agente, sin necesidad de GPU.

El modelo ocupa 45,4 MB en fp16 y 17,0 MB en int4 con agrupación de 16, lo que lo sitúa en la categoría de modelos de embedding realmente desplegables en dispositivos. Sobre el split de test público de ThakiCloud/SKILLRET (4.392 consultas y 6.006 habilidades) alcanza un NDCG@10 de 75,26, es decir, el 95,9 % del rendimiento del profesor de 0,6B con un tamaño 26 veces menor.

Su relevancia actual radica en que resuelve un cuello de botella habitual en arquitecturas de agentes: la selección de herramientas o habilidades a escala, que normalmente se delega a un LLM grande. Este modelo permite hacerlo con latencias de milisegundos en CPU (3,1 ms p50 en un AMD EPYC 9355 y 6,5 ms en un Apple M4 Pro), lo que facilita su integración en bucles de agente con requisitos estrictos de latencia y coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bi-encoder tipo BERT (base: Snowflake/snowflake-arctic-embed-xs) |
| Parámetros totales | 22.713.216 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens en evaluación (max_length) |
| Tipos de cuantización | fp16, int8/g16, int4/g16, int3/g16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |
| Pooling | CLS, embeddings L2-normalizados |
| Tamaño en disco | 45,4 MB (fp16), 28,4 MB (int8/g16), 17,0 MB (int4/g16), 14,2 MB (int3/g16) |
| Prefijo de consulta | Ninguno (consultas codificadas en crudo, según query_prefix.json) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder bidireccional de tipo BERT con 22,7 millones de parámetros, inicializado desde Snowflake/snowflake-arctic-embed-xs y afinado como bi-encoder para similitud semántica. Emplea pooling CLS y normalización L2 de los embeddings, con una longitud máxima de 256 tokens en la fase de evaluación. La salida es un vector denso que se compara por producto escalar contra los embeddings del catálogo de habilidades.

El entrenamiento se basa en destilación de conocimiento desde ThakiCloud/SKILLRET-Embedding-0.6B, con un peso de destilación (kd_weight) de 0,7 y una pérdida InfoNCE multi-positivo sobre entre 1 y 3 ejemplos positivos por consulta. Se ejecutaron 12 épocas con un scheduler coseno, y la época final se seleccionó sobre un holdout disjunto por habilidad, sin usar el split de test para la selección. El dataset de entrenamiento es ThakiCloud/SKILLRET. Una innovación destacable es la disciplina del contrato de prefijos: el repositorio incluye query_prefix.json con `resolved: ""`, de modo que las consultas se codifican sin prefijo de instrucción; el autor documenta que una inconsistencia entre el prefijo de entrenamiento y el de evaluación puede provocar una variación de 8,84 puntos porcentuales en el mismo checkpoint.

## Capacidades

- Generación de embeddings de texto para recuperación semántica (feature-extraction), no genera texto.
- Recuperación de habilidades y herramientas (skill retrieval) a partir de peticiones en lenguaje natural.
- Ranking de candidatos dentro de catálogos grandes mediante similitud coseno sobre vectores normalizados.
- Ejecución en CPU con latencias de pocos milisegundos, apta para despliegue on-device.
- Compatible con Text Embeddings Inference (TEI) y con endpoints compatibles según los tags del repositorio.
- Soporte de cuantización agresiva (hasta int3) con pérdida mínima de calidad medida.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Selección de herramientas en agentes LLM: dado un mensaje del usuario, el modelo codifica la consulta y la compara contra los embeddings precalculados del catálogo de herramientas; con 3,1 ms p50 en CPU permite re-evaluar el catálogo en cada turno de la conversación sin penalizar la latencia del agente.
- Enrutamiento de peticiones en asistentes de atención al cliente: clasificar la consulta entrante hacia el flujo o skill adecuado (facturación, devoluciones, soporte técnico) usando el catálogo como índice vectorial, con la ventaja de que el modelo cabe en 17 MB en int4 y puede desplegarse en el mismo contenedor que el orquestador.
- Orquestación de pipelines de automatización: en un sistema de CI/CD o de tareas programadas, el modelo traduce la descripción de la tarea a la habilidad registrada correspondiente, reduciendo el número de llamadas al LLM grande a una sola verificación.
- Prefiltrado en sistemas RAG de documentación técnica: usar el modelo como primera etapa de recuperación sobre un índice de fragmentos cortos (hasta 256 tokens), dejando el re-ranking fino a un cross-encoder mayor; su coste de 1,25 ms por ítem en lote de 32 en EPYC lo hace viable para índices de decenas de miles de entradas.
- Despliegue en dispositivos con recursos limitados: aplicaciones de escritorio, asistentes locales o entornos edge sin GPU pueden ejecutar el modelo en fp32 con PyTorch y cuatro hilos, manteniendo el 95,9 % del rendimiento del profesor de 0,6B.
- Deduplicación y agrupación semántica de descripciones de habilidades: comparar los embeddings de un catálogo entre sí para detectar skills redundantes o solapadas antes de publicarlo, aprovechando la normalización L2 y el producto escalar directo.
- Enrutamiento multiagente en sistemas con varios especialistas: seleccionar qué subagente debe atender una consulta comparando contra las descripciones de cada especialista, con la ventaja de que el modelo puede convivir con el agente en el mismo proceso.

## Benchmarks y rendimiento

Resultados sobre el split de test público de ThakiCloud/SKILLRET (4.392 consultas / 6.006 habilidades), métrica NDCG@10:

| Variante | Tamaño en disco | NDCG@10 | Respecto al profesor |
|---|---|---|---|
| SKILLRET-Embedding-0.6B (profesor) | 1191,6 MB | 78,48 | — |
| fp16 | 45,4 MB | 75,26 ± 0,45 | 95,9 % |
| int8 / g16 | 28,4 MB | 75,27 ± 0,45 | 95,9 % |
| int4 / g16 | 17,0 MB | 75,14 ± 0,45 | 95,7 % |
| int3 / g16 | 14,2 MB | 73,82 ± 0,46 | 94,1 % |
| Base sin entrenar | 90,9 MB | 50,07 ± 0,58 | 63,8 % |

La diferencia entre int4 y fp16 es de 0,12 puntos porcentuales (t pareada de 1,15), no estadísticamente significativa, con una reducción de tamaño de 2,7 veces. El error estándar del split es de aproximadamente ±0,45, por lo que diferencias inferiores a 1 punto no deben interpretarse como ranking.

Latencia en CPU, PyTorch, aritmética fp32, 4 hilos:

| Máquina | Consulta única p50 | Por ítem en lote de 32 |
|---|---|---|
| Apple M4 Pro, 4 hilos | 6,5 ms | 5,11 ms |
| AMD EPYC 9355, 4 hilos | 3,1 ms | 1,25 ms |

Medición separada y no comparable: el profesor de 0,6B exportado a ONNX con pesos INT8, en Apple M4 Pro con ONNX Runtime y longitud de secuencia 512, presenta p50 de 517,6 ms, p95 de 598,8 ms y p99 de 649,6 ms. El autor advierte explícitamente de que no deben dividirse ambas mediciones para calcular una aceleración, porque difieren runtime, precisión, número de hilos y longitud de entrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el modelo en fp32 ocupa aproximadamente 91 MB de memoria y en int4 unos 17 MB.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Cualquier GPU consumer (RTX 4090, RTX 3060) puede ejecutarlo, pero no aporta ventaja frente a CPU para este tamaño.
- Cabe en cualquier GPU consumer y en dispositivos de bajo consumo; también en CPU de portátil con 4 hilos.
- Opciones de despliegue: sentence-transformers con PyTorch, Text Embeddings Inference (TEI), ONNX Runtime, y endpoints compatibles según los tags del repositorio.
- Latencia y throughput: 6,5 ms p50 por consulta en Apple M4 Pro y 3,1 ms en AMD EPYC 9355 con 4 hilos; 5,11 ms y 1,25 ms por ítem respectivamente en lotes de 32, en fp32 con cuantización solo de pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | NDCG@10 (SKILLRET) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKILLRET-Edge-22M | 22,7 M | 256 | 75,26 | Apache 2.0 | Hugging Face |
| SKILLRET-Embedding-0.6B (profesor) | ~0,6 B | no disponible | 78,48 | no disponible en la información | Hugging Face |
| Snowflake/snowflake-arctic-embed-xs (base) | ~22 M | no disponible | 50,07 (sin entrenar) | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de retrieval de propósito general sobre el split SKILLRET en la información proporcionada, por lo que la comparación se limita a la familia SKILLRET y a su modelo base.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- Longitud máxima de 256 tokens en evaluación, insuficiente para documentos largos.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero sí puede producir recuperaciones incorrectas cuando la consulta es ambigua o el catálogo contiene habilidades solapadas.
- El error estándar del split es de ±0,45; diferencias inferiores a 1 punto porcentual no son rankings fiables.
- Es obligatorio mantener el mismo prefijo de consulta en entrenamiento y evaluación; el repositorio resuelve a cadena vacía (consultas en crudo). Una inconsistencia puede provocar variaciones de hasta 8,84 puntos porcentuales.
- El split de 4.997 consultas / 6.660 habilidades citado en la model card de los modelos de referencia de SkillRet no está en el dataset publicado; no deben convertirse resultados entre ambos splits.
- La cuantización a int3 reduce el NDCG@10 a 73,82, una caída de 1,44 puntos frente a fp16, superior al error estándar.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del dataset ThakiCloud/SKILLRET y del modelo base Snowflake.
- El modelo no genera texto ni razona; cualquier uso como LLM es inadecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-22M
- Modelo profesor: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-0.6B
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-xs
- Blog técnico (inglés): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog técnico (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- Paper SkillRet (arXiv 2605.05726): https://arxiv.org/abs/2605.05726
- Paper adicional (arXiv 2609.16391): https://arxiv.org/abs/2609.16391
