# nerdmanai/rocm-deployment-embed-v1

## Resumen

`rocm-deployment-embed-v1` es un modelo de embeddings de frases (dense retrieval) desarrollado por NerdMan LLC, un fine-tune de `sentence-transformers/all-MiniLM-L6-v2` orientado a una tarea muy concreta: mapear descripciones en lenguaje natural de cargas de trabajo de IA empresarial hacia perfiles de arquitectura de despliegue basados en AMD ROCm, hardware local, edge o hibrido. Con 22,7 millones de parametros y una dimension de embedding de 384, es un modelo ligero que puede ejecutarse en CPU y que sirve como capa de recuperacion semantica en asistentes de dimensionamiento o catalogos de arquitecturas de referencia.

Su relevancia radica en que demuestra como un modelo base pequeno y generico (Apache-2.0) puede especializarse con un corpus sintetico pequeno (28 perfiles y 280 consultas) para mejorar de forma medible la recuperacion: Recall@1 pasa de 0,8393 a 0,9643 y MRR@5 de 0,8869 a 0,9732 sobre 56 consultas de test retenidas. No es un modelo generativo ni de razonamiento, sino un encoder BERT de recuperacion densa entrenado con `MultipleNegativesRankingLoss`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base `sentence-transformers/all-MiniLM-L6-v2`) |
| Parametros totales | 22.713.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base MiniLM, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en BF16/FP32 segun el repo; el autor indica que corre en CPU) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |
| Dimension de embedding | 384 (mean pooling + normalizacion L2, similitud coseno) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT derivado de `all-MiniLM-L6-v2`, con pooling por media y normalizacion L2 para producir embeddings de 384 dimensiones comparables mediante similitud coseno. El fine-tune se realizo con `MultipleNegativesRankingLoss`, 4 epocas, batch size 16 y learning rate 2e-5, sobre pares (consulta, perfil positivo), ejecutado en CPU.

Los datos de entrenamiento son un corpus sintetico y curado por el autor: 28 perfiles distintos de arquitectura de despliegue (serving con Instinct MI300X/MI325X/MI355X, workstations Radeon PRO, escritorios con Radeon 24 GB y GGUF, portatiles Ryzen AI NPU, mini PC con memoria unificada, edge industrial, entornos air-gapped, hibrido con burst a nube, Kubernetes en nube privada, serving multi-tenant, recuperacion ante desastres y despliegues on-prem en pequenas empresas y sanidad regulada) y 280 consultas de carga de trabajo (10 por perfil). El split es aleatorio por perfil: 224 consultas de entrenamiento y 56 de test retenidas (8/2 por perfil, semilla 42). Se verifico que no hubiera solapamiento exacto entre train y test, con una similitud coseno TF-IDF maxima de 0,42 entre cualquier consulta de test y cualquier consulta de entrenamiento. El benchmark es sintetico y de dominio especifico, no datos reales de clientes.

## Capacidades

