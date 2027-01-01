# NerdManLLC/rocm-deployment-embed-v1

## Resumen

`rocm-deployment-embed-v1` es un modelo de embeddings de frases (dense retrieval) desarrollado por NerdMan LLC, una empresa de soluciones de IA con sede en West Allis, Wisconsin. Deriva de `sentence-transformers/all-MiniLM-L6-v2`, sobre el que se ha realizado un ajuste fino específico de dominio para alinear descripciones en lenguaje natural de cargas de trabajo de IA empresarial con perfiles de arquitectura de despliegue basados en AMD ROCm, hardware local, edge o híbrido.

El modelo resuelve un problema de recuperación semántica: en lugar de coincidencia exacta de palabras, convierte frases en vectores de 384 dimensiones (mean pooling y normalización L2, similitud coseno) que permiten recuperar el perfil de despliegue más adecuado para una necesidad dada, como serving con vLLM en Instinct MI300X, modelos GGUF cuantizados en GPU Radeon de consumo, dispositivos Ryzen AI con NPU, instalaciones air-gapped o arquitecturas híbridas con ráfagas a la nube.

Es relevante porque es un modelo pequeño (unos 22,7 millones de parámetros) que se ejecuta en CPU en milisegundos, con licencia Apache-2.0 y compatible con `text-embeddings-inference` y endpoints del Hub, lo que facilita su integración en pipelines de búsqueda semántica y sistemas RAG sobre documentación técnica de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base `all-MiniLM-L6-v2`) |
| Parametros totales | 22.713.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de tipo MiniLM con 22,7 millones de parámetros, ajustado a partir de `sentence-transformers/all-MiniLM-L6-v2`. Genera embeddings de 384 dimensiones mediante mean pooling y normalización L2, comparables con similitud coseno. La librería de referencia es `sentence-transformers`, y el pipeline declarado es `sentence-similarity` (feature-extraction / dense-retrieval).

El ajuste fino se realizó sobre un corpus de 28 perfiles distintos de arquitectura de despliegue (serving, entrenamiento y stacks RAG con AMD Instinct MI300X / MI325X / MI355X; estaciones de trabajo Radeon PRO; escritorios Radeon de consumo de 24 GB con GGUF; portátiles Ryzen AI con NPU y mini PC de memoria unificada; edge industrial; sitios seguros air-gapped; ráfaga híbrida a la nube; Kubernetes en nube privada; serving multi-inquilino; recuperación ante desastres; despliegues on-prem para pequeñas empresas y sanidad regulada). El conjunto de consultas consta de 280 descripciones de cargas de trabajo (10 por perfil), divididas en 224 de entrenamiento y 56 de test retenidas (8/2 por perfil, semilla 42). Se verificó ausencia de solapamiento exacto entre entrenamiento y test. No se indica en la información disponible el uso de RLHF, DPO ni datos de preentrenamiento adicionales.

## Capacidades

- Generación de embeddings de frases de 384 dimensiones para búsqueda semántica y recuperación densa.
- Recuperación de perfiles de arquitectura de despliegue de IA a partir de descripciones en inglés de cargas de trabajo.
- Similitud semántica entre consultas y documentos (pipeline `sentence-similarity`).
- Soporte de `feature-extraction` para integrar en pipelines de indexación y RAG.
- Ejecución en CPU (modelo de 22,7 M de parámetros), sin necesidad de GPU.
- Compatibilidad con `text-embeddings-inference` y endpoints del Hub.
- Sin capacidades de generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso; es exclusivamente un modelo de embeddings.
- Capacidad multilingüe limitada: solo inglés según los metadatos del modelo.

## Casos de uso

- Enrutado de consultas a arquitecturas de despliegue: dada una descripción de carga de trabajo en inglés, el modelo calcula el embedding y recupera por similitud coseno el perfil de despliegue más adecuado entre los 28 perfiles del corpus (por ejemplo, distinguir entre serving en MI300X con vLLM y edge industrial con NPU).
- Búsqueda semántica sobre documentación técnica de ROCm y hardware AMD: indexar manuales, notas de arquitectura y guías de dimensionamiento, y recuperar fragmentos relevantes aunque la consulta use sinónimos o formulaciones distintas.
- Asistente de dimensionamiento previo (pre-sizing) en un flujo RAG: combinar el embedding de la consulta del usuario con un LLM generativo para producir recomendaciones de hardware y software concretas.
- Integración en sistemas de soporte interno: recuperar respuestas sobre configuración de vLLM, cuantización GGUF o límites de VRAM en GPU Radeon a partir de una base de conocimiento interna.
- Clasificación y agrupación de solicitudes entrantes: agrupar por similitud coseno las peticiones de clientes o proyectos internos para asignarlas automáticamente al equipo o perfil de despliegue correspondiente.
- Filtrado previo en pipelines de evaluación: puntuar la relevancia de documentos candidatos antes de pasarlos a un modelo generativo, reduciendo el coste de contexto y latencia.
- Recomendación en herramientas de laboratorio de dimensionamiento: el modelo alimenta un laboratorio de sizing (el autor enlaza un Space de Hugging Face) para mapear requisitos a configuraciones de hardware AMD.
- Servicio de embeddings en CPU para entornos sin GPU: despliegue en servidores solo CPU para indexación de búsqueda semántica donde no se requiere un LLM generativo.

