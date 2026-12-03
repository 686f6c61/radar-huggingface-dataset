# se-u/fieldatlas-reader-qwen35-2b-v5-gguf

## Resumen

FieldAtlas Reader Qwen3.5-2B v5 es un ajuste fino del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario se-u, orientado especificamente a question answering con fundamento documental (grounded QA / RAG). El modelo responde unicamente a partir de pasajes recuperados etiquetados como [S1] a [S8], cita las fuentes inline al final de cada frase, restringe las cifras a las que aparecen en los pasajes citados o en la pregunta y se abstiene de forma explicita cuando las fuentes no contienen la respuesta.

El ajuste combina dos etapas: un SFT con QLoRA sobre 2.428 filas construidas a partir de un conjunto gold validado de 907 items QA multi-pasaje, seguido de un DPO con 723 pares de preferencia (660 negativos duros estratificados y 63 pares on-policy recogidos del slice de held-out). El resultado se exporta a GGUF y se cuantiza a Q4_K_M con una matriz de importancia de 100 fragmentos generada con llama-imatrix.

La relevancia actual del modelo reside en su tamano reducido (1.881.825.088 parametros reales en safetensors) y su formato GGUF de 1,2 GB, que permiten desplegarlo en hardware modesto para pipelines de RAG con requisitos estrictos de atribucion de fuentes. Segun la model card, mejora la precision del base de 36,7% a 71,7% en el dev set publico de 60 items y reduce la latencia mediana por item de 1,9 s a 0,3 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-2B); ajuste fino QLoRA + DPO |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa MAX_LEN=2560) |
| Tipos de cuantizacion | Q4_K_M (GGUF con importance matrix); exportacion intermedia a F16 GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero fieldatlas-reader-qwen35-v5-dpo-Q4_K_M.gguf, 1,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 1,88 mil millones de parametros. Sobre esa base se aplica un ajuste fino en dos etapas. La etapa A es un SFT con QLoRA de rango 32 y alpha 64, learning rate 2e-4, longitud maxima de 2.560 tokens y 2 epocas, sobre 2.428 filas derivadas de 787 items de entrenamiento aumentados con permutaciones del orden de pasajes y balanceo por categoria (1.051 respuestas "yes", 839 "partial" y 538 "no"). La perdida de entrenamiento reportada es 0,1282. La etapa B es un DPO con learning rate 1,5e-5, beta 0,15 y 723 pares de preferencia (660 negativos duros estratificados como dropped_fact_sentence, false_refusal_tack, cross_passage_swap o no_hallucinated_answer, mas 63 pares on-policy); la perdida final es 0,0463 con una precision de 0,953.

Los datos de entrenamiento se construyeron exclusivamente con corpus de licencia abierta: Wikipedia y Wikivoyage (CC BY-SA 4.0), articulos de acceso abierto de PubMed Central (CC BY / CC0), EIPs y documentacion de Ethereum (CC0) y elementos esenciales de OpenStreetMap (ODbL), con deduplicacion estricta contra el dev set. La validacion impone grounding de citas a nivel de frase y de cifras por frase. La cuantizacion se realizo con llama.cpp (commit 60081bb2b5b3294165a4d67c5cbeebe74c868014) usando un fichero de calibracion llama-imatrix de 100 fragmentos derivado de muestras SFT en formato chat.

## Capacidades

- Generacion de texto extractiva y grounded QA: responde solo con informacion contenida en los pasajes recuperados.
- Citacion inline de fuentes con etiquetas [S1] a [S8] al final de cada frase.
- Grounding numerico: solo reproduce cifras presentes en pasajes citados o en la pregunta.
- Abtencion explicita con la frase fija "The saved sources don't say." cuando las fuentes no responden.
- Manejo de preguntas de sintesis, comparacion y explicacion sobre multiples pasajes.
- Clasificacion implicita de suficiencia documental (respuestas yes, partial y no).
- No dispone de tool calling ni function calling documentado.
- No dispone de modo thinking documentado (la evaluacion se realiza con thinking off).
- Capacidades multilingues limitadas al ingles.
- No dispone de vision ni audio.

## Casos de uso

