# TriPrism/MiniMLReranker-V1

## Resumen

MiniMLReranker-V1 es un modelo cross-encoder de reordenación (reranking) desarrollado por TriPrism, pensado para puntuar la relevancia entre una consulta de búsqueda y un fragmento de documento. Parte del modelo base `cross-encoder/ms-marco-MiniLM-L-6-v2` y se ha afinado con Sentence Transformers sobre un conjunto bilingüe ruso-inglés de 3.104 pares consulta-documento, con 572 ejemplos de validación. Su función es actuar como segunda etapa en un pipeline de recuperación: una primera fase (retrieval) recupera candidatos y este modelo los reordena por relevancia.

El modelo es deliberadamente compacto: 22,7 millones de parámetros, arquitectura BERT con cabeza de clasificación de secuencia (`BertForSequenceClassification`) y una única etiqueta de salida. La longitud máxima de secuencia es de 256 tokens, lo que limita su uso a documentos cortos o fragmentos previamente troceados. El entrenamiento fue muy breve (2 epochs, 1,6 minutos, FP16) y la pérdida de validación final se situó en 0,4036.

Su interés práctico reside en la ligereza y en el soporte bilingüe ruso-inglés, poco habitual en rerankers de este tamaño. No obstante, el volumen de datos de entrenamiento es reducido y no se han publicado resultados de benchmarks estándar, por lo que su calidad debe validarse en el dominio concreto de uso antes de llevarlo a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder BERT (`BertForSequenceClassification`, 1 etiqueta de salida) |
| Parámetros totales | 22.713.601 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | cross-encoder/ms-marco-MiniLM-L-6-v2 |
| Función de pérdida | BinaryCrossEntropyLoss |
| Función de activación de salida | Identity (devuelve logits, no probabilidades) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer BERT de tipo cross-encoder: la consulta y el documento se concatenan y se procesan conjuntamente por el encoder, y la representación resultante pasa por una cabeza de clasificación que emite un único logit de relevancia. Al usar activación `Identity`, las puntuaciones devueltas son logits brutos y no deben interpretarse como probabilidades. El modelo se carga mediante `sentence_transformers.CrossEncoder` con `max_length=256`.

El afinado se realizó sobre 3.104 pares consulta-documento con etiquetas binarias (0.0 o 1.0), con 572 ejemplos de validación. Los hiperparámetros fueron: batch size 32 (64 en evaluación), 2 epochs, learning rate 3e-5, optimizador AdamW Fused, scheduler linear con warmup del 10 %, weight decay 0, FP16 activado y semilla 42. La pérdida de entrenamiento descendió de 0,8201 (paso 20) a 0,3671 (paso 180), y la pérdida de validación final fue de 0,4036 en el paso 194, correspondiente al mejor checkpoint guardado. En los primeros 100 ejemplos de entrenamiento, las consultas tenían una media de 22,46 tokens (máximo 33) y los documentos una media de 244,68 tokens (máximo 256), con una proporción media de etiquetas positivas de 0,25. No se documenta uso de RLHF ni DPO.

## Capacidades

- Puntuación de relevancia consulta-documento mediante cross-encoding conjunto.
- Reordenación de resultados de búsqueda (`model.rank`) para pipelines de retrieval.
- Clasificación binaria de pares texto-texto (relevante / no relevante).
- Soporte bilingüe ruso-inglés, según los metadatos del modelo.
- Integración nativa con Sentence Transformers y compatibilidad con Text Embeddings Inference (endpoints compatibles).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni generación de texto libre.

## Casos de uso

- Reordenación en motores de búsqueda documental: se recuperan los N candidatos con un modelo de embeddings y MiniMLReranker-V1 puntúa cada par consulta-fragmento para reordenar por relevancia antes de mostrar resultados.
- Búsqueda semántica sobre documentación técnica bilingüe ruso-inglés: adecuado para bases de conocimiento internas donde conviven ambos idiomas y los fragmentos no superan 256 tokens.
- Filtrado de candidatos en sistemas RAG: tras el retrieval vectorial, el reranker descarta fragmentos irrelevantes antes de pasarlos al modelo generador, reduciendo ruido en el contexto.
- Atención al cliente con base de FAQs: reordenar respuestas candidatas de una base de conocimiento para seleccionar la más relevante a la consulta del usuario.
- Deduplicación y priorización de resultados en buscadores internos de intranet: puntuar pares consulta-documento para ordenar por relevancia con un coste computacional bajo.
- Evaluación de calidad de pipelines de recuperación: usar las puntuaciones como señal para comparar configuraciones de retrieval en experimentos A/B.
- Clasificación de pares en tareas de matching textual de bajo coste: cualquier escenario donde se necesite puntuar similitud consulta-pasaje con un modelo de 22,7 M de parámetros desplegable en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta las pérdidas de entrenamiento y validación (mejor validación: 0,4036), sin métricas estándar como MMLU, HumanEval, GSM8K ni métricas de ranking (NDCG, MRR, MAP).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (22,7 M de parámetros, ~91 MB de pesos); en FP16, aproximadamente 45 MB.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1050 o superior; también es viable en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; para alto throughput, A100, H100, L4 o RTX 4090 permiten procesar lotes grandes.
- Opciones de despliegue: Sentence Transformers (Python), Text Embeddings Inference (TEI), integración como endpoint compatible; también es posible exportarlo a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo de 6 capas y 256 tokens, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| TriPrism/MiniMLReranker-V1 | 22,7 M | 256 tokens | ru, en | no disponible | Afinado sobre 3.104 pares; sin benchmarks publicados |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22,7 M | 512 tokens | en | Apache 2.0 (según modelo original) | Modelo base; entrenado sobre MS MARCO, ampliamente validado |
| cross-encoder/ms-marco-MiniLM-L-12-v2 | ~33 M | 512 tokens | en | Apache 2.0 (según modelo original) | Versión de 12 capas, mayor calidad a mayor coste |
| BAAI/bge-reranker-base | ~278 M | 512 tokens | multilingüe | MIT | Reranker multilingüe de mayor tamaño y mayor coste computacional |

Los datos del modelo base y de las alternativas provienen de conocimiento general y no de la información proporcionada; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Longitud máxima de entrada de 256 tokens: los documentos más largos deben trocearse previamente, lo que puede perder contexto.
- Entrenamiento con solo 3.104 ejemplos y 2 epochs: riesgo de sobreajuste al dominio de entrenamiento y generalización limitada.
- No se han publicado métricas de calidad (NDCG, MRR, MAP) ni benchmarks estándar; la calidad real es desconocida.
- Las puntuaciones son logits brutos, no probabilidades; no deben interpretarse como porcentajes de relevancia.
- Idiomas limitados a ruso e inglés; el rendimiento en otros idiomas no está garantizado.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de sesgos heredados del corpus de entrenamiento, cuya composición no se detalla.
- Modelo sin capacidades generativas, de tool calling ni de agentes; su uso está restringido a puntuación de pares.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TriPrism/MiniMLReranker-V1
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- Documentación de Sentence Transformers: https://sbert.net/
- Animación referenciada en la model card: https://huggingface.co/TriPrism/TriPrism-Lite-V4/resolve/main/%23%5E%29%20DEGREE%20%23D.gif
