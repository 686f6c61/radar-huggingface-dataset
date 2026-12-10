# scienceverse/bibr-ref-text-segmenter-v2

## Resumen

bibr Reference Text Segmenter v2 es un modelo de etiquetado de tokens (token tagging) disenado especificamente para segmentar listas de referencias bibliograficas en documentos cientificos. Lo desarrolla scienceverse y se distribuye como un modelo ONNX de 257 MB, destilado y cuantizado a partir de jhu-clsp/mmBERT-small. Su funcion es identificar, dentro de un bloque de texto plano, donde empieza y donde termina cada referencia individual de una bibliografia, incluso cuando la lista contiene elementos intercalados como cabeceras o pies de pagina (lo que el autor denomina "furniture").

El modelo resuelve un problema concreto en pipelines de extraccion de metadatos cientificos: los PDF y articulos academicos suelen presentar bibliografias como texto continuo sin delimitadores fiables, y los segmentadores genericos fallan ante variaciones de maquetacion entre editoriales. bibr v2 aborda esto mediante un esquema de etiquetado O/B-REF/I-REF entrenado con ejemplos de "furniture" intercalada a mitad de lista, lo que le permite ignorar ruido estructural sin romper la segmentacion.

Es relevante ahora porque ofrece un componente pequeno, rapido y desplegable en CPU (ONNX Runtime, embeddings en INT8) con una precision casi perfecta en sus benchmarks internos: F1 de 0,9983 en el conjunto de desarrollo y paridad exacta 40/40 en los conjuntos de prueba de revistas y de furniture. Esta pensado como fallback textual dentro de sistemas mas amplios de extraccion bibliografica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-small) con cabeza de etiquetado de tokens O/B-REF/I-REF |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 en embeddings (row-wise INT8), formato ONNX |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (257 MB), ejecutable con onnxruntime |

## Arquitectura y entrenamiento

El modelo se basa en jhu-clsp/mmBERT-small, un encoder transformer multilingue de la familia BERT, sobre el que se anade una cabeza de clasificacion token a token con tres etiquetas: O (fuera de referencia), B-REF (inicio de referencia) e I-REF (continuacion de referencia). La innovacion principal es el entrenamiento con "O-furniture" a mitad de lista: se inyectan cabeceras y pies de pagina dentro de las bibliografias para que el modelo aprenda a marcarlos como O sin cortar la referencia en curso.

Los datos de entrenamiento comprenden 71.396 articulos: PMC Open Access, arXiv con furniture O, 2.500 PDFs compilados en Typst con furniture a mitad de lista, 547 PDFs reales de multiples editoriales con furniture y 12.000 "gemelos" OCR. El autor declara cero solapamiento con los conjuntos de evaluacion excluidos. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO (poco probable en una tarea de etiquetado supervisado).

## Capacidades

- Segmentacion de listas de referencias bibliograficas en texto plano mediante etiquetado O/B-REF/I-REF.
- Tolerancia a furniture intercalada (cabeceras y pies de pagina a mitad de lista) gracias al entrenamiento especifico con ejemplos de este tipo.
- Robustez ante texto procedente de OCR, entrenado con 12.000 gemelos OCR.
- Ejecucion en CPU mediante ONNX Runtime con embeddings cuantizados a INT8.
- Paridad determinista: el autor reporta 0 cambios de etiqueta en 115.595 tokens y paridad exacta 30/30 frente a la version de referencia.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito; es un componente especializado de una sola tarea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de referencias en pipelines de mineria de literatura cientifica: el modelo segmenta el bloque de bibliografia de un PDF convertido a texto y entrega referencias individuales listas para parseo posterior de autores, titulo y DOI.
- Procesamiento masivo de PMC Open Access y arXiv: al ser un ONNX de 257 MB ejecutable en CPU, permite segmentar decenas de miles de articulos en infraestructura sin GPU.
- Normalizacion de bibliografias con OCR ruidoso: los gemelos OCR del entrenamiento permiten usar el modelo sobre texto extraido de escaneos sin reentrenamiento.
- Limpieza de bibliografias con cabeceras y pies de pagina intercalados: el entrenamiento con furniture evita que el modelo fusione referencias cuando aparece ruido de maquetacion entre ellas.
- Componente de fallback en sistemas de extraccion bibliografica: cuando el parser estructural (por ejemplo, basado en layout de PDF) falla, este segmentador textual recupera la lista de referencias.
- Enriquecimiento de repositorios institucionales: segmentar y separar referencias para indexar citas y calcular metricas de impacto a partir de textos ya digitalizados.
- Preprocesado para modelos de extraccion de entidades: entregar referencias ya delimitadas a un modelo mayor de NER o de resolucion de citas, reduciendo errores en cascada.

## Benchmarks y rendimiento

| Benchmark | v1 | v2 |
|---|---:|---:|
| Dev Entry-Exact F1 (1.117 articulos) | no disponible | 0,9983 |
| test_journal_40 | 0,9981 (38/40 exactas) | 1,0000 (40/40 exactas) |
| test_furniture_40 (80 cabeceras/pies inyectados) | 0,9991 (39/40 exactas) | 1,0000 (40/40 exactas) |
| test_40 | 0,9987 (39/40 exactas) | 0,9969 (39/40 exactas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que la tarea del modelo no es generativa general.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo ONNX de 257 MB puede ejecutarse en CPU con onnxruntime.
- GPU recomendadas: no aplica; cualquier GPU compatible con onnxruntime puede acelerar la inferencia, pero no es necesaria.
- Cabe en cualquier equipo consumer: el tamano del repo es de 0,3 GB y los embeddings estan cuantizados a INT8.
- Opciones de despliegue: onnxruntime (libreria declarada), con posibilidad de exportacion a otros runtimes ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a esta tarea).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bibr Reference Text Segmenter v2 | no disponible (base mmBERT-small) | no disponible | Segmentacion de referencias | apache-2.0 | Hugging Face |
| bibr Reference Text Segmenter v1 | no disponible | no disponible | Segmentacion de referencias | no disponible | Hugging Face (release anterior) |
| Modelos generativos tipo LLM para extraccion | miles de millones | largo | Extraccion generica | variable | Hugging Face / APIs |

No se dispone de datos publicos de otros segmentadores especializados comparables en la informacion proporcionada; la comparativa mas directa es contra la version anterior del propio modelo, donde v2 mejora la paridad exacta en los conjuntos de revistas y furniture.

## Limitaciones y advertencias

- Modelo de una sola tarea: no genera texto, no responde preguntas y no debe usarse fuera de la segmentacion de referencias.
- Sesgos conocidos: no documentados en la informacion disponible; el entrenamiento se concentra en PMC OA, arXiv, Typst y un conjunto limitado de editoriales, lo que puede reducir la cobertura ante maquetaciones no representadas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero puede producir etiquetados erroneos en listas con formatos muy atipicos o en texto no bibliografico.
- Limitaciones de contexto o idioma: no se especifican la longitud maxima de contexto ni los idiomas soportados; la informacion solo indica que el modelo base es multilingue (mmBERT).
- Restricciones de licencia: apache-2.0 permite uso comercial y modificacion con atribucion; conviene conservar el aviso de licencia y los checksums del release.
- Caveat para produccion: el autor reporta verificacion con `bundle check` y `bundle scan` y checksums en `checksums.json`; se recomienda validar el modelo sobre el dominio concreto antes de desplegarlo, dado que los benchmarks son internos y de tamano reducido (40 articulos por conjunto de prueba).

## Enlaces

- Hugging Face: https://huggingface.co/scienceverse/bibr-ref-text-segmenter-v2
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