- Atencion al cliente con base documental: el modelo responde a consultas citando el pasaje exacto de la base de conocimiento y se abstiene cuando la informacion no esta, lo que reduce respuestas inventadas en produccion.
- Asistentes RAG sobre documentacion tecnica: integrado en un pipeline que recupera fragmentos de manuales o EIPs, genera respuestas con citas [S#] verificables por el usuario final.
- Verificacion de afirmaciones en articulos cientificos: con pasajes de PubMed Central, extrae respuestas y conserva las cifras exactas del texto fuente sin reformularlas.
- Lectura offline en dispositivos modestos: el GGUF Q4_K_M de 1,2 GB se ejecuta con llama.cpp en equipos sin GPU dedicada, adecuado para aplicaciones de consulta local.
- Generacion de resumenes con trazabilidad: produce respuestas de longitud controlada (mediana de 42 palabras en el dev set) con cada afirmacion atribuida a una fuente.
- Evaluacion automatizada de pipelines RAG: sirve como modelo de referencia para medir calidad de recuperacion, ya que su abtencion y citacion son medibles con metricas objetivas (correctPct, Key Fact Recall, Unsupported Numbers).
- Filtrado de respuestas en dominios regulados: en escenarios donde una respuesta sin fuente es peor que una abtencion, el modelo prioriza el silencio documentado (100% de abtencion en items "no" del dev set).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el dev set publico (60 items, llama-server, temperature=0, thinking off):

| Metrica | Base Qwen3.5-2B | v5 SFT + DPO (Q4_K_M) |
|---|---:|---:|
| Correct (correctPct) | 36,7% | 71,7% (43/60) |
| Key Fact Recall | 76,2% | 79,0% |
| Gaps Admitted (items "no") | 94,4% | 100,0% |
| False Refusals (items "yes") | 38,1% | 14,3% |
| Unsupported Numbers | 1,7% | 0,0% |
| Bad Citations | 0,0% | 3,3% |
| Median Words / Answer | 73,5 | 42,0 |
| Median Latency / Item | 1,9 s | 0,3 s |

Precision por categoria en dev.jsonl:

| Categoria | Puntuacion |
|---|---:|
| fact | 100,0% |
| insufficient | 100,0% |
| explain | 90,0% |
| synthesis | 75,0% |
| crypto | 66,7% |
| travel | 60,0% |
| biology | 40,0% |
| compare | 37,5% |
| health | 33,3% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB adicionales al peso del fichero (1,2 GB) para el contexto y el estado del modelo en Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien puede ejecutarse en CPU.
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100 no son necesarias para el tamano del modelo; cualquier GPU con soporte CUDA y 4 GB basta.
- Opciones de despliegue: llama.cpp / llama-server (formato nativo del repositorio), Ollama y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia reportada: mediana de 0,3 s por item en el dev set con llama-server, temperature=0 y thinking off. El throughput exacto en tokens por segundo no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FieldAtlas Reader Qwen3.5-2B v5 | 1,88 B | no disponible (entrenado a 2.560) | Grounded QA con citas y abtencion | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-2B (base) | 1,88 B | no disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| Alternativas especializadas en RAG de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparacion cuantitativa con otros modelos especializados en grounded QA de tamano comparable.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El benchmark se limita a 60 items de un dev set propio, por lo que la generalizacion a dominios externos no esta validada.
- Precision baja en categorias como health (33,3%), compare (37,5%) y biology (40,0%), lo que desaconseja su uso sin supervision en dominios medicos o biologicos.
- Tasa de citas incorrectas del 3,3% en el dev set; en produccion conviene verificar las citas generadas.
- Tasa de falsos rechazos del 14,3% en items respondibles, es decir, se abstiene en casos donde si habia respuesta.
- Riesgo de alucinacion reducido pero no eliminado: el 0% de cifras no soportadas se midio solo en el dev set.
- El modelo esta disenado para responder con pasajes etiquetados [S1]-[S8]; su uso fuera de ese formato de entrada no esta documentado.
- Licencia Apache-2.0 permite uso comercial, pero los pasajes fuente subyacentes conservan sus licencias (CC BY-SA 4.0, CC BY, CC0, ODbL) y pueden imponer obligaciones de atribucion o comparticion.
- La fecha de creacion del repositorio (2026-12-01) y el modelo base Qwen3.5-2B deben verificarse contra las fuentes oficiales antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/se-u/fieldatlas-reader-qwen35-2b-v5-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio Field Atlas: https://github.com/fieldatlas
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/commit/60081bb2b5b3294165a4d67c5cbeebe74c868014
