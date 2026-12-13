# Singaraj/sante-embed-v2

## Resumen

sante-embed-v2 es un modelo de embeddings de texto orientado a recuperacion de informacion en el dominio medico, publicado por Singaraj B en Hugging Face. Resuelve el problema de la busqueda semantica y el reranking sobre corpus biomedicos, donde los modelos de embeddings genericos suelen rendir peor por la terminologia especializada. El modelo se distribuye con la libreria sentence-transformers y una licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Tecnicamente, no es un modelo entrenado desde cero: parte de un modelo base de sentence-transformers (no especificado en la model card) al que se aplica un ajuste fino con LoRA y un objetivo contrastivo InfoNCE con negativos en el lote y negativos duros. Los adaptadores de dominio se entrenaron por separado y se fusionaron en un unico conjunto de pesos. El repositorio ocupa 0,9 GB y se publica en formato safetensors.

La relevancia actual del modelo es acotada pero concreta: cubre el nicho de retrieval medico con un artefacto ligero, entrenado en una sola GPU NVIDIA L40S, y con una interfaz de uso que distingue entre instruccion de tarea para consultas y codificacion directa para documentos. No hay datos publicados sobre dimensiones del embedding, longitud maxima de secuencia ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base de sentence-transformers con adaptadores LoRA fusionados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con artefactos peft/LoRA) |

## Arquitectura y entrenamiento

El modelo es un encoder de frases basado en sentence-transformers, ajustado mediante parameter-efficient fine-tuning con LoRA. La funcion de perdida es InfoNCE contrastiva, con negativos en el lote y negativos duros, un esquema habitual en embeddings de retrieval de alta calidad. Segun la model card, se entrenaron adaptadores especificos de dominio de forma separada y posteriormente se fusionaron en un unico modelo, lo que sugiere una estrategia de especializacion por subdominio medico antes de la consolidacion.

El entrenamiento se ejecuto en una unica GPU NVIDIA L40S, con computo proporcionado por CloudRift a traves de su programa AI Builder Grant. No se especifican el modelo base concreto, el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO (poco habituales en modelos de embeddings). Tampoco se detalla la dimension del vector de embedding ni la longitud maxima de secuencia soportada, datos que la model card omite.

## Capacidades

- Generacion de embeddings de texto para similitud semantica entre consultas y documentos.
- Retrieval medico: recuperacion de pasajes que responden a una pregunta clinica.
- Reranking de candidatos recuperados en pipelines de busqueda.
- Clustering de documentos biomedicos por similitud de embedding.
- Soporte de instruccion de tarea en la consulta: las queries aceptan una linea de instruccion (por ejemplo, "Given a medical question, retrieve passages that answer it"), mientras que los documentos se codifican sin prompt.
- Compatibilidad con el ecosistema sentence-transformers y con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Busqueda semantica en bases de conocimiento medico: indexar articulos, guias clinicas o fichas de medicamentos y recuperar los pasajes mas relevantes para una consulta en lenguaje natural. El modelo esta entrenado especificamente para este tipo de correspondencia pregunta-pasaje.
- Reranking en pipelines RAG sanitarios: usar el modelo como segunda etapa tras un retrieval lexical (BM25) para reordenar candidatos por similitud semantica antes de pasarlos a un LLM generador.
- Asistencia a la documentacion clinica: dado un caso o sintoma descrito por un profesional, recuperar literatura de referencia o protocolos internos relacionados.
- Deduplicacion y agrupacion de registros medicos: generar embeddings de informes o historiales y aplicar clustering para detectar duplicados o agrupar casos similares.
- Construccion de motores de busqueda internos para hospitales o aseguradoras: indexar su corpus propio (protocolos, normativas, FAQs) y ofrecer busqueda semantica sobre el, con la ventaja de la licencia Apache-2.0 para despliegue comercial.
- Evaluacion de similitud entre pares de textos clinicos: comparar descripciones de sintomas, diagnosticos o tratamientos para tareas de validacion y control de calidad de datos.
- Filtrado de contenido en foros o plataformas de salud: detectar consultas duplicadas o agrupar hilos por tematica medica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,9 GB, por lo que la inferencia en bfloat16 deberia caber holgadamente en GPUs de consumo con 8 GB o mas.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L40S; para inferencia, cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de modelos con 8 GB o mas, aunque la cifra exacta depende del modelo base, que no se especifica.
- Opciones de despliegue: sentence-transformers (libreria nativa), integracion con la Inference API de Hugging Face (tag `endpoints_compatible`), y potencialmente Text Embeddings Inference (TEI) de Hugging Face para servir embeddings a escala. No se documenta soporte explicito de vLLM, llama.cpp u Ollama, que no son el entorno natural para un encoder de embeddings.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones suficientes (modelo base, dimension del embedding, contexto) para establecer una comparativa cuantitativa fiable con alternativas como PubMedBERT, BioLORD o los modelos de embeddings medicos de sentence-transformers. Se indica, por tanto, que la comparativa no esta disponible.

## Limitaciones y advertencias

- La model card no especifica el modelo base, la dimension del embedding ni la longitud maxima de secuencia, lo que dificulta evaluar su idoneidad para documentos largos.
- No hay benchmarks publicados: el rendimiento real en retrieval medico es desconocido y debe validarse contra un conjunto de evaluacion propio antes de usarlo en produccion.
- El modelo esta especializado en dominio medico; su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al de embeddings genericos.
- No se declaran los idiomas soportados. El ejemplo de uso esta en ingles, por lo que el soporte de castellano no esta garantizado.
- Riesgo de alucinacion no aplica directamente (es un modelo de embeddings, no generativo), pero si existe riesgo de recuperar pasajes irrelevantes o de falsos positivos en similitud, con implicaciones serias en contextos clinicos.
- En aplicaciones sanitarias, cualquier uso debe acompanarse de supervision humana y de validacion clinica; el modelo no sustituye el juicio medico.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El tag `peft` sugiere que los pesos pueden requerir cargar adaptadores LoRA ademas del modelo base, lo que anade complejidad al despliegue si no se han fusionado por completo.

## Enlaces

- Hugging Face: https://huggingface.co/Singaraj/sante-embed-v2
- CloudRift (proveedor de computo del grant): https://cloudrift.ai
