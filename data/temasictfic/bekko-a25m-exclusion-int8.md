# temasictfic/bekko-a25m-exclusion-int8

## Resumen

bekko-a25m-exclusion-int8 es un clasificador de texto ligero en formato ONNX INT8, desarrollado por temasictfic, que determina el tipo de referencia bibliografica de una citacion dentro de un corpus especifico denominado Atf-i Memnu (repositorio temasictfic/ATF-I-MEMNU-NEV). Se trata de un modelo derivado mediante destilacion de conocimiento y cuantizacion a partir del backbone hotchpotch/bekko-embedding-v1-a25m (ModernBERT de 13 capas y 24,9 millones de parametros activos), usando como profesor a jhu-clsp/mmBERT-base (307 millones de parametros).

El modelo resuelve un problema muy concreto: clasificar citas en una taxonomia cerrada de 8 clases (articulo de revista, actas de congreso, libro, dataset, tesis, patente, preprint y otros informes) con un coste computacional minimo, disenado para ejecutarse en CPU. Su relevancia actual radica en que combina destilacion desde un modelo grande con poda de vocabulario BPE (de 256.000 a 68.467 tokens) y cuantizacion INT8, logrando un paquete de apenas 49,43 MB que mantiene un 100% de concordancia FP32 frente a INT8.

La entrada del modelo incluye un prefijo estructural con indicadores de presencia extraidos por otro modelo del mismo autor (temasictfic/citeparse-32m-int8), lo que le permite explotar senales como volumen, numero, paginas, DOI o ISBN antes de clasificar la citacion. La licencia es MIT y el modelo esta etiquetado para ingles, turco y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder de 13 capas), destilado desde mmBERT-base |
| Parametros totales | 24,9 millones de parametros activos en el backbone (el profesor tenia 307 millones) |
| Parametros activos | No aplica (no es MoE); 24,9 M activos en el transformer |
| Longitud de contexto | No disponible (ModernBERT base soporta hasta 8.192 tokens, pero no se especifica para esta variante) |
| Tipos de cuantizacion | INT8 (QUInt8 per-channel) en ONNX; exportacion FP32 de referencia |
| Idiomas soportados | Ingles, turco y multilingue |
| Licencia | MIT |
| Formato de pesos | ONNX cuantizado (model_quantized.onnx, 51.832.648 bytes) + tokenizer.json + config.json |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en ModernBERT de 13 capas con 24,9 millones de parametros activos, obtenido por destilacion de conocimiento desde jhu-clsp/mmBERT-base (307 M de parametros). El entrenamiento se realizo sobre 16.547 citaciones etiquetadas en ingles y turco, complementadas con 3.397 citaciones reales sin etiquetar extraidas de PDF. El vocabulario BPE se podo de 256.000 a 68.467 tokens manteniendo un 100% de cierre de merges, lo que reduce el tamano del tokenizer y acelera la inferencia en CPU.

La innovacion principal es el prefijo estructural de entrada: cada citacion se precede de un conjunto compacto de banderas de presencia extraidas por temasictfic/citeparse-32m-int8 con el formato `[vol=... iss=... pg=... cont=... ed=... pub=... isbn=... edn=... doi=... url=...] <citation>`. Estas senales estructurales guian al clasificador hacia la categoria correcta sin necesidad de un modelo de mayor capacidad. La exportacion se realizo con `torch.onnx.export(..., dynamo=True, opset_version=18)`, seguida de `quant_pre_process` y cuantizacion `QuantType.QUInt8` per-channel, con una concordancia del 100% entre FP32 e INT8.

## Capacidades

- Clasificacion de citaciones bibliograficas en 8 categorias: journal_article, proceedings_article, book, dataset, thesis, patent, preprint y report_other.
- Deteccion de referencias "no excluidas" (exclusion F1) para filtrar citas validas frente a ruido.
- Procesamiento bilingue ingles-turco y soporte multilingue declarado.
- Inferencia en CPU con modelo ONNX INT8 de 49,43 MB, apto para entornos sin GPU.
- Entrada estructurada con banderas de presencia (volumen, numero, paginas, DOI, ISBN, URL, etc.) que mejoran la precision.
- Clasificacion de una sola pasada (no generativa), sin tool calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision, audio ni capacidades generativas.

