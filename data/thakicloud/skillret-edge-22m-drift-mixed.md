# ThakiCloud/SKILLRET-Edge-22M-drift-mixed

## Resumen

SKILLRET-Edge-22M-drift-mixed es un bi-encoder de 22,7 millones de parámetros desarrollado por ThakiCloud para la recuperación de habilidades (skill retrieval) en agentes de IA. Se trata de una cuantización en precisión mixta del modelo base ThakiCloud/SKILLRET-Edge-22M, donde la asignación de bits por módulo no es uniforme sino que se decide mediante una señal de deriva (drift) sin etiquetas de relevancia. Mantiene la misma arquitectura, tokenizador y contrato de consulta que la variante int4 del mismo autor.

La propuesta técnica es demostrar una metodología de asignación de bits alternativa: 12 unidades de asignación se cuantizan a 2, 3 o 4 bits y un programa entero exhaustivo elige la anchura que minimiza la deriva predicha bajo un presupuesto estricto de bytes, con escalas fp16 y ceros por grupo de 16. El resultado ocupa 14,1 MB empaquetados, 15,0 MB de descarga total y 14,0 MB de pesos en memoria con el cargador de bajo bit, con 5,00 bits por peso contados sobre los ficheros.

Es relevante porque la recuperación de herramientas y habilidades en agentes suele plantearse con modelos grandes; esta familia demuestra que un bi-encoder de 22,7M puede ejecutarse en CPU o dispositivo con calidad de recuperación cercana a la referencia fp16 (74,57 frente a 75,25 de NDCG@10 sobre el split de test público ThakiCloud/SKILLRET, con 4.392 consultas y 6.006 habilidades).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT bi-encoder (biblioteca sentence-transformers, módulo custom `skillret_lowbit.py`) |
| Parámetros totales | 22,7M |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Entrenamiento/evaluación a 256 tokens; `tokenizer_config.json` anuncia 512, pero el autor recomienda `truncation=True, max_length=256` |
| Tipos de cuantizacion | Precisión mixta con asignación por deriva: 2, 3 y 4 bits por unidad de asignación, con escala fp16 y cero por grupo de 16; 5,00 bits por peso medidos en los ficheros |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario `model-drift-mixed-g16.bin` (14,1 MB) más `model-side-fp16.safetensors` (69 kB); no hay safetensors en formato `transformers` en la raíz |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en BERT de 22,7M de parámetros que convierte consultas y descripciones de habilidades en embeddings comparables por similitud coseno. El repo es una cuantización del base model ThakiCloud/SKILLRET-Edge-22M y comparte arquitectura, tokenizador y contrato de consulta con `ThakiCloud/SKILLRET-Edge-22M-int4`.

La innovación principal es el esquema de cuantización: se definen 12 unidades de asignación (por ejemplo, `embedding.v0` a `embedding.v3`, que cubren cuartiles de filas de la matriz de embeddings, con 2,93M de parámetros cada una). Cada unidad se cuantiza por separado a 2, 3 o 4 bits y se mide la deriva de los embeddings de salida como la media de (1 − coseno) entre la salida en precisión completa y la cuantizada, promediada sobre 1.500 habilidades y 150 consultas de calibración. Sin usar etiquetas de relevancia, un programa entero exhaustivo selecciona la anchura de bits por unidad que minimiza la deriva predicha bajo un presupuesto duro de bytes. El orden de deriva se reprodujo en mitades disjuntas de calibración (Spearman 1,000 con 75/150/300/600 consultas), mientras que el orden basado en etiquetas no fue reproducible (−0,29 a +0,34).