## Benchmarks y rendimiento

Evaluación sobre 56 consultas de test retenidas, cada una rankeada frente a los 28 perfiles de despliegue por similitud coseno (detalles en `eval_results.json`):

| Metrica | Baseline `all-MiniLM-L6-v2` | Fine-tuned `rocm-deployment-embed-v1` | Delta |
|---|---|---|---|
| Recall@1 | 0.8393 | 0.9643 | +0.1250 |
| Recall@3 | 0.9464 | 0.9821 | +0.0357 |
| Recall@5 | 0.9464 | 0.9821 | +0.0357 |
| MRR@5 | 0.8869 | 0.9732 | +0.0863 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, BEIR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere VRAM; el modelo tiene 22,7 M de parámetros y se ejecuta en CPU en milisegundos según la model card. El tamaño del repositorio es de 0,1 GB.
- GPU recomendadas: no aplica; la model card indica explícitamente que funciona en CPU. No se especifican GPU recomendadas para este modelo.
- Cabe en GPU de consumo: sí, aunque no es necesario; cabría en cualquier GPU consumer por su tamaño, pero la ejecución prevista es en CPU.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference`, endpoints del Hub; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada (la model card indica "milisegundos" en CPU sin cifras concretas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rocm-deployment-embed-v1` | 22,7 M | no disponible | Recall@1 0.9643; MRR@5 0.9732 en su corpus de 28 perfiles | Apache-2.0 | Hugging Face (76 descargas, 1 like a 31-12-2026) |
| `sentence-transformers/all-MiniLM-L6-v2` (base) | ~22,7 M | no disponible | Recall@1 0.8393; MRR@5 0.8869 en el mismo corpus | Apache-2.0 | Hugging Face, ampliamente usado |
| Otros modelos de embeddings específicos de dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de `all-MiniLM-L6-v2`, hereda las características de ese modelo base.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede recuperar el perfil de despliegue incorrecto si la consulta está fuera de la distribución del corpus de 28 perfiles.
- Limitación de dominio: el ajuste fino está orientado a un corpus muy concreto (28 perfiles de despliegue AMD ROCm y edge); su rendimiento fuera de ese dominio no está verificado.
- Limitación de idioma: solo inglés; las consultas en castellano u otros idiomas no están soportadas según los metadatos.
- Longitud de contexto: no disponible en la información proporcionada; conviene verificar en la tokenizer config del repositorio antes de indexar documentos largos.
- Restricciones de licencia: Apache-2.0, sin restricciones conocidas para uso comercial; mantener avisos de licencia y atribución.
- Caveats para producción: conjunto de evaluación pequeño (56 consultas retenidas); el autor comparte 76 descargas y 1 like en el Hub a 31-12-2026, lo que sugiere adopción incipiente; validar en el dominio propio antes de desplegar.
- El modelo no genera texto ni soporta tool calling; debe combinarse con un LLM generativo o un motor de búsqueda para tareas de respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NerdManLLC/rocm-deployment-embed-v1
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Sitio del autor: https://nerdmanai.com
- Perfil de LinkedIn del autor: https://www.linkedin.com/in/anthony-horton-024689457/
- Contacto: mailto:hello@nerdmanai.com
- Space del autor (ROCm Local AI Sizing Lab): https://huggingface.co/spaces/NerdManLLC/rocm-local-ai-sizing-lab
- Resultados de evaluación (archivo en el repo): https://huggingface.co/NerdManLLC/rocm-deployment-embed-v1/blob/main/eval_results.json
- Corpus de perfiles (archivo en el repo): https://huggingface.co/NerdManLLC/rocm-deployment-embed-v1/blob/main/data/corpus.jsonl
- Carpeta de datos en el repo: https://huggingface.co/NerdManLLC/rocm-deployment-embed-v1/tree/main/data