## Casos de uso

- Normalizacion de bibliografias en repositorios academicos: el modelo clasifica cada referencia de un PDF en una de las 8 categorias para generar metadatos estructurados, aprovechando el prefijo de banderas extraido por citeparse-32m-int8.
- Filtrado de citas en pipelines de revision sistematica: con F1 de exclusion de 0,969 sobre PDF reales, permite descartar referencias no validas antes de un analisis manual costoso.
- Enriquecimiento de bases de datos bibliograficas: al ejecutarse en CPU con 49 MB, puede desplegarse en servidores modestos para etiquetar lotes de citas de forma masiva.
- Deteccion de preprints y patentes: la taxonomia separa explicitamente preprint (arXiv, bioRxiv, SSRN) y patent (US, EP, WO, TR), util para monitorizar literatura gris o propiedad intelectual.
- Clasificacion de tesis y datasets en repositorios institucionales: permite distinguir tesis de master/doctorado y registros de datasets frente a articulos de revista.
- Integracion en herramientas de gestion de referencias (Zotero, Mendeley) como clasificador local sin conexion, gracias al formato ONNX y al peso reducido.
- Control de calidad en editoriales: detectar referencias mal formadas o de tipo inesperado (por ejemplo, patentes citadas como articulos) antes de la publicacion.

## Benchmarks y rendimiento

| Benchmark | Excl F1 | Journal False-Excl (JFE) | 8-Class Acc |
|---|---:|---:|---:|
| kaynaklar_test (PDF reales, n=158) | 0,969 | 1,1% | 0,949 |
| hard_negatives_test (n=40) | — | 0,0% | 1,000 |
| unseen_inst_test (n=94) | 0,994 | — | 0,989 |

Los resultados corresponden a la version INT8 ONNX. No se han publicado comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo ONNX INT8 ocupa 49,43 MB en disco y puede ejecutarse en CPU con unos pocos cientos de MB de RAM.
- GPU recomendadas: no aplica; disenado explicitamente para CPU. Cualquier GPU consumer (RTX 3060 o superior) podria ejecutarlo, pero no es el objetivo.
- Cabe en cualquier consumer GPU y en CPU de gama baja; el cuello de botella es el tokenizer (7,08 MB) y el modelo (49,43 MB).
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con el tokenizer.json incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor destaca "CPU-fast" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bekko-a25m-exclusion-int8 | 24,9 M activos (backbone) | No disponible | Clasificacion de citas (8 clases) | MIT | Hugging Face (ONNX) |
| hotchpotch/bekko-embedding-v1-a25m | 24,9 M | No disponible | Embeddings | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 307 M | No disponible | Modelo base multilingue | MIT | Hugging Face |

No se dispone de comparativas de rendimiento frente a estos modelos en la informacion proporcionada; los dos ultimos son los modelos padre (backbone y profesor) y no clasificadores directos de citas.

## Limitaciones y advertencias

- El modelo esta especializado en citaciones del corpus Atf-i Memnu; su rendimiento fuera de ese dominio no esta documentado.
- La taxonomia es cerrada (8 clases); citas que no encajen en ninguna categoria se forzaran a la mas cercana.
- El prefijo estructural depende de temasictfic/citeparse-32m-int8; si ese extractor falla o produce banderas incorrectas, la precision puede degradarse.
- Los benchmarks se basan en conjuntos pequenos (n=158, n=40, n=94); la generalizacion a otros corpus no esta validada.
- Riesgo de alucinacion bajo en sentido generativo (no genera texto), pero puede producir falsos positivos o negativos en la clasificacion.
- No se especifica la longitud maxima de contexto efectiva para esta variante; citas muy largas podrian truncarse.
- La licencia MIT permite uso comercial, pero se hereda de los modelos base; conviene verificar las condiciones de los mismos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/temasictfic/bekko-a25m-exclusion-int8
- Modelo base (backbone): https://huggingface.co/hotchpotch/bekko-embedding-v1-a25m
- Modelo profesor: https://huggingface.co/jhu-clsp/mmBERT-base
- Extractor de prefijos: https://huggingface.co/temasictfic/citeparse-32m-int8
- Repositorio del corpus: temasictfic/ATF-I-MEMNU-NEV (referenciado en la model card, sin URL directa proporcionada)
