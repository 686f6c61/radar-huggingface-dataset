# scienceverse/bibr-section-classifier-v6-mmbert-base

## Resumen

bibr-section-classifier-v6-mmbert-base es un clasificador de secciones academicas desarrollado por scienceverse. Se trata de un modelo de clasificacion de secuencias construido sobre jhu-clsp/mmBERT-base (307 millones de parametros), un encoder multilingue derivado de la familia ModernBERT. Su tarea es asignar una de 16 clases de encabezado de seccion academica (mas una cabeza de nivel superior) a partir del texto de un encabezado y su contexto, lo que permite extraer la estructura de articulos cientificos de forma automatica.

El modelo resuelve un problema concreto en el procesamiento de documentos cientificos: identificar si un encabezado corresponde a introduccion, metodos, resultados, discusion, referencias, agradecimientos, apendices, etc., en articulos escritos en multiples idiomas. Frente a la version anterior basada en MiniLM, la v6 mejora la precision global en 28,84 puntos porcentuales sobre un conjunto de evaluacion cuarentenado, y la precision en idiomas distintos del ingles en 33,88 puntos.

Es relevante ahora porque combina cobertura multilingue (21+ idiomas en entrenamiento) con un despliegue ligero: se distribuye en formato ONNX con cuantizacion int8 del modulo de embeddings, ocupa unos 610 MB y procesa 40 encabezados en 0,85 segundos en CPU. Esto lo hace apto para pipelines de extraccion bibliografica a gran escala sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) para clasificacion de secuencias |
| Parametros totales | 306.953.489 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 en el modulo de embeddings (variante `int8-emb`); pesos safetensors y ONNX |
| Idiomas soportados | 21+ idiomas en entrenamiento (incluye datos no ingleses de NCBI JATS multilingue, SciELO, JATS de 610 editoriales, arXiv); lista exacta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT (via jhu-clsp/mmBERT-base) con una cabeza de clasificacion para 16 clases de seccion academica mas una cabeza de nivel superior. Se distribuye como grafo ONNX para inferencia con onnxruntime, con el modulo de embeddings cuantizado a int8, lo que reduce el tamano del artefacto a unos 610 MB. La salida se calibra con temperatura (T=1.0344) para ajustar las probabilidades.

El entrenamiento utilizo 567.776 filas de encabezado-contexto en 21+ idiomas, con aproximadamente 100.000 encabezados no ingleses procedentes de JATS multilingue de NCBI, SciELO, JATS de 610 editoriales, arXiv y corpus de editoriales abiertas, complementados con etiquetado por consenso de multiples modelos. El conjunto de entrenamiento no presenta solapamiento con las exclusiones ni con el conjunto cuarentenado audit_gold_v2 usado para evaluacion. No se detalla en la informacion disponible si hubo RLHF, DPO u otras fases de ajuste.

## Capacidades

- Clasificacion de encabezados academicos en 16 clases de seccion (introduccion, metodos, resultados, discusion, referencias, agradecimientos, apendices, etc.) mas una prediccion de nivel superior.
- Procesamiento multilingue: entrenado con encabezados en 21+ idiomas, con rendimiento no ingles cercano al ingles en el conjunto de evaluacion.
- Extraccion de estructura de documentos cientificos a partir de encabezado y contexto.
- Inferencia en CPU eficiente (0,85 s por 40 encabezados) gracias al grafo ONNX int8.
- Calibracion de probabilidades mediante temperatura para mejorar la fiabilidad de las confianzas.
- No dispone de generacion de texto, tool calling, capacidades de agente ni vision: es un modelo discriminativo de clasificacion.

## Casos de uso

