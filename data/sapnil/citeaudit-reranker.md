# Sapnil/citeaudit-reranker

## Resumen

CiteAudit evidence reranker es un cross-encoder de clasificación de texto desarrollado por Sapnil (Sapnil Patel) que forma parte del sistema CiteAudit, una herramienta orientada a la verificación de integridad de citas en literatura biomédica. El modelo resuelve un problema concreto: dado un enunciado que cita un artículo científico, identificar qué frases del artículo citado respaldan realmente esa afirmación. Para ello actúa como la mitad de recuperación del pipeline, entregando las 20 frases más relevantes al clasificador CiteAudit NLI.

Técnicamente se trata de un fine-tuning de BiomedBERT (la variante de PubMedBERT entrenada sobre abstracts y texto completo de PubMed), con 109,5 millones de parámetros y una ventana de 192 tokens por par de entrada. No es un modelo generativo ni un LLM de propósito general: es un reranker especializado que produce un único logit de relevancia por par (frase citante, frase candidata). Su relevancia actual radica en que mejora de forma medible la recuperación de evidencia frente a la línea base BM25 + MonoT5 del trabajo de Sarol et al. (2024), y se distribuye con licencia MIT y pesos en safetensors compatibles con transformers y text-embeddings-inference.

El modelo está pensado para integrarse en flujos de auditoría de citas científicas y en pipelines RAG sobre corpus biomédicos, donde la precisión de la evidencia recuperada importa más que la cobertura amplia. Su ámbito lingüístico es exclusivamente el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (cross-encoder), fine-tune de BiomedBERT |
| Parametros totales | 109.483.009 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens por par (frase citante + frase candidata con vecinos) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizaciones GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en la arquitectura BERT de 12 capas y 109,5 millones de parámetros, inicializado desde microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext. La entrada se compone de dos segmentos: `text_a` es la frase citante con los marcadores de cita eliminados, y `text_b` es una frase candidata del artículo citado, acompañada de hasta 200 caracteres de cada frase vecina, truncada a 192 tokens. La salida es un único logit de relevancia, de modo que el modelo no genera texto sino que puntúa pares.

El entrenamiento se realizó sobre el split de entrenamiento del conjunto Citation-Integrity de Sarol et al. (2024), con una pérdida listwise sobre cada frase de evidencia gold y negativos muestreados con BM25. Un detalle operativo relevante documentado por el autor: cuando una frase vecina previa tiene entre 100 y 200 caracteres, se recorta a sus últimos `200 - len` caracteres; construir las ventanas de otra forma altera las puntuaciones. En producción se usa para rerankear el top 60 de BM25 (k1 = 0,9, b = 0,4) y entregar las 20 mejores frases al clasificador CiteAudit NLI.

## Capacidades

- Clasificación de relevancia por pares de frases (cross-encoding) en el dominio biomédico.
- Reranking de resultados de recuperación léxica (BM25) sobre corpus de artículos científicos.
- Identificación de evidencia de respaldo para una afirmación citante dentro de un artículo citado.
- Manejo de contexto local: incorpora fragmentos de las frases vecinas para desambiguar el sentido de la candidata.
- Integración con la librería `citeaudit` (módulo `citeaudit.retrieval.window`) para construir ventanas idénticas a las de entrenamiento.
- Compatibilidad con text-embeddings-inference y con endpoints de Hugging Face.
- No soporta tool calling, agentes, generación de texto, visión ni audio.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Auditoría de integridad de citas en revisiones sistemáticas: el modelo rerankea las frases candidatas de cada artículo citado y permite comprobar si la afirmación del manuscrito está respaldada por evidencia textual concreta, reduciendo el trabajo manual de revisión.
- Verificación de afirmaciones en pipelines RAG biomédicos: tras una recuperación BM25 sobre un corpus de PubMed, el reranker filtra las frases irrelevantes y entrega al generador únicamente evidencia con mayor probabilidad de respaldo, lo que disminuye el riesgo de citas mal atribuidas.
- Control de calidad editorial en revistas y preprints: integrado en el flujo de revisión, señala citas cuya evidencia recuperada es débil (puntuaciones bajas) para que un editor humano las revise con prioridad.
- Detección de citas engañosas o descontextualizadas: combinado con el clasificador CiteAudit NLI, permite marcar afirmaciones que citan un artículo pero cuya evidencia recuperada no implica la conclusión sostenida.
- Construcción de datasets de evidencia científica: el modelo puede etiquetar pares (afirmación, frase) con una puntuación de relevancia para generar conjuntos de entrenamiento o evaluación en tareas de atribución.
- Búsqueda de evidencia dentro de un artículo concreto: dado un PDF o texto completo de un paper, el reranker localiza las frases que responden a una pregunta o afirmación del investigador, útil en herramientas de lectura asistida.
- Enriquecimiento de bases de datos de citas: procesar en lote las referencias de un manuscrito y almacenar las frases de evidencia recuperadas junto a cada cita para trazabilidad posterior.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card sobre el conjunto de test Citation-Integrity (20 artículos, 606 citas, 1.215 frases de evidencia gold):

