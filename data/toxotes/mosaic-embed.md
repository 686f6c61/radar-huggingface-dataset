# Toxotes/mosaic-embed

## Resumen

MOSAIC-Embed es un modelo de embeddings para recuperación de información (retrieval) especializado en el dominio financiero y bancario en turco. Lo desarrolla Toxotes (Mehmet Taha Toy y Ahmet Ali Süzen) como componente retriever del sistema MOSAIC, una arquitectura de generación aumentada por recuperación (RAG) federada y orientada a la privacidad para sucursales bancarias turcas. El modelo parte de intfloat/multilingual-e5-small, un transformer BERT de 117,6 millones de parámetros con embeddings de 384 dimensiones, y se afina sobre pares consulta-pasaje construidos a partir de documentos bancarios y financieros turcos.

La relevancia del modelo radica en su enfoque de entrenamiento: en lugar de afinar sobre pares instrucción-respuesta (como hacía su predecesor, Toxotes/mosaic-turkembed-finetuned, que rendía peor que su modelo base), esta versión se entrena sobre pares consulta-pasaje fuente, lo que mejora la recuperación de fragmentos concretos. En el benchmark de recuperación entre sucursales de MOSAIC, supera al modelo base en preguntas de tipo cloze (figura concreta en un pasaje) con un MRR@10 de 0,931 frente a 0,887.

El modelo está pensado para escenarios RAG donde cada sucursal mantiene su propio índice local y solo comparte los pasajes recuperados con la sede central, preservando la privacidad de los documentos. Su licencia MIT y su reducido tamaño lo hacen desplegable en hardware modesto, aunque su alcance lingüístico se limita al turco y su validación se circumscribe a una única colección documental institucional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT (base: intfloat/multilingual-e5-small) |
| Parámetros totales | 117.653.760 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32; compatible con cuantización estándar de sentence-transformers, no documentada por el autor) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería sentence-transformers) |
| Dimensión del embedding | 384 |
| Tamaño del repositorio | 0,5 GB |
| Prefijos requeridos | `query: ` para consultas, `passage: ` para pasajes (convención e5) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del encoder BERT de intfloat/multilingual-e5-small, que produce embeddings densos de 384 dimensiones. Sigue la convención e5 de prefijar consultas con `query: ` y pasajes con `passage: `, y se usa con normalización de embeddings para calcular similitud coseno mediante producto escalar.

El entrenamiento se realizó sobre 6.629 pares consulta-pasaje extraídos de 6.482 fragmentos, con 731 consultas de 720 fragmentos adicionales reservadas para selección de modelo. Las consultas se generaron con Qwen3-8B a partir de cada fragmento, más consultas cloze construidas a partir de oraciones que contienen una única cifra. Los pasajes son fragmentos de 600 caracteres con solapamiento de 120 caracteres, procedentes de textos financieros turcos (divulgaciones de empresas, documentos regulatorios y del banco central, y material de preguntas y respuestas bancarias). Se eliminaron todos los fragmentos que contuvieran la oración fuente de cualquier pregunta de evaluación, y se filtraron las preguntas generadas (deben terminar en signo de interrogación y no copiar secuencias de seis o más palabras del pasaje).

Como negativos se usaron negativos en lote (in-batch negatives) y un negativo duro minado por consulta (rango 3-30 bajo el modelo base, eliminando casi duplicados del positivo). La función de pérdida es MultipleNegativesRankingLoss sin pasajes duplicados en un lote. Hiperparámetros: batch size 64, learning rate 2e-5, longitud máxima de secuencia 256, precisión mixta, 6 épocas entrenadas y época 4 seleccionada sobre las consultas de desarrollo reservadas.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (retrieval) en turco.
- Recuperación de pasajes concretos que contienen una cifra o afirmación específica (preguntas cloze), con mejor rendimiento que el modelo base.
- Búsqueda semántica sobre corpus financieros y bancarios turcos (divulgaciones, regulación, preguntas y respuestas).
- Integración en pipelines RAG (retrieval-augmented generation) como retriever.
- Soporte de recuperación federada: cada nodo devuelve sus top-k pasajes y un coordinador los fusiona.
- Compatible con re-ranking mediante cross-encoder (documentado con cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 sobre los 20 candidatos principales).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento; es exclusivamente un modelo de embeddings.

## Casos de uso

- RAG federado en banca: cada sucursal indexa sus documentos localmente y devuelve sus top-10 pasajes a la sede central, que fusiona y reordena; el modelo está diseñado y evaluado específicamente para este escenario.
- Asistente interno de consultas regulatorias: recuperar el fragmento exacto de normativa del banco central o de documentos regulatorios que responde a una pregunta sobre una cifra o condición concreta.
- Búsqueda semántica sobre divulgaciones de empresas: localizar en informes financieros el pasaje que menciona un dato específico (tipo de interés, ratio, importe) a partir de una pregunta en lenguaje natural.
- Base de conocimiento de preguntas y respuestas bancarias: indexar material de Q&A interno y recuperar la respuesta fuente más relevante para cada consulta de empleados.
- Componente retriever en pipelines de atención al cliente: alimentar un LLM generador (por ejemplo Gemma-3-4B o Qwen3-8B, como en la evaluación del autor) con los pasajes recuperados para responder consultas financieras.
- Deduplicación y búsqueda de similitud documental: usar los embeddings normalizados para agrupar o comparar fragmentos financieros por similitud semántica.
- Evaluación de arquitecturas RAG con privacidad: servir como retriever de referencia en experimentos donde los datos no pueden centralizarse.