- Extraccion de estructura en repositorios cientificos: dado un PDF o JATS convertido a texto, clasificar cada encabezado para reconstruir el arbol de secciones del articulo y facilitar la indexacion semantica.
- Enriquecimiento de metadatos en bases bibliograficas: etiquetar secciones de articulos de multiples editoriales y idiomas para permitir busquedas restringidas a metodos o resultados.
- Minería de literatura multilingue: procesar corpus en espanol, portugues, chino y otros idiomas (SciELO, JATS multilingue) donde los clasificadores solo ingleses fallan, aprovechando la mejora de 33,88 pp en precision no inglesa.
- Pipelines de revision sistematica: segmentar automaticamente articulos para extraer secciones de metodos y resultados y alimentar herramientas de cribado y sintesis.
- Normalizacion de documentos en repositorios institucionales: mapear encabezados heterogeneos a un esquema canonico de 16 clases para interoperabilidad entre plataformas.
- Preprocesado para modelos generativos: usar las etiquetas de seccion como contexto estructurado antes de pasar fragmentos a un LLM para resumen o extraccion de entidades.
- Procesamiento por lotes en CPU: al ocupar 610 MB y ejecutarse en onnxruntime, puede desplegarse en servidores sin GPU para clasificar grandes volumenes de encabezados.

## Benchmarks y rendimiento

Evaluacion head-to-head sobre el conjunto cuarentenado audit_gold_v2 (735 encabezados, 50 articulos):

| Benchmark | v5 (MiniLM) | v6 (mmBERT-small) | v6 (mmBERT-base int8-emb) | Mejora vs v5 |
|---|---:|---:|---:|---:|
| Precision global (735 encabezados) | 43,40% | 68,98% | 72,24% | +28,84 pp |
| Macro-F1 global | 54,75% | 72,20% | 73,06% | +18,31 pp |
| Precision ingles (251 encabezados) | no disponible | 67,73% | 73,31% | no disponible |
| Macro-F1 ingles | no disponible | 69,50% | 74,05% | no disponible |
| Precision no ingles (484 encabezados) | 37,81% | 69,63% | 71,69% | +33,88 pp |
| Macro-F1 no ingles | 40,34% | 77,56% | 77,03% | +36,69 pp |
| Held-out `test` (35.271 encabezados) | no disponible | 94,77% acc | 95,09% acc / 0,9627 mF1 / 96,93% acc nivel superior | no disponible |

Verificacion: el bundle paso las comprobaciones `bundle check` (bundle: ok) y `bundle scan` (0 hits), y `OnnxSectionClassifierModel.check_graph()` en CPU (0,85 s / 40 encabezados).

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el artefacto ONNX int8-emb ocupa aproximadamente 610 MB en memoria.
- GPU recomendadas: no necesarias; cualquier GPU moderna puede acelerar la inferencia, pero el caso de uso documentado es CPU.
- Cabe en cualquier equipo consumer: el modelo completo en safetensors ocupa 1,9 GB de repositorio y el artefacto ONNX unos 610 MB.
- Opciones de despliegue: onnxruntime (libreria indicada por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un encoder de clasificacion.
- Latencia y throughput: 0,85 segundos por 40 encabezados en CPU segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bibr-section-classifier-v6-mmbert-base | 307 M | no disponible | Clasificacion de secciones academicas, 16 clases, multilingue | apache-2.0 | Hugging Face (ONNX, safetensors) |
| bibr-section-classifier v5 (MiniLM) | no disponible | no disponible | Clasificacion de secciones academicas | no disponible | Version previa citada en la model card |
| v6 mmBERT-small | no disponible | no disponible | Clasificacion de secciones academicas | no disponible | Variante citada en la model card |
| jhu-clsp/mmBERT-base | 307 M | no disponible | Encoder multilingue base (ModernBERT) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de clasificadores de secciones alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo clasifica encabezados de secciones academicas; no genera texto ni responde a instrucciones, por lo que no debe usarse como modelo conversacional.
- La precision global sobre el conjunto cuarentenado es del 72,24%, lo que implica un margen de error relevante en produccion; conviene validar con datos propios y considerar umbrales de confianza.
- El rendimiento en idiomas no ingleses (71,69% de precision) es ligeramente inferior al ingles (73,31%), y la cobertura exacta de idiomas no esta documentada.
- No se detallan sesgos conocidos ni el impacto de dominios cientificos especificos (por ejemplo, humanidades o disciplinas con estructuras atipicas).
- La licencia apache-2.0 permite uso comercial, pero el modelo base jhu-clsp/mmBERT-base debe verificarse por separado.
- La longitud de contexto no esta documentada; encabezados con contexto muy largo pueden truncarse.
- El artefacto distribuido es ONNX int8-emb; el uso de safetensors requiere reconstruir el pipeline de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/scienceverse/bibr-section-classifier-v6-mmbert-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