La calidad de recuperación se evalúa sobre el split de test público ThakiCloud/SKILLRET (4.392 consultas, 6.006 habilidades). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de embeddings para extracción de características (pipeline `feature-extraction`).
- Recuperación de habilidades y herramientas para agentes (skill retrieval) mediante similitud semántica en un espacio de embeddings compartido.
- Ejecución en dispositivo (on-device) y en CPU gracias a los 14 MB de pesos empaquetados.
- Cuantización de bajo bit con carga directa mediante `trust_remote_code=True` y el módulo `skillret_lowbit.py`.
- Compatibilidad con endpoints de tipo text-embeddings-inference según los tags del repo.
- Soporte multilingüe limitado al inglés: no se declaran otros idiomas.
- No se documentan capacidades de razonamiento generativo, matemáticas, código, visión, tool calling ni agentes más allá de la recuperación de habilidades.

## Casos de uso

- Enrutamiento de habilidades en agentes: dado un mensaje de usuario y un catálogo de 6.006 habilidades, el modelo genera el embedding de la consulta y recupera las diez habilidades más relevantes con NDCG@10 de 74,57 sobre el split de test, sirviendo de primera etapa antes de un razonador LLM.
- Selección de herramientas en pipelines de function calling: el bi-encoder indexa descripciones de funciones y recupera las candidatas para una petición concreta, reduciendo el número de herramientas que se pasan al modelo generativo.
- Despliegue en dispositivos con recursos limitados: los 14 MB de pesos empaquetados y los 14,0 MB en memoria permiten ejecutar la recuperación en CPU o en un dispositivo móvil sin GPU dedicada.
- Servicio de recuperación de bajo coste en producción: con 15,0 MB de descarga total y compatibilidad con endpoints de text-embeddings-inference, encaja en servicios que requieren latencia baja y memoria reducida.
- Indexación local de documentación técnica de una organización: se generan embeddings de fichas internas con `max_length=256` y se realiza búsqueda semántica sin salir del entorno.
- Evaluación de técnicas de cuantización: el repo incluye comparativas con variantes uniformes int4, int3 e int2 y tests bootstrap emparejados, por lo que sirve de referencia para investigar asignación de bits por deriva.
- Filtrado previo en sistemas RAG de herramientas: recupera fragmentos descriptivos de habilidades relevantes para consultas de usuario antes de un segundo reranker.

## Benchmarks y rendimiento

Resultados sobre el split de test público ThakiCloud/SKILLRET (4.392 consultas, 6.006 habilidades):

| Variante | Tamaño empaquetado | NDCG@10 | Nota |
|---|---|---|---|
| fp16 | 45,4 MB | 75,25 | referencia |
| int4 / g16 (uniforme) | 17,0 MB | 75,14 | mejor calidad según la ficha de int4 |
| drift-mixed / g16 (este repo) | 14,1 MB | 74,57 | bytes de int3, +0,65 pp sobre int3 |
| int3 / g16 (uniforme) | 14,2 MB | 73,82 | no disponible más detalle |
| int2 / g16 (uniforme) | 11,9 MB | 59,73 | 4,18 bits reales, sin ahorro frente a int4 g128 |

Contrastes con bootstrap emparejado por consulta (5.000 remuestreos, mismo protocolo):

| Contraste | Δ NDCG@10 [IC 95%] |
|---|---|
| drift-mixed (14,1 MB) − int3 uniforme g16 (14,65 MB, mismo protocolo) | +0,65 pp [+0,35, +0,96] |
| drift-mixed con el mismo presupuesto de 5,2 bits reales − int3 uniforme | +0,98 pp [+0,64, +1,33] |
| drift-mixed − int2 uniforme g16 | +14,83 pp [+14,08, +15,59] |
| drift-mixed − asignación supervisada por etiquetas (ΔNDCG por módulo, mismo presupuesto) | +0,71 pp [+0,43, +0,99] |
| drift-mixed − 5 asignaciones aleatorias al mismo número de bytes | +7,7 a +9,6 pp (todos los IC excluyen 0) |

