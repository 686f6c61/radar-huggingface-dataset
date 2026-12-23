# rikicecchi/ragdoll

## Resumen

RAGdoll es un ajuste fino de Qwen3.5-9B publicado por rikicecchi, orientado a un caso de uso muy concreto: consultar un grafo de conocimiento local, citar los hechos utilizados y declarar explicitamente cuando no hay evidencia suficiente. El modelo no se presenta como un asistente generalista, sino como el componente de lenguaje de un sistema RAG estructurado denominado RAGdoll engine, que aporta el grafo y el planificador de consultas.

El artefacto publicado es un GGUF cuantizado en Q4_K_M de 5,68 GB, generado con llama.cpp, con 8.953.803.264 parametros de pesos completos segun los metadatos del Hub. La ficha del modelo reporta una evaluacion propia sobre un split retenido v3 de 200 registros (193 trazas de consulta), con metricas de correccion de respuesta, correccion de rechazo y precision/recall de citas.

Su relevancia actual es metodologica: el autor documenta el entrenamiento completo (QLoRA NF4 de rango 16, 2.050 pasos de optimizador, unas 36 horas en una AMD Radeon RX 7600 XT con ROCm), la procedencia de los datos y una puerta de regresion frente a diez modelos anteriores, algo poco habitual en ajustes finos pequenos. Es un ejemplo de fine-tuning de bajo coste con evaluacion reproducible y control de "ignorancia del LLM" (que el modelo no responda de memoria en lugar de consultar el grafo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B; detalles de capas y atencion no disponibles) |
| Parametros totales | 8.953.803.264 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 5,68 GB); el autor menciona tambien una variante 3x en el historial del repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (el repositorio incluye la licencia upstream de Qwen) |
| Formato de pesos | GGUF (libreria llama.cpp); safetensors no disponibles en el repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B en el commit `c202236235762e1c871ad0ccb60c8ee5ba337b9a` y se ajusta mediante un adaptador QLoRA NF4 de rango 16 entrenado durante 2.050 pasos de optimizador (aproximadamente 36 horas en una unica AMD Radeon RX 7600 XT con ROCm). Se fusiona el adaptador del paso 1.950, que tenia la menor perdida de validacion, y el resultado se cuantiza con llama.cpp en el commit `62e9a6c` sin importance matrix. No se documentan innovaciones arquitectonicas propias: la arquitectura es la del modelo base.

El dataset de entrenamiento es `agentic-long` (identificador `66c83bdbf95d8f27`), con 7.993 registros de entrenamiento y 1.366 de validacion, renderizados en 46.712 pasos de entrenamiento. Las fuentes incluyen mundos ficticios de RAGdoll (Apache 2.0), MuSiQue (CC BY 4.0), articulos de Wikipedia enlazados (CC BY-SA) y KQA Pro (CC BY-SA 4.0, derivado de Wikidata). Los ejemplos se convierten a trazas de consulta sobre grafo y variantes de respuesta; las preguntas y respuestas paso a paso se generaron con el modelo de referencia (Qwen3.5-9B Q4_K_M) y se aceptaron solo tras comprobaciones por codigo, mientras que los hechos, cadenas y consultas los selecciono codigo. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional orientada a consulta de grafos de conocimiento.
- Planificacion de consultas sobre el grafo mediante el planificador del RAGdoll engine.
- Citacion de los hechos utilizados, con metricas de precision y recall de citas reportadas.
- Rechazo explicito cuando falta evidencia (comportamiento de abstención medido en la evaluacion).
- Comportamiento "sin memoria": en el split retenido de su propio lote sintetico, con entidades no vistas en entrenamiento, el modelo rechazo las 200 preguntas formuladas sin contexto y no sustituyo valores del grafo por valores recordados cuando habia contexto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el dataset se llama `agentic-long` y las trazas son paso a paso, pero no se detalla un protocolo de agente estandar.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito: no disponible (la model card no menciona etiquetas think).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Consulta de bases de conocimiento internas: el modelo traduce preguntas de usuario a consultas sobre el grafo del RAGdoll engine y devuelve respuestas acompanadas de las citas de los hechos empleados, lo que permite auditar el origen de cada afirmacion en entornos corporativos.
- Sistemas RAG con control de abstención: en dominios donde una respuesta inventada es costosa (normativa interna, documentacion tecnica, historiales), el modelo reporta falta de evidencia en lugar de completar con conocimiento parametrico, comportamiento medido en la evaluacion del autor.
- Asistentes sobre datos estructurados derivados de Wikidata/KQA Pro: el entrenamiento incluye KQA Pro, por lo que el modelo esta adaptado a preguntas multi-salto sobre entidades y relaciones.
- Verificacion de respuestas con trazabilidad: la metrica de precision de citas (96,07% en el split v3) lo hace util en flujos donde cada respuesta debe ir acompanada de la referencia exacta del hecho.
- Integracion en pipelines locales sin GPU de datacenter: al distribuirse como GGUF Q4_K_M de 5,68 GB, puede ejecutarse con llama.cpp en equipos modestos, lo que encaja en despliegues on-premise con requisitos de privacidad.
- Evaluacion de calidad de grafos: al consultar el grafo y citar hechos, puede emplearse para detectar relaciones ausentes o inconsistentes en la base de conocimiento a partir de los rechazos y citas fallidas.
- Prototipado de agentes de consulta multi-paso: las trazas de entrenamiento son cadenas de consulta, lo que facilita construir flujos de pregunta descompuesta sobre el grafo.