| Retrieval | Recall@10 | Recall@20 | MRR |
|---|---|---|---|
| BM25 + MonoT5, Sarol et al. 2024 (reproducido) | 0.422 | 0.529 | 0.323 |
| BM25 + este reranker | 0.510 | 0.627 | 0.379 |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros); el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 para los 109,5 millones de parámetros, más overhead de activaciones y batch; con batches grandes puede requerir 2-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona bien en T4, L4, RTX 3060/4060 y superiores. Para throughput alto, A10G, L40S, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más (RTX 3050 en adelante).
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints de Hugging Face; también es viable exportar a ONNX para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 192 tokens, la latencia por par es baja y el coste dominante suele ser el número de pares a puntuar (top 60 de BM25 por cita).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CiteAudit evidence reranker | 109,5 M | 192 tokens por par | Reranking de evidencia biomédica | MIT | Hugging Face |
| MonoT5 (Sarol et al. 2024) | no disponible | no disponible | Reranking de evidencia biomédica | no disponible | Reproducido en el paper |
| BiomedBERT base | 109,5 M | 512 tokens | Encoder general biomédico | MIT | Hugging Face |
| CiteAudit NLI classifier | no disponible | no disponible | Clasificación de implicación cita-evidencia | MIT | Hugging Face |

El reranker supera a MonoT5 en Recall@10 (0,510 frente a 0,422), Recall@20 (0,627 frente a 0,529) y MRR (0,379 frente a 0,323) sobre el test de Citation-Integrity. Frente a BiomedBERT base, la diferencia es de especialización: el reranker está ajustado para puntuar pares de frases, no para tareas encoder genéricas.

## Limitaciones y advertencias

- Dominio restringido: entrenado y evaluado únicamente en literatura biomédica; su rendimiento en otros dominios científicos o técnicos no está validado.
- Solo inglés: no soporta otros idiomas.
- Ventana corta: 192 tokens por par, con recorte de frases vecinas según una regla específica; construir ventanas de otra forma altera las puntuaciones y puede degradar la recuperación.
- Dependencia del pipeline: está diseñado para rerankear el top 60 de BM25 con parámetros concretos (k1 = 0,9, b = 0,4); usarlo con otro recuperador o con otro número de candidatos cambia el comportamiento esperado.
- Evaluación limitada: los resultados publicados provienen de un test pequeño (20 artículos, 606 citas); la varianza de las métricas puede ser considerable.
- Riesgo de falsos negativos: al devolver solo 20 frases al clasificador, evidencia relevante fuera de ese top puede perderse.
- Sesgos: no se documentan análisis de sesgo; al derivar de PubMedBERT, hereda los sesgos de la literatura biomédica publicada.
- Uso comercial: la licencia MIT lo permite sin restricciones, pero el autor no ofrece garantías ni soporte.
- No es un modelo generativo: no debe usarse para responder preguntas ni producir texto; su salida es un logit de relevancia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sapnil/citeaudit-reranker
- Clasificador CiteAudit NLI: https://huggingface.co/Sapnil/citeaudit-nli
- Repositorio CiteAudit: https://github.com/SapnilPatel/CiteAudit
- Modelo base BiomedBERT: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
