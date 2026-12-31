# nerdmanai/rocm-deployment-embed-v1

## Resumen

`rocm-deployment-embed-v1` es un modelo de embeddings de recuperación densa (dense retrieval) desarrollado por NerdMan LLC, una empresa estadounidense de soluciones de IA con sede en West Allis, Wisconsin. Se trata de un ajuste fino de `sentence-transformers/all-MiniLM-L6-v2` (arquitectura BERT, 22,7 millones de parámetros) especializado en emparejar descripciones en lenguaje natural de cargas de trabajo de IA empresarial con perfiles de arquitectura de despliegue sobre AMD ROCm, GPUs Instinct, Radeon, NPUs Ryzen AI, entornos air-gapped e híbridos.

El modelo no genera texto: produce embeddings de 384 dimensiones (mean pooling con normalización L2, similitud coseno) pensados para búsqueda semántica y sistemas RAG sobre documentación técnica de despliegue. Su relevancia radica en que cubre un nicho muy concreto —la selección de arquitectura de inferencia sobre hardware AMD— con un modelo pequeño que se ejecuta en CPU en milisegundos y con licencia Apache-2.0.

El ajuste se realizó sobre un corpus de 28 perfiles de arquitectura de despliegue y 280 consultas de carga de trabajo, lo que produce una mejora medible frente al modelo base en las métricas de recuperación publicadas por el autor (Recall@1 de 0,8393 a 0,9643).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base `sentence-transformers/all-MiniLM-L6-v2` |
| Parametros totales | 22.713.216 (~22,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base MiniLM-L6 admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,1 GB) |
| Dimension del embedding | 384 (mean pooling + normalizacion L2) |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 6 capas y 384 dimensiones de embedding derivado de `all-MiniLM-L6-v2`, que a su vez es un destilado de MiniLM. Al ser un modelo de embeddings, no emplea decodificacion autoregresiva ni fases de RLHF o DPO: el ajuste es supervisado sobre pares consulta-perfil.

El entrenamiento se realizo con un corpus de 28 perfiles distintos de arquitectura de despliegue (AMD Instinct MI300X/MI325X/MI355X para serving, entrenamiento y stacks RAG; estaciones Radeon PRO; escritorios Radeon de 24 GB con GGUF; portatiles Ryzen AI con NPU y mini PCs de memoria unificada; edge industrial; entornos air-gapped; hybrid cloud burst; Kubernetes en nube privada; serving multi-tenant; recuperacion ante desastres; y despliegues on-prem para pymes y sanidad regulada). Las consultas son 280 descripciones de cargas de trabajo empresariales (10 por perfil), divididas por perfil en 224 de entrenamiento y 56 de test con semilla 42. El autor declara cero solapamiento exacto entre train y test y controles de fuga mediante similitud coseno TF-IDF.

## Capacidades

- Generacion de embeddings de frases y parrafos de 384 dimensiones para recuperacion densa y similitud semantica.
- Busqueda semantica sobre documentacion tecnica de despliegue de IA en hardware AMD (ROCm, Instinct, Radeon, Ryzen AI).
- Emparejamiento consulta-perfil: dada una descripcion de carga de trabajo, recupera el perfil de arquitectura de despliegue mas adecuado.
- Soporte de feature-extraction y uso directo con `sentence-transformers`.
- Compatible con Text Embeddings Inference (TEI) y con endpoints compatibles segun los tags del Hub.
- Capacidad monoidioma: solo ingles.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; no genera texto.

## Casos de uso

- Seleccion de arquitectura de despliegue: un ingeniero describe su carga ("servir un LLM de 70B en un solo GPU de datacenter") y el modelo recupera el perfil mas cercano (por ejemplo, MI300X de 192 GB con vLLM en BF16/FP8) para reducir el tiempo de decision de infraestructura.
- RAG sobre documentacion interna de ROCm: indexar guias, notas de version y runbooks de despliegue y recuperar fragmentos relevantes aunque la consulta use vocabulario distinto al del documento.
- Asistente de preventa tecnica: alimentar un chatbot que clasifique requisitos de clientes (air-gapped, on-prem, hibrido, edge) y sugiera la arquitectura AMD correspondiente.
- Enrutamiento de tickets de soporte: clasificar incidencias de despliegue por perfil de arquitectura para asignarlas al equipo o runbook adecuado.
- Indexacion de catalogos de hardware y configuraciones: busqueda semantica sobre fichas de GPU, NPU y combinaciones de cuantizacion para localizar la opcion compatible con un presupuesto o requisito de memoria.
- Filtrado previo en pipelines de evaluacion: como primera etapa de recuperacion sobre un corpus grande de perfiles antes de un re-ranking con un modelo mayor, aprovechando su coste casi nulo en CPU.
- Clasificacion de requisitos regulatorios: detectar consultas que implican entornos air-gapped, sanidad regulada o defensa y recuperar los perfiles que cumplen esas restricciones.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre 56 consultas de test no vistas, rankeadas frente a los 28 perfiles de arquitectura por similitud coseno (fichero `eval_results.json`):