A 4,5 bits reales (~12,7 MB), la asignación por deriva mantiene 70,42 donde int2 uniforme da 59,73 e int3 uniforme no cabe. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Pesos en memoria: 14,0 MB con el cargador empaquetado; 90,9 MB si se carga la copia fp16 antigua en fp32.
- Descarga total por carga por defecto: 15,0 MB (14,1 MB de `model-drift-mixed-g16.bin` más 69 kB de `model-side-fp16.safetensors` y ficheros auxiliares).
- VRAM: el modelo cabe holgadamente en cualquier GPU consumer; con 14 MB de pesos el requisito es mínimo y puede ejecutarse en CPU.
- GPU recomendadas: no aplica de forma específica; cualquier GPU con soporte de PyTorch funciona, y el caso de uso declarado es on-device y CPU.
- Despliegue: `sentence-transformers` con `trust_remote_code=True`, text-embeddings-inference (tags `text-embeddings-inference` y `endpoints_compatible`). No se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de compatibilidad: `SentenceTransformer(...)` sin `trust_remote_code=True` falla con `ModuleNotFoundError`; `transformers.AutoModel.from_pretrained(...)` falla con `OSError` porque no hay pesos en formato `transformers` en la raíz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | NDCG@10 (SKILLRET test) | Licencia | Tamaño empaquetado |
|---|---|---|---|---|---|
| SKILLRET-Edge-22M-drift-mixed | 22,7M | entrenado a 256 tokens | 74,57 | Apache 2.0 | 14,1 MB |
| SKILLRET-Edge-22M-int4 | 22,7M | entrenado a 256 tokens | 75,14 | Apache 2.0 | 17,0 MB |
| SKILLRET-Edge-22M-int3 | 22,7M | entrenado a 256 tokens | 73,82 | Apache 2.0 | 14,2 MB |
| SKILLRET-Edge-22M-int2 | 22,7M | entrenado a 256 tokens | 59,73 | Apache 2.0 | 11,9 MB |
| ThakiCloud/SKILLRET-Edge-22M (fp16) | 22,7M | entrenado a 256 tokens | 75,25 | Apache 2.0 | 45,4 MB |

Las cuatro variantes cuantizadas son del mismo autor y la comparativa se realiza bajo un único protocolo según el README. No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La ganancia frente a int3 uniforme es real pero inferior a un punto porcentual (+0,65 pp); el valor de la técnica está en el ordenamiento de asignaciones, no en una mejora grande de calidad.
- No está soportado el multilingüe: el modelo solo declara inglés.
- Si se tokeniza con la longitud por defecto del `tokenizer_config.json` (512) en lugar de `max_length=256`, los embeddings de entradas largas cambian; el autor recomienda usar `truncation=True, max_length=256`.
- Cambio incompatible en diciembre de 2026: la raíz ya no contiene pesos en formato `transformers`; el código antiguo que no use `trust_remote_code=True` falla. Para reproducir el comportamiento previo hay que fijar `revision="fp16-compat"`.
- La asignación basada en etiquetas no fue reproducible en calibración (Spearman entre −0,29 y +0,34); no se recomienda su uso pese a reportarse como contraste.
- Al ser un modelo de embeddings y no generativo, el riesgo de alucinación se traslada a la recuperación de habilidades poco relevantes; no se proporcionan métricas de calibración de similitud.
- Licencia Apache 2.0: sin restricciones de uso comercial declaradas, pero se recomienda revisar los términos del dataset ThakiCloud/SKILLRET para datos derivados.
- El cargador es un módulo custom (`skillret_lowbit.py`), lo que implica ejecución de código remoto y una dependencia adicional de seguridad en producción.
- Contador de parámetros sin verificar y número de descargas bajo (53) con 0 likes en el momento de la consulta; el modelo es reciente (actualización 23 de diciembre de 2026).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-22M-drift-mixed
- Modelo base: https://huggingface.co/ThakiCloud/SKILLRET-Edge-22M
- Variante int4: https://huggingface.co/ThakiCloud/SKILLRET-Edge-22M-int4
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Blog de ingeniería (inglés): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog de ingeniería (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- Papers referenciados en los tags: arxiv:2605.05726, arxiv:2609.16391, arxiv:2610.09227
