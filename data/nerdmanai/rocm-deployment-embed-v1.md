# nerdmanai/rocm-deployment-embed-v1

## Resumen

`rocm-deployment-embed-v1` es un modelo de embeddings de oraciones (dense retrieval) desarrollado por NerdMan LLC, un derivado afinado de `sentence-transformers/all-MiniLM-L6-v2`. Su proposito concreto es mapear descripciones en lenguaje natural de cargas de trabajo de IA empresarial hacia perfiles de arquitectura de despliegue sobre hardware AMD (ROCm/Instinct MI300X y MI325X, Radeon PRO, GPUs de consumo con GGUF cuantizado, NPUs Ryzen AI, entornos air-gapped y disenos hibridos con cloud burst).

Con unos 22,7 millones de parametros y una dimension de embedding de 384, el modelo esta pensado para ejecutarse en CPU en milisegundos y para alimentar busquedas semanticas sobre documentacion tecnica de despliegue. La relevancia actual reside en que el ecosistema ROCm carece de modelos de recuperacion especializados en su propio dominio: este afinado mejora la recuperacion respecto al modelo base en un corredor de 28 perfiles de arquitectura.

El repositorio es pequeno (0,1 GB), se distribuye en `safetensors` bajo licencia Apache-2.0 y esta etiquetado como compatible con `text-embeddings-inference` y con endpoints alojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), derivado de `all-MiniLM-L6-v2` |
| Parametros totales | 22.713.216 (~22,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (tamano del repo: 0,1 GB) |
| Dimension de embedding | 384 (mean pooling + normalizacion L2, similitud coseno) |
| Pipeline | `sentence-similarity` / `feature-extraction` |
| Libreria | `sentence-transformers` |

## Arquitectura y entrenamiento

El modelo parte del encoder BERT mini afinado `sentence-transformers/all-MiniLM-L6-v2` y se ha especializado mediante un afinado de recuperacion densa sobre un corpus propio de 28 perfiles distintos de arquitectura de despliegue (servicio y entrenamiento en Instinct MI300X/MI325X/MI355X, estaciones Radeon PRO, escritorios Radeon de 24 GB con GGUF, portatiles Ryzen AI con NPU y mini PCs de memoria unificada, edge industrial, sedes air-gapped, cloud burst hibrido, Kubernetes en nube privada, servicio multi-inquilino, recuperacion ante desastres y despliegues on-prem en pequenas empresas y salud regulada).

El conjunto de entrenamiento consta de 280 consultas empresariales (10 por perfil) divididas por perfil en 224 de entrenamiento y 56 de test retenidas (8/2 por perfil, semilla 42), con verificacion de que no existe solapamiento exacto entre entrenamiento y test. No se informa del numero de tokens de entrenamiento ni de la composicion completa del dataset mas alla de las consultas y el corpus citados; tampoco se documenta el uso de RLHF o DPO, algo esperable en un modelo de embeddings. La innovacion principal es la adaptacion de dominio: el afinado alinea semanticamente descripciones coloquiales de cargas de trabajo con perfiles tecnicos concretos.

## Capacidades

- Generacion de embeddings de oraciones de 384 dimensiones con mean pooling y normalizacion L2, optimizados para similitud coseno.
- Recuperacion densa (dense retrieval) y busqueda semantica sobre documentacion tecnica de despliegue.
- Mapeo de descripciones de cargas de trabajo empresariales a perfiles de arquitectura de despliegue compatibles.
- Clasificacion y ranking de documentos por afinidad semantica, con evaluacion sobre 28 perfiles de arquitectura.
- Ejecucion en CPU con latencia de milisegundos, sin necesidad de GPU.
- Etiquetas orientadas a despliegue empresarial: ROCm, Instinct MI300X, local-ai y enterprise-ai.
- Compatibilidad con `text-embeddings-inference` y servicios de endpoints alojados.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento (etiquetas think): es un encoder de embeddings.

## Casos de uso

- Busqueda semantica en documentacion de despliegue ROCm: indexar guias de configuracion, tamanos de VRAM y recetas de vLLM sobre MI300X y recuperar el documento adecuado aunque la consulta use vocabulario distinto al del titulo.
- Asistente de seleccion de hardware para clientes empresariales: dado un requisito en lenguaje natural ("servir un modelo de 70B en una sola GPU de datacenter"), el modelo devuelve los perfiles de despliegue mas cercanos por similitud coseno.
- Enrutamiento de consultas en una plataforma de soporte: clasificar tickets o preguntas hacia el perfil de arquitectura correspondiente (air-gapped, hibrido, NPU edge) antes de escalarlos a un ingeniero.
- Indice de recuperacion para un chatbot RAG sobre el catalogo de soluciones de NerdMan LLC: los embeddings se almacenan en un indice vectorial y se recuperan los perfiles relevantes como contexto para un LLM generador.
- Deduplicacion y agrupacion de requisitos de clientes: agrupar descripciones de cargas de trabajo semanticamente equivalentes para construir un catalogo limpio de casos.
- Recomendacion de contenido tecnico en un portal de partners: sugerir articulos sobre Radeon PRO, Ryzen AI o Kubernetes privado en funcion de la lectura previa del usuario.
- Pipeline de evaluacion de calidad de documentacion: medir la cercania entre consultas de clientes reales y los perfiles existentes para detectar huecos en el catalogo de arquitecturas.

## Benchmarks y rendimiento

Resultados medidos sobre 56 consultas de test retenidas, rankeadas contra los 28 perfiles de arquitectura por similitud coseno (`eval_results.json`):

| Metrica | Base `all-MiniLM-L6-v2` | `rocm-deployment-embed-v1` | Delta |
|---|---|---|---|
| Recall@1 | 0,8393 | 0,9643 | +0,1250 |
| Recall@3 | 0,9464 | 0,9821 | +0,0357 |
| Recall@5 | 0,9464 | 0,9821 | +0,0357 |
| MRR@5 | 0,8869 | 0,9732 | +0,0863 |

No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; con 22,7 M de parametros el modelo ocupa aproximadamente 90 MB en precision de 32 bits y en torno a 45 MB en FP16 (estimacion de calculo a partir del tamano de pesos, no publicada por el autor).
- GPU recomendadas: ninguna imprescindible; puede ejecutarse en cualquier GPU AMD con ROCm (incluidas Instinct MI300X/MI325X/MI355X y Radeon PRO) o NVIDIA.
- Cabe en GPU de consumo: si, en cualquier GPU consumer actual e incluso en CPU; el repo completo pesa 0,1 GB.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference`, endpoints compatibles y servidores de embeddings integrados en pipelines de busqueda vectorial.
- Latencia y throughput: el autor indica ejecucion en CPU en milisegundos por consulta; no se publican cifras de throughput ni latencia p95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Recall@1 en este dominio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rocm-deployment-embed-v1` | ~22,7 M | No disponible | 0,9643 | Apache-2.0 | Hugging Face (51 descargas) |
| `sentence-transformers/all-MiniLM-L6-v2` | ~22,7 M | No disponible | 0,8393 | Apache-2.0 | Hugging Face, ampliamente usado |
| Modelos de embeddings generalistas (p. ej. familia MiniLM) | variable | variable | no disponible en esta ficha | variable | Hugging Face |

La ventaja del modelo afinado frente a su base es exclusivamente de dominio: mejora de 0,1250 en Recall@1 y 0,0863 en MRR@5 sobre el corpus de 28 perfiles. Para recuperacion generalista fuera de ROCm y despliegue local, el modelo base o modelos de embeddings generalistas pueden ser igual de validos; no hay datos comparativos publicados frente a otros modelos en esta informacion.

## Limitaciones y advertencias

- Sesgos: el corpus de entrenamiento es muy reducido (28 perfiles y 280 consultas generadas por el autor), lo que limita la cobertura a las arquitecturas ya documentadas; cualquier perfil de despliegue fuera de esos 28 puede recuperarse mal.
- Riesgo de alucinacion: al ser un encoder de embeddings no genera texto, pero un indice construido con este modelo puede devolver perfiles poco adecuados si la consulta cae fuera de su distribucion de entrenamiento.
- Idioma: solo soporta ingles (`en`); las consultas o documentos en castellano u otros idiomas no estan cubiertos de forma fiable.
- Contexto: no se publica la longitud maxima de secuencia; el modelo base MiniLM-L6 esta tipicamente limitado a secuencias cortas, por lo que textos largos pueden truncarse.
- Licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- Caveats para produccion: las cifras de evaluacion provienen de test retenidas sobre el mismo dominio y pueden sobreestimar el rendimiento en consultas reales de clientes; el numero de descargas (51) y likes (1) indica una validacion comunitaria escasa; no se documenta la composicion del dataset ni la procedencia de las consultas, por lo que conviene validar en un conjunto propio antes de desplegar en un buscador critico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nerdmanai/rocm-deployment-embed-v1
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Sitio del autor: https://nerdmanai.com
- Perfil de LinkedIn del autor: https://www.linkedin.com/in/anthony-horton-024689457/
- Contacto: mailto:hello@nerdmanai.com
- Demo relacionada: https://huggingface.co/spaces/NerdManLLC/rocm-local-ai-sizing-lab
- Archivos de evaluacion citados en el repo: `eval_results.json`
- Corpus y datos citados en el repo: `data/corpus.jsonl`
