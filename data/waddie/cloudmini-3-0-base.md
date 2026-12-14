# waddie/cloudmini-3.0-base

## Resumen

cloudmini-3.0-base es una variante "decensored" (abliterated) del modelo multimodal google/gemma-4-E4B-it, publicada por el usuario waddie en Hugging Face. El autor ha aplicado la herramienta Heretic v2.2.0.dev0 para eliminar total o parcialmente los comportamientos de rechazo del modelo original, reduciendo las negativas de 100/100 a 13/100 en la evaluacion del propio autor, con una divergencia KL de 0.0748 respecto al modelo base.

El modelo hereda la arquitectura de Gemma 4 E4B: un transformer denso con 4.5B parametros efectivos (8B contando embeddings), 42 capas, ventana de atencion deslizante de 512 tokens, contexto de 128K tokens y un vocabulario de 262K entradas. Incorpora codificadores de vision (~150M) y audio (~300M), por lo que acepta entradas de texto, imagen y audio, y genera texto. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los terminos especificos de Gemma 4 de Google.

Es relevante para desarrolladores e investigadores que necesiten un modelo multimodal pequeno, desplegable en hardware de consumo, sin las restricciones de rechazo del modelo original, y con un proceso de ablacion reproducible documentado en el repositorio. El modelo tiene un uso muy limitado (78 descargas, 0 likes) y no cuenta con validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4 E4B) con atencion hibrida (sliding window local + atencion global), PLE (Per-Layer Embeddings) y p-RoPE en capas globales |
| Parametros totales | 4.5B efectivos (8B con embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible en la ficha del modelo derivado; el modelo base Gemma 4 declara soporte para mas de 140 idiomas |
| Licencia | Apache 2.0 (con enlace a la licencia especifica de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer denso de 42 capas con 4.5B parametros efectivos. Emplea un mecanismo de atencion hibrida que intercala atencion local de ventana deslizante (512 tokens) con atencion global, garantizando que la capa final sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. Los modelos E incorporan Per-Layer Embeddings (PLE): cada capa decodificadora dispone de su propia tabla de embeddings por token, lo que eleva el recuento total a 8B pero mantiene el coste de computo en 4.5B efectivos. Incluye un codificador de vision de ~150M parametros y uno de audio de ~300M.

Sobre el entrenamiento original de Gemma 4 no se proporcionan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La modificacion de waddie consiste en una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) aplicada con Heretic v2.2.0.dev0 sobre las capas 4 a 40, con los parametros: preserve_good_behavior_weight 0.9350, steer_bad_behavior_weight 0.0004, overcorrect_relative_weight 0.1800 y neighbor_count 15. El proceso es reproducible y el repositorio incluye un directorio `reproduce` con instrucciones. Los datasets de referencia para la ablacion son mlabonne/harmful_behaviors y mlabonne/harmless_alpaca.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think), heredados de Gemma 4.
- Comprension de imagenes con soporte de relacion de aspecto y resolucion variables.
- Comprension de audio (nativa en los modelos E2B, E4B y 12B de la familia).
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma.
- Soporte nativo de function calling para flujos de agentes.
- Soporte nativo del rol `system` en las conversaciones.
- Capacidades multilingues heredadas del modelo base (mas de 140 idiomas declarados por Google).
- Comportamiento sin rechazos en la mayoria de peticiones (13/100 negativas segun la evaluacion del autor), lo que permite respuestas a peticiones que el modelo original rechazaria.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio reproducible de ablacion de comportamientos de rechazo, con parametros ARA documentados y divergencia KL medida frente al original.
- Evaluacion de robustez de filtros: permite comprobar si los sistemas de moderacion de una aplicacion detectan contenido que un modelo abliterated si genera, util para disenar capas de seguridad externas.
- Procesamiento multimodal de documentos: al aceptar texto e imagen, puede extraer informacion de capturas, formularios escaneados o diagramas en un pipeline local sin depender de APIs externas.
- Transcripcion y analisis de audio: el codificador de audio de ~300M parametros permite resumir reuniones o clasificar segmentos de audio en aplicaciones de escritorio.
- Asistente local en hardware de consumo: con 4.5B parametros efectivos y contexto de 128K, es viable en portatiles con GPU de gama media para tareas de redaccion, resumen y Q&A sobre documentos largos.
- Generacion de codigo en entornos controlados: el soporte de function calling y el contexto de 128K permiten integrarlo en flujos de agentes que consultan repositorios o APIs, siempre con revision humana por la falta de validacion del modelo.
- Prototipado de agentes multi-paso: el soporte nativo del rol `system` y de tool calling facilita construir agentes que planifican y ejecutan acciones en local.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion del propio autor frente al modelo original:

| Metrica | cloudmini-3.0-base | google/gemma-4-E4B-it |
|---|---|---|
| Rechazos (refusals) | 13/100 | 100/100 |
| Divergencia KL | 0.0748 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni para este modelo ni comparados con el base.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): aproximadamente 16 GB solo para los pesos (8B parametros con embeddings), mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para contexto largo.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas en el repositorio; habria que generarlas a partir de los safetensors. En 8 bits los pesos ocuparian ~8 GB y en 4 bits ~4 GB, estimaciones teoricas no verificadas por el autor.
- GPU recomendadas: A100 40/80 GB, H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizacion, o en bf16 en 24 GB con contexto reducido.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servicio, llama.cpp/Ollama solo si se generan pesos GGUF (no disponibles). El tag `endpoints_compatible` sugiere compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| cloudmini-3.0-base | 4.5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Abliterated, sin benchmarks publicos, 78 descargas |
| google/gemma-4-E4B-it | 4.5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Modelo original con rechazos en 100/100 peticiones de la evaluacion del autor |
| Gemma 4 12B Unified | 11.95B | 256K | Texto, imagen, audio | Apache 2.0 | Mayor capacidad y contexto, requiere mas VRAM |
| Gemma 4 31B Dense | 30.7B | 256K | Texto, imagen | Apache 2.0 | Solo vision, orientado a estaciones de trabajo y servidores |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a alternativas abliterated de otros autores.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o inseguro; no debe exponerse directamente a usuarios finales sin una capa de moderacion externa.
- La ablacion introduce una divergencia KL de 0.0748 respecto al original, lo que puede degradar sutilmente la coherencia o el conocimiento factual en algunas areas; no hay evaluaciones independientes que lo cuantifiquen.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; al ser un modelo de 4.5B efectivos, la tasa de alucinacion es probablemente superior a la de modelos mayores.
- Idiomas: la ficha del modelo derivado no declara idiomas; el soporte multilingue depende del base y no esta verificado tras la ablacion.
- Licencia: se declara Apache 2.0, pero el enlace apunta a la licencia especifica de Gemma 4 de Google, que puede imponer restricciones adicionales de uso comercial; conviene revisarla antes de desplegar en produccion.
- El modelo tiene un uso marginal (78 descargas, 0 likes) y ninguna validacion de la comunidad; no hay garantias de calidad ni mantenimiento.
- El recuento de parametros del repositorio no esta verificado y el tamano del repo (25.9 GB) no debe usarse para inferir requisitos de VRAM.
- No se ofrecen pesos cuantizados, lo que limita el despliegue en hardware modesto sin trabajo adicional de conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/waddie/cloudmini-3.0-base
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Heretic: https://heretic-project.org
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