- Generacion de embeddings de frases en ingles para recuperacion densa y busqueda semantica.
- Recuperacion de arquitecturas de despliegue a partir de descripciones de cargas de trabajo en lenguaje natural.
- Ranking por similitud coseno sobre un corpus de perfiles (28 perfiles en el benchmark del autor).
- Ejecucion en CPU sin GPU, apta para entornos con recursos limitados.
- Compatible con `sentence-transformers` y con `text-embeddings-inference` (etiqueta `endpoints_compatible`).
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Descubrimiento de infraestructura: dada una descripcion de carga de trabajo ("necesitamos servir un modelo de 70B en un solo GPU de centro de datos"), el modelo devuelve un ranking de perfiles de despliegue candidatos (por ejemplo, MI300X 192 GB con vLLM) que alimentan una shortlist para el equipo de arquitectura.
- Copilotos de dimensionamiento y asesoria: como capa de recuperacion en un asistente que traduce requisitos del cliente a arquitecturas de referencia ROCm, local o hibrida, con el perfil recuperado como contexto para una fase posterior.
- Busqueda semantica sobre catalogos internos de arquitecturas: indexar los perfiles de despliegue de una organizacion y recuperar los mas adecuados para cada consulta de requisitos, sin necesidad de un LLM generativo.
- Clasificacion de requisitos regulatorios: consultas como entornos air-gapped, cumplimiento HIPAA o sanidad regulada se mapean a perfiles on-prem o hibridos concretos gracias al entrenamiento especifico del dominio.
- Filtrado previo en pipelines de RAG: usar el modelo como primer recuperador barato (CPU) antes de pasar los candidatos a un reranker o a un modelo generativo, reduciendo coste y latencia.
- Enrutamiento de solicitudes en portales de preventa: clasificar automaticamente las consultas entrantes de clientes hacia el patron de despliegue mas probable (edge, workstation, centro de datos o nube hibrida) para asignarlas al especialista adecuado.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 56 consultas de test retenidas, rankeadas frente a los 28 perfiles de despliegue por similitud coseno:

| Metrica | Baseline `all-MiniLM-L6-v2` | Fine-tuned `rocm-deployment-embed-v1` | Delta |
|---|---|---|---|
| Recall@1 | 0,8393 | 0,9643 | +0,1250 |
| Recall@3 | 0,9464 | 0,9821 | +0,0357 |
| Recall@5 | 0,9464 | 0,9821 | +0,0357 |
| MRR@5 | 0,8869 | 0,9732 | +0,0863 |

Los resultados corresponden a un benchmark sintetico y de dominio especifico elaborado por NerdMan LLC; no hay datos de benchmarks publicos estandar (MTEB, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el autor indica que corre en CPU. Con 22,7 millones de parametros, los pesos ocupan del orden de decenas de MB en FP32 y menos en BF16/FP16.
- GPU recomendadas: no aplica; cualquier GPU es suficiente si se desea acelerar, pero el caso de uso declarado es CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque no es necesario.
- Opciones de despliegue: `sentence-transformers` (Python), `text-embeddings-inference` (etiqueta `endpoints_compatible`), y cualquier runtime que cargue safetensors de BERT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Notas |
|---|---|---|---|---|---|
| `nerdmanai/rocm-deployment-embed-v1` | 22,7 M | no disponible | 384 | Apache-2.0 | Fine-tune de dominio para despliegues ROCm/local/hibrido |
| `sentence-transformers/all-MiniLM-L6-v2` | ~22,7 M | no disponible | 384 | Apache-2.0 | Modelo base generico; Recall@1 0,8393 en el benchmark del autor |
| Otros encoders de recuperacion densa (p. ej. familia MiniLM) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo base, ya que no hay datos de otros modelos en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera inferior.
- El benchmark es sintetico y de dominio especifico (28 perfiles, 280 consultas); no hay validacion sobre datos reales de clientes ni sobre corpus mas amplios.
- Riesgo de sobreajuste al vocabulario y a los 28 perfiles concretos del corpus de entrenamiento; consultas fuera de ese dominio pueden degradar la recuperacion.
- No es un modelo generativo: no produce respuestas, solo embeddings; cualquier uso en un asistente requiere una capa adicional de generacion o de logica de negocio.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el corpus sintetico deben verificarse por el usuario antes de un despliegue en produccion.
- La longitud de contexto no esta documentada en la model card; conviene comprobar la del modelo base antes de indexar textos largos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nerdmanai/rocm-deployment-embed-v1
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Web del autor: https://nerdmanai.com
- LinkedIn del autor: https://www.linkedin.com/in/anthony-horton-024689457/
- Contacto: mailto:hello@nerdmanai.com
- Fichero de evaluacion: `eval_results.json` (en el repositorio del modelo)
- Corpus: `data/corpus.jsonl` (en el repositorio del modelo)
