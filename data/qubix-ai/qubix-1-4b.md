# qubix-ai/Qubix-1.4B

## Resumen

Qubix 1.4B es un proyecto de modelo de lenguaje conversacional publicado por qubix-ai en Hugging Face bajo el identificador `qubix-ai/Qubix-1.4B`. Segun los metadatos del Hub, el modelo declara como base a `Qwen/Qwen3.5-0.8B` y cuenta con 1.881.825.088 parametros en sus pesos completos, lo que situa el tamano efectivo en torno a 1,4B-1,9B segun como se cuente. El repositorio ocupa 0,8 GB y esta orientado a inferencia local mediante llama.cpp.

El punto importante ahora mismo es que el repositorio **no contiene los pesos GGUF**: la model card indica explicitamente que solo incluye el runner (`run.py`), los ficheros de configuracion y `requirements.txt`, y que los pesos deben subirse aparte con el nombre exacto `Qubix1.4b.gguf`. Es decir, el modelo no es descargable ni ejecutable tal cual en el momento de redactar esta ficha, lo que explica los 0 descargas y 0 likes registrados.

El interes de la ficha es, por tanto, documentar un proyecto en estado inicial (creado el 2026-12-24 y actualizado minutos despues) cuya propuesta es un asistente conversacional ligero, cuantizado en GGUF con imatrix, ejecutable en CPU o GPU de consumo via `llama-cpp-python`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (herencia declarada de un modelo base tipo transformer, sin detalle en la model card) |
| Parametros totales | 1.881.825.088 (metadatos del Hub) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | 4096 tokens en el runner de ejemplo (`run.py`); contexto nativo del modelo no disponible |
| Tipos de cuantizacion | GGUF (se menciona el uso de imatrix en los tags; niveles concretos no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | other (licencia personalizada no detallada en la informacion disponible) |
| Formato de pesos | GGUF (`Qubix1.4b.gguf`); los pesos no estan presentes en el repositorio |
| Modelo base declarado | Qwen/Qwen3.5-0.8B |
| Runtime | llama.cpp via `llama-cpp-python` |
| Tarea | text-generation / conversacional |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Los metadatos del Hub apuntan a `Qwen/Qwen3.5-0.8B` como modelo base, lo que sugiere un ajuste fino o derivacion a partir de ese checkpoint, pero la model card no describe el proceso de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica propia (decodificacion especulativa, atencion lineal, atencion hibrida, etc.).

Lo unico verificable en la parte de ejecucion es que el proyecto se distribuye como GGUF con soporte de `llama-cpp-python`, con offload automatico de capas a GPU por defecto y posibilidad de forzar inferencia solo en CPU fijando la variable `GPU_LAYERS` a `0`. El tag `imatrix` indica que las cuantizaciones se generaron con matrices de importancia, una tecnica habitual para reducir perdida de calidad en cuantizaciones de baja precision, aunque no se indican los niveles (Q4_K_M, Q5_K_M, etc.) publicados.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la orientacion declarada del proyecto ("conversational language model").
- Ejecucion local mediante llama.cpp y `llama-cpp-python`, con ventana de ejemplo de 4096 tokens.
- Inferencia en CPU o con offload parcial/total a GPU configurable.
- Carga mediante el runner propio `run.py` incluido en el repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los idiomas soportados no se especifican.
- Modo de razonamiento explicito, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos sin GPU dedicada: el modelo, en formato GGUF y con `GPU_LAYERS=0`, puede ejecutarse integramente en CPU con una ventana de 4096 tokens, lo que encaja en portatiles y estaciones de trabajo modestas para chat de proposito general.
- Prototipado de interfaces de chat: el runner `run.py` incluido permite levantar una demo conversacional sin infraestructura adicional, util para validar prompts y flujos antes de invertir en despliegue.
- Experimentacion con cuantizacion imatrix: al distribuirse como GGUF generado con matrices de importancia, sirve como caso de estudio para medir degradacion de calidad por nivel de cuantizacion en modelos de ~1,9B parametros.
- Integracion en aplicaciones de escritorio con `llama-cpp-python`: el empaquetado GGUF y la dependencia Python permiten incrustar generacion de texto en herramientas locales (editores, asistentes de documentacion) sin depender de API externas.
- Evaluacion comparativa frente al modelo base Qwen/Qwen3.5-0.8B: permite analizar si el ajuste conversacional aporta mejoras en tareas de dialogo respecto al checkpoint original, siempre que los pesos lleguen a publicarse.
- Docencia y formacion en despliegue de LLM: el repositorio, con `requirements.txt`, `run.py` y una ventana de contexto explicita, es un ejemplo minimo de como empaquetar e invocar un modelo local via llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un GGUF de ~1,9B parametros, las cuantizaciones de 4 bits suelen ocupar en torno a 1,0-1,3 GB de pesos y las de 8 bits en torno a 2,0-2,3 GB, a lo que hay que sumar la KV cache para 4096 tokens de contexto.
- GPU recomendadas: no disponibles en la model card. El runner soporta offload automatico de capas a GPU ("offload-all where supported"), por lo que funciona con cualquier GPU compatible con llama.cpp.
- GPU de consumo: por tamano, el modelo cabe previsiblemente en GPUs consumer con 4 GB o mas de VRAM en cuantizacion de 4 bits, aunque no hay mediciones publicadas que lo confirmen.
- CPU: ejecutable en modo solo CPU con `GPU_LAYERS=0`.
- Opciones de despliegue: llama.cpp via `llama-cpp-python` (soporte oficial del proyecto). Otros entornos como Ollama, vLLM o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qubix-1.4B | 1.881.825.088 (metadatos Hub) | 4096 en el runner | GGUF | other | Pesos GGUF no presentes en el repositorio |
| Qwen/Qwen3.5-0.8B (base declarado) | No disponible | No disponible | No disponible | No disponible | Checkpoint base referenciado por el autor |
| Alternativas de ~1-2B cuantizadas con llama.cpp | No disponible | No disponible | GGUF | Variable | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base declarado y al propio Qubix, ya que la informacion proporcionada no incluye referencias a otros modelos de la misma categoria ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- **Los pesos no estan publicados**: el repositorio solo contiene el runner y los ficheros de configuracion; sin `Qubix1.4b.gguf` en la raiz, el proyecto no es ejecutable.
- Licencia `other`: no se detallan los terminos, por lo que no se puede confirmar si el uso comercial esta permitido. Conviene revisar el texto de licencia del repositorio antes de cualquier uso en produccion.
- Idiomas soportados no declarados: no hay garantia de cobertura multilingue ni de calidad en castellano.
- Contexto limitado a 4096 tokens en la configuracion de ejemplo: insuficiente para tareas que requieran ventanas largas (analisis de documentos extensos, RAG con muchos fragmentos).
- Proyecto muy reciente (creado y actualizado el mismo dia) con 0 descargas y 0 likes: sin validacion de la comunidad y sin resultados de benchmarks.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; no se han publicado evaluaciones de factualidad.
- Arquitectura y proceso de entrenamiento no documentados: dificulta evaluar reproducibilidad, sesgos y comportamiento fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/qubix-ai/Qubix-1.4B
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio oficial de llama.cpp: https://github.com/ggerganov/llama.cpp
- Bindings de Python para llama.cpp: https://github.com/abetlen/llama-cpp-python