## Benchmarks y rendimiento

MOSAIC cross-branch retrieval benchmark: 22.192 pasajes de dos sucursales bancarias; 600 preguntas cloze sobre una cifra en un pasaje en poder de la otra sucursal y 419 versiones parafraseadas. Métrica: MRR@10 en entorno federado (cada sucursal devuelve sus top-10 y la sede central fusiona). Intervalos de confianza del 95 % por bootstrap emparejado frente al modelo base.

| Modelo | Preguntas cloze | Preguntas parafraseadas |
|---|---|---|
| multilingual-e5-small (base) | 0,887 | 0,796 |
| mosaic-turkembed-finetuned (versión anterior) | 0,829 | 0,730 |
| MOSAIC-Embed (este modelo) | 0,931 | 0,803 |
| multilingual-e5-small + re-ranking cross-encoder | 0,838 | 0,844 |
| MOSAIC-Embed + re-ranking cross-encoder | 0,868 | 0,848 |

Diferencia frente al modelo base: +0,044 MRR@10 en preguntas cloze (IC 95 % [0,027; 0,061]) y +0,007 en parafraseadas (IC 95 % [-0,015; 0,028]). Hit@10 en cloze sube de 0,950 a 0,983. El re-ranker es cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 aplicado a los 20 candidatos principales.

Precisión extremo a extremo en el sistema MOSAIC desplegado (dos máquinas de sucursal y sede central; cada sucursal devuelve sus top-10, la sede reordena con el cross-encoder y pasa los top-3 a Gemma-3-4B): el exact match en 500 preguntas cloze respondidas solo por otra sucursal subió del 86,2 % con el modelo base al 89,2 % con MOSAIC-Embed (18 frente a 3 preguntas discordantes, McNemar p = 0,0015), 0,4 puntos por debajo de un índice central con el mismo modelo (p = 0,69). En 352 preguntas parafraseadas la precisión no cambió (78,1 % con ambos modelos); en una prueba en vivo con 200 preguntas parafraseadas respondidas por Qwen3-8B el exact match fue del 84,5 % (85,0 % con el modelo base; p = 1,00).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los pesos (117,6 M de parámetros); en fp16 alrededor de 0,25 GB. El consumo real depende del batch y de la longitud de secuencia (máximo 256 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 lo ejecutan sin problema, aunque el modelo no aprovecha la capacidad de las GPU de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (nativo), Text Embeddings Inference (TEI, etiqueta endpoints_compatible en el repo), integración en pipelines RAG con frameworks estándar; el formato safetensors es compatible con las herramientas habituales de la librería.
- Latencia y throughput: no disponible (el autor no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MRR@10 cloze (MOSAIC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSAIC-Embed | 117,6 M | 256 tokens | 0,931 | MIT | Hugging Face |
| intfloat/multilingual-e5-small (base) | 117,6 M | 512 tokens (típico en e5-small) | 0,887 | MIT | Hugging Face |
| Toxotes/mosaic-turkembed-finetuned (versión anterior) | no disponible en la información | no disponible | 0,829 | no disponible | Hugging Face |
| multilingual-e5-small + cross-encoder re-ranking | 117,6 M + re-ranker | 256 tokens (en la evaluación) | 0,838 | MIT (base) | Hugging Face |

La comparación se limita al benchmark del propio autor y a modelos de la misma familia; no se dispone de datos frente a otros retrievers multilingües o específicos de turco (por ejemplo, modelos de la familia BGE o Turkish-specific encoders), por lo que esa comparación figura como no disponible.

## Limitaciones y advertencias

- La mejora es clara en preguntas que piden una cifra o afirmación concreta de un pasaje; en preguntas libremente parafraseadas el modelo rinde a la par que su base (diferencia de +0,007 con IC que incluye el cero).
- Las consultas de entrenamiento fueron generadas por un modelo de lenguaje (Qwen3-8B) sin revisión manual, lo que puede introducir sesgos o artefactos en la distribución de consultas.
- El modelo se entrenó y evaluó sobre la colección documental de una única institución; no se midió su rendimiento en otros corpus financieros turcos.
- Alcance lingüístico restringido al turco; aunque el modelo base es multilingüe, el fine-tuning está orientado a turco y no se documenta comportamiento en otros idiomas.
- Longitud máxima de secuencia de 256 tokens en entrenamiento: los pasajes largos deben fragmentarse (el autor usa fragmentos de 600 caracteres con solapamiento de 120).
- Riesgo de alucinación: como modelo de embeddings no genera texto, pero en un pipeline RAG la calidad de la respuesta final depende del generador; el modelo solo recupera pasajes.
- Sesgos: no se documentan análisis de sesgo; al proceder de documentos financieros institucionales, puede heredar sesgos de ese corpus.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda citar el trabajo original (ver sección de enlaces).
- El modelo sustituye a una versión anterior que rendía peor que su base; conviene verificar que no se esté desplegando la versión obsoleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Toxotes/mosaic-embed
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Versión anterior: https://huggingface.co/Toxotes/mosaic-turkembed-finetuned
- Repositorio del sistema MOSAIC: https://github.com/tahatoy/mosaic-federated-rag
- Cross-encoder usado en la evaluación: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