## Benchmarks y rendimiento

Evaluacion del autor sobre el split retenido v3 (200 registros, 193 trazas de consulta):

| Modelo en el split v3 | Correccion con contexto oro | Correccion planificada | Correccion de rechazo planificada | Precision de citas planificada | Recall de citas planificado |
|---|---:|---:|---:|---:|---:|
| Control con cuantizacion equivalente | 59,69% | 44,02% | 52,33% | 97,34% | 41,12% |
| GGUF de referencia | 61,78% | 47,83% | 53,37% | 91,41% | 51,54% |
| Fine-tune triple (release anterior) | 85,86% | 72,83% | 96,37% | 93,90% | 88,86% |
| Sexto fine-tune sintetico | 83,77% | 77,17% | 97,41% | 95,47% | 90,99% |
| Fine-tune de 36 horas (esta release) | 86,91% | 80,43% | 97,41% | 96,07% | 92,30% |

El autor indica que esta release pasa la puerta de regresion (ninguna metrica con puerta empeora mas de 2 puntos) frente a los diez modelos anteriores, incluido el control con cuantizacion equivalente (precision de citas planificada -1,3 puntos) y el modelo triple; es el primer fine-tune de RAGdoll que lo consigue. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 5,68 GB, por lo que se necesita del orden de 6-7 GB de VRAM para cargarlo completo en GPU, mas el espacio de la ventana de contexto (no disponible).
- GPU recomendadas: no hay recomendaciones del autor; por tamano, encaja en GPU de consumo con 8 GB o mas y en GPU profesionales (A100, H100) sin problema.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en cuantizacion Q4_K_M; el propio entrenamiento se hizo en una AMD Radeon RX 7600 XT (16 GB) con ROCm, aunque el entrenamiento no equivale a los requisitos de inferencia.
- Opciones de despliegue: llama.cpp (libreria declarada), cualquier runtime compatible con GGUF (Ollama, servidores compatibles con la API de endpoints, segun el tag `endpoints_compatible`). vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAGdoll (Qwen3.5-9B fine-tune) | 8,95 mil millones | no disponible | 86,91% correccion con contexto oro; 80,43% planificada (split v3 propio) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base) | 9B (aproximado, no confirmado en la informacion) | no disponible | 61,78% correccion con contexto oro como GGUF de referencia en la evaluacion del autor | licencia upstream de Qwen incluida en el repo | Hugging Face |
| Fine-tune triple de RAGdoll (release anterior) | 8,95 mil millones | no disponible | 85,86% / 72,83% en el mismo split | Apache 2.0 | historial del repo, revision `81c864310a7a933d7ac40b1b41117b64743fa515` |

La comparacion con modelos de la misma categoria (RAG sobre grafos) no esta disponible en la informacion proporcionada; las cifras de la tabla son del propio autor y no son comparables con benchmarks publicos de terceros.

## Limitaciones y advertencias

- El modelo esta especializado en consulta de grafos con el RAGdoll engine; fuera de ese flujo su comportamiento general no esta evaluado.
- Las metricas publicadas provienen de un split propio de 200 registros generados en parte de forma sintetica; no hay evaluacion independiente ni benchmarks estandar.
- Riesgo de alucinacion: el autor reporta que el modelo no sustituye valores del grafo por valores recordados en su split, pero no hay datos sobre otros dominios ni sobre contextos largos.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento en castellano.
- Longitud de contexto no disponible, lo que impide planificar usos con documentos extensos.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datos de entrenamiento tienen terminos separados (MuSiQue CC BY 4.0, Wikipedia CC BY-SA, KQA Pro CC BY-SA 4.0), lo que conviene revisar antes de uso comercial.
- El autor advierte de que el archivo reemplaza al fine-tune triple, que solo permanece en el historial del repositorio.
- El modelo se entreno en una unica GPU de consumo durante 36 horas; no hay informacion sobre estabilidad en produccion ni sobre sesgos.
- Advertencia de seguridad: las respuestas dependen del grafo subyacente; un grafo incorrecto produce respuestas incorrectas con citas precisas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rikicecchi/ragdoll
- Modelo base Qwen3.5-9B (commit referenciado): https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Repositorio del RAGdoll engine: https://github.com/cekkr/ragdoll
- Instrucciones de uso del modelo ajustado: https://github.com/cekkr/ragdoll#use-the-fine-tuned-model
- Informe del run de 36 horas: https://github.com/cekkr/ragdoll/blob/main/docs/FINETUNE.md#36-hour-run-from-the-base-model-2026-12-20
- Data card v3: https://github.com/cekkr/ragdoll/tree/main/datasets/agentic-1k-v3
- MuSiQue: https://github.com/StonyBrookNLP/musique
- KQA Pro: https://github.com/shijx12/KQAPro_Baselines
- Wikipedia (licencia): https://en.wikipedia.org/wiki/Wikipedia:Copyrights