| Metrica | Base `all-MiniLM-L6-v2` | Fine-tuned `rocm-deployment-embed-v1` | Delta |
|---|---|---|---|
| Recall@1 | 0,8393 | 0,9643 | +0,1250 |
| Recall@3 | 0,9464 | 0,9821 | +0,0357 |
| Recall@5 | 0,9464 | 0,9821 | +0,0357 |
| MRR@5 | 0,8869 | 0,9732 | +0,0863 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible. Las cifras anteriores son internas del autor y se limitan a su corpus de 28 perfiles y 56 consultas de test.

## Requisitos de hardware

- VRAM estimada: practicamente nula en GPU; el modelo (22,7 M de parametros, repo de 0,1 GB) cabe en CPU y en cualquier GPU con unos cientos de MB de memoria.
- GPU recomendadas: no requiere GPU. Funciona en CPU; puede ejecutarse en cualquier GPU AMD o NVIDIA sin requisitos especificos.
- GPU de consumo: cabe en cualquier GPU de consumo e integrada, e incluso en dispositivos edge.
- Opciones de despliegue: `sentence-transformers` (Python), Text Embeddings Inference (TEI, segun los tags del Hub), endpoints compatibles con la API de embeddings, y despliegue en contenedores sobre CPU o GPU.
- Latencia y throughput: no se publican cifras; el autor indica que la codificacion en CPU se completa en milisegundos, coherente con un encoder de 22,7 M de parametros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| `rocm-deployment-embed-v1` | 22,7 M | No disponible (base: 512 tokens) | 384 | Ingles | Apache-2.0 | Ajustado a perfiles de despliegue AMD ROCm |
| `sentence-transformers/all-MiniLM-L6-v2` | ~22,7 M | 512 tokens | 384 | Ingles | Apache-2.0 | Modelo base generalista; Recall@1 0,8393 en el test del autor |
| `BAAI/bge-small-en-v1.5` | ~33 M | 512 tokens | 384 | Ingles | MIT | Embeddings generalistas de recuperacion, sin especializacion en ROCm |
| `intfloat/e5-small-v2` | ~33 M | 512 tokens | 384 | Ingles | MIT | Embeddings generalistas con prefijos de tarea |

La comparativa con bge-small y e5-small se basa en caracteristicas publicas conocidas de esos modelos; no se dispone de evaluaciones cruzadas en el corpus del autor.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste esta orientado a perfiles de despliegue AMD ROCm; su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al del modelo base.
- Solo ingles: no se garantiza calidad en castellano ni en otros idiomas.
- Corpus de evaluacion pequeno (28 perfiles, 56 consultas de test) y generado por el propio autor; las metricas pueden no generalizar a consultas reales de produccion.
- Riesgo de sobreajuste al vocabulario de los perfiles de entrenamiento: consultas con jerga muy distinta pueden recuperar perfiles incorrectos.
- No es un modelo generativo: no puede responder preguntas ni resumir; solo produce vectores.
- Longitud de contexto no documentada en la model card; hereda el limite de 512 tokens del modelo base, insuficiente para documentos largos sin troceado previo.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia y procedencia del modelo base y de los datos de ajuste.
- El modelo tiene un uso muy bajo en el Hub (71 descargas, 1 like) y no cuenta con validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/nerdmanai/rocm-deployment-embed-v1
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Space del autor (ROCm Local AI Sizing Lab): https://huggingface.co/spaces/NerdManLLC/rocm-local-ai-sizing-lab
- Web del autor: https://nerdmanai.com
- LinkedIn del autor: https://www.linkedin.com/in/anthony-horton-024689457/
- Contacto: hello@nerdmanai.com
- Fichero de evaluacion: `eval_results.json` (en el repositorio del modelo)
- Corpus: `data/corpus.jsonl` (en el repositorio del modelo)
