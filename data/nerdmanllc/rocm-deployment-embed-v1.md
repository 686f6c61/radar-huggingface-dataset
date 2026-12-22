# NerdManLLC/rocm-deployment-embed-v1

## Resumen

`rocm-deployment-embed-v1` es un modelo de embeddings densos para recuperación semántica (dense retrieval) desarrollado por NerdMan LLC, una consultora de IA con sede en Milwaukee (EE. UU.). Se trata de un fine-tuning de `sentence-transformers/all-MiniLM-L6-v2` (arquitectura BERT de 22,7 millones de parámetros) especializado en emparejar descripciones en lenguaje natural de cargas de trabajo de IA empresarial con perfiles de arquitectura de despliegue sobre AMD ROCm: servidores con Instinct MI300X/MI325X, estaciones Radeon PRO, portátiles con NPU Ryzen AI, entornos air-gapped, despliegues híbridos con burst a nube y clústeres Kubernetes privados.

El modelo genera embeddings de 384 dimensiones mediante mean pooling y normalización L2, y se usa con similitud coseno para clasificar o recuperar el perfil de despliegue más adecuado para una consulta. Su relevancia práctica radica en que sirve como capa de recuperación en asistentes de dimensionamiento (sizing) e infraestructura, y en que funciona íntegramente en CPU, lo que facilita su integración en pipelines de búsqueda semántica sin necesidad de GPU.

El modelo es muy pequeño (22,7 M de parámetros, repositorio de 0,1 GB), está publicado bajo licencia Apache-2.0 y soporta únicamente inglés. Su corpus de evaluación es un benchmark sintético propio de 28 perfiles de arquitectura y 280 consultas, no datos reales de clientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base `sentence-transformers/all-MiniLM-L6-v2` |
| Parametros totales | 22.713.216 (~22,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de all-MiniLM-L6-v2, no especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar de BERT, no documentada por el autor) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `sentence-transformers`) |
| Dimension de embedding | 384 (mean pooling + normalizacion L2, similitud coseno) |
| Funcion de perdida de entrenamiento | MultipleNegativesRankingLoss |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo parte de `all-MiniLM-L6-v2`, un transformer encoder tipo BERT de 6 capas y 384 dimensiones de embedding, y se ha fine-tuneado para una tarea concreta de recuperación densa: dada una descripción de carga de trabajo empresarial, recuperar el perfil de arquitectura de despliegue más afín. El entrenamiento emplea `MultipleNegativesRankingLoss` con pares (consulta, perfil positivo), 4 épocas, tamaño de lote 16 y tasa de aprendizaje 2e-5, ejecutado en CPU.

El corpus de entrenamiento y evaluación es sintético y propiedad de NerdMan LLC: 28 perfiles distintos de arquitectura de despliegue (Instinct MI300X/MI325X/MI355X para serving, entrenamiento y RAG; estaciones Radeon PRO; escritorios Radeon de 24 GB con GGUF; portátiles Ryzen AI con NPU y mini PC de memoria unificada; edge industrial; sitios air-gapped; burst híbrido a nube; Kubernetes en nube privada; serving multi-tenant; recuperación ante desastres; despliegues on-prem para pymes y sanidad regulada) y 280 consultas en inglés (10 por perfil). El reparto es aleatorio por perfil: 224 consultas de entrenamiento y 56 de test (8/2 por perfil, semilla 42). El autor declara ausencia de solapamiento exacto entre train y test y una similitud coseno TF-IDF máxima de 0,42 entre cualquier consulta de test y cualquier consulta de entrenamiento.

## Capacidades

- Extracción de features y generación de embeddings de frases o párrafos en inglés (384 dimensiones).
- Búsqueda semántica y recuperación densa sobre corpus de perfiles de despliegue.
- Clasificación por similitud coseno: ordena los 28 perfiles del corpus según afinidad con una consulta.
- Emparejamiento de descripciones de cargas de trabajo con patrones de infraestructura (Instinct, Radeon, Ryzen AI NPU, edge, air-gapped, híbrido, Kubernetes).
- Ejecución en CPU, sin GPU, con baja huella de memoria (~0,1 GB de repositorio).
- Compatible con `sentence-transformers` y con `text-embeddings-inference` (etiqueta `endpoints_compatible` en el Hub).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un modelo de embeddings, no generativo.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Descubrimiento de infraestructura en consultoría: dada la descripción de la carga de trabajo de un cliente ("necesitamos servir un modelo de 70B en un solo servidor interno"), el modelo devuelve un ranking de perfiles de arquitectura candidatos (Instinct MI300X en BF16/FP8 con vLLM, híbrido con burst a nube, etc.) para iniciar el dimensionamiento.
- Copiloto de sizing y arquitectura: integrado como capa de recuperación en un asistente que mapea requisitos (presupuesto, soberanía de datos, latencia, cumplimiento) a arquitecturas de referencia documentadas en el corpus.
- Búsqueda semántica sobre catálogos internos de arquitecturas: indexar los 28 perfiles (o una versión ampliada) y recuperar los tres mejores por similitud coseno con `normalize_embeddings=True`.
- Triaje de requisitos regulatorios: consultas como "un hospital quiere resumir notas clínicas en sus propios servidores por cumplimiento HIPAA" se emparejan con perfiles on-prem regulados o air-gapped.
- Enrutamiento de consultas en un portal de preventa: clasificar automáticamente las solicitudes entrantes hacia la línea de producto adecuada (Instinct de centro de datos, Radeon de escritorio, NPU en portátil, edge industrial).
- Indexación y búsqueda en entornos sin GPU: al ejecutarse en CPU, encaja en servidores de solo CPU que construyen índices de búsqueda semántica donde no se requiere un LLM generativo.
- Filtrado previo en pipelines RAG: usar el modelo como recuperador ligero de primera etapa para seleccionar documentos de arquitectura antes de pasar a un modelo generativo.

## Benchmarks y rendimiento

Evaluación del autor sobre 56 consultas de test retenidas, rankeadas contra los 28 perfiles de arquitectura por similitud coseno (detalles en `eval_results.json` del repositorio):

| Metrica | Baseline `all-MiniLM-L6-v2` | `rocm-deployment-embed-v1` | Delta |
|---|---|---|---|
| Recall@1 | 0,8393 | 0,9643 | +0,1250 |
| Recall@3 | 0,9464 | 0,9821 | +0,0357 |
| Recall@5 | 0,9464 | 0,9821 | +0,0357 |
| MRR@5 | 0,8869 | 0,9732 | +0,0863 |

Advertencia: el benchmark es sintético, curado por el propio autor y de dominio muy específico (28 perfiles, 56 consultas de test). Los resultados no son comparables con benchmarks generales como MTEB ni con datos reales de clientes.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está pensado para ejecutarse en CPU (~22,7 M de parámetros, repositorio de 0,1 GB).
- GPU recomendadas: no requiere GPU. Puede ejecutarse en cualquier GPU (incluidas Radeon e Instinct con ROCm) si se desea acelerar el encoding por lotes, pero no hay requisitos documentados.
- Cabe en cualquier equipo consumer: portátiles, mini PC, servidores de solo CPU; también en placas con NPU Ryzen AI si el stack lo permite.
- Opciones de despliegue: `sentence-transformers` (referencia del autor), `text-embeddings-inference` (etiqueta `endpoints_compatible`), y cualquier runtime compatible con modelos BERT en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Enfoque |
|---|---|---|---|---|---|
| `rocm-deployment-embed-v1` | ~22,7 M | no disponible | 384 | Apache-2.0 | Recuperación de perfiles de despliegue AMD ROCm (dominio específico) |
| `sentence-transformers/all-MiniLM-L6-v2` (base) | ~22,7 M | no disponible | 384 | Apache-2.0 | Embeddings de propósito general en inglés |
| `BAAI/bge-small-en-v1.5` | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | Embeddings generales en inglés (referencia habitual de la categoría) |

El modelo fine-tuneado supera a su base en el benchmark propio del autor (Recall@1 0,9643 frente a 0,8393), pero esa ventaja solo está medida en el dominio de perfiles de despliegue ROCm; fuera de ese dominio no hay datos comparativos. No se dispone de comparaciones con otros modelos de la categoría en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy estrecho: el fine-tuning está orientado a 28 perfiles de arquitectura de despliegue; fuera de ese vocabulario y temática el rendimiento puede degradarse respecto al modelo base.
- Solo inglés: no soporta consultas ni corpus en castellano ni otros idiomas.
- Benchmark sintético y autoevaluado: los resultados provienen de 56 consultas de test generadas por el autor, no de datos reales de clientes; la generalización a consultas reales no está verificada.
- Riesgo de falsos positivos por similitud superficial: al ser un modelo de embeddings pequeño, consultas ambiguas pueden ordenar perfiles parecidos de forma incorrecta; conviene recuperar top-3 o top-5 y filtrar con reglas.
- Sin datos de sesgo publicados: no hay evaluación de sesgos ni de robustez frente a consultas adversariales.
- Licencia Apache-2.0: permite uso comercial y modificación, con las obligaciones estándar de atribución y aviso de licencia; el modelo base también es Apache-2.0.
- En producción: no usar como clasificador determinista sin umbral de confianza; el autor no documenta calibración de scores ni longitud máxima de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/NerdManLLC/rocm-deployment-embed-v1
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Web del autor: https://nerdmanai.com
- LinkedIn del autor: https://www.linkedin.com/in/anthony-horton-024689457/
- Contacto: hello@nerdmanai.com
- Artefactos citados en el repositorio (no verificables desde la información proporcionada): `eval_results.json`, `data/corpus.jsonl`, directorio `data/`
