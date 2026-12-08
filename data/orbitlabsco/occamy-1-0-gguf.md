# OrbitLabsCo/occamy-1.0-GGUF

## Resumen

Occamy-1.0 es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por Accio-Lab, distribuido en este repositorio en formato GGUF cuantizado por OrbitLabsCo. El modelo base cuenta con 34.660.610.688 parámetros totales (unos 34,7 mil millones) y sigue la arquitectura Qwen3.5 MoE, lo que lo sitúa en la familia de modelos con atención y capas MoE heredadas del linaje Qwen. Está diseñado para tareas conversacionales, uso de herramientas (tool-use) y procesamiento de imagen y texto (image-text-to-text).

La relevancia de este repositorio concreto reside en que ofrece 17 cuantizaciones GGUF listas para llama.cpp, con un proyector de visión opcional, lo que permite desplegar el modelo en hardware de consumo con distintos equilibrios entre tamaño y precisión. El rango va desde IQ2_M (10,86 GiB) hasta Q8_0 (34,37 GiB), pasando por las recetas K-quant e I-quant habituales. Además, se publican perfiles APEX GGUF separados con asignaciones mixtas de precisión para las capas MoE.

El modelo está publicado bajo licencia Apache 2.0, admite inglés y chino, y está pensado para flujos de trabajo con function calling y razonamiento multi-paso. Su disponibilidad en GGUF lo hace accesible tanto a investigadores que necesitan evaluar el modelo en local como a desarrolladores que quieren integrarlo en pipelines con llama-server y una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.5 MoE, tag `qwen3_5_moe`) |
| Parametros totales | 34.660.610.688 (34,7 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | IQ2_M, Q2_K, IQ3_XS, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_0, Q5_K_M, Q6_K, Q8_0 (17 en total) + perfiles APEX GGUF separados |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión F16 opcional (`mmproj-occamy-1.0-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo base Accio-Lab/occamy-1.0 emplea una arquitectura Mixture of Experts etiquetada como `qwen3_5_moe`, es decir, sigue el diseño de las variantes MoE de la familia Qwen3.5. Esto implica capas de atención transformer combinadas con capas de expertos dispersos, donde solo un subconjunto de parámetros se activa por token. El número exacto de expertos, el número de expertos activos por token y la dimensión oculta no están disponibles en la información proporcionada.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación. La model card no detalla innovaciones técnicas específicas más allá de la propia arquitectura MoE y el soporte multimodal mediante el proyector de visión. Las cuantizaciones publicadas en este repositorio se generaron con recetas estándar (Q3_K_S, Q5_K_S, Q3_K_L, Q4_0 y Q5_0 como conversiones directas de BF16 sin importance matrix) y con matrices de calibración de importancia para las diez adiciones anteriores; Q4_K_M y Q8_0 conservan sus recetas históricas.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y respuesta a instrucciones, con soporte de modo conversacional.
- Uso de herramientas (tool-use / function calling), indicado explícitamente en los tags del modelo.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el proyector de visión opcional; el uso solo de texto no requiere el proyector.
- Integración con llama.cpp y llama-server, con API compatible con OpenAI (`/v1/chat/completions`).
- Soporte de plantillas Jinja (`--jinja`) para formateo de prompts.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- No se documentan capacidades de audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno mediante llama-server con una ventana configurable (el ejemplo usa 8192 tokens), adecuado para prototipos y despliegues en hardware propio sin depender de APIs externas.
- Automatización con function calling: gracias al soporte de tool-use, puede integrarse en agentes que invocan APIs, consultan bases de datos o ejecutan acciones estructuradas, usando la API compatible con OpenAI para conectar con frameworks de agentes existentes.
- Análisis de documentos con imágenes: con el proyector de visión F16, puede procesar capturas, diagramas o formularios combinados con texto, útil para extracción de información en flujos de digitalización.
- Generación de código en local: el modelo responde a peticiones de código (el quickstart incluye un ejemplo de función Python) y puede integrarse en entornos de desarrollo sin conexión a la nube.
- Evaluación e investigación de modelos MoE: al ofrecer 17 cuantizaciones y perfiles APEX con asignaciones mixtas de precisión, permite estudiar el impacto de la cuantización en calidad y rendimiento en un mismo modelo.
- Despliegue en hardware de consumo: las cuantizaciones de menor tamaño (IQ2_M a Q4_K_M) permiten ejecutar el modelo en GPUs consumer con memoria limitada, habilitando asistentes y agentes en estaciones de trabajo locales.
- Procesamiento bilingüe inglés-chino: útil para equipos que necesitan un modelo que cubra ambos idiomas en tareas de traducción, resumen o atención al cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que se realizaron mediciones de benchmark con un protocolo de tokenizer distinto (metadata `qwen35` frente a la nativa `qwen2`) y que la adición Q3_K_S/Q5_K_S se evaluó con metadata nativa `qwen2` y entrada NFC, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): desde ~10,9 GiB (IQ2_M) hasta ~34,4 GiB (Q8_0); el proyector de visión añade ~0,84 GiB.
- La memoria real necesaria es mayor que el tamaño del archivo: la KV cache, el contexto, la concurrencia y las imágenes requieren memoria adicional, según advierte la model card.
- GPU recomendadas: no se especifican modelos concretos; la validación CUDA registrada usó una revisión concreta de llama.cpp (`972d2313bc0bf0a45f634f77d95c9fb03aeab12c`).
- Cabe en GPU de consumo con cuantizaciones bajas (IQ2_M, Q2_K, IQ3_XS, Q3_K_S), dependiendo de la VRAM disponible; las cuantizaciones Q6_K y Q8_0 requieren GPUs de mayor capacidad.
- Opciones de despliegue: llama.cpp / llama-server (validado en CUDA), con soporte de `-ngl`, `-fa on`, `--jinja` y `--mmproj` para visión. No se documentan otros motores (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles. La model card indica que la ejecución solo en CPU y en Apple Silicon no se probó en la validación registrada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el modelo pertenece a la categoría de MoE de ~35 mil millones de parámetros con soporte multimodal y tool-use, comparable en tamaño a otras variantes MoE de la familia Qwen3.5, pero no se dispone de sus parámetros activos, contexto ni resultados para contrastar.

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Occamy-1.0 (este) | 34,7 mil millones | no disponible | Apache 2.0 | GGUF |
| Alternativas Qwen3.5 MoE | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad factual.
- No se dispone de información sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- La longitud de contexto no está especificada; el ejemplo de arranque usa 8192 tokens, pero no debe asumirse como máximo.
- El uso comercial está permitido por la licencia Apache 2.0, pero deben respetarse las condiciones de la licencia del modelo base.
- La ejecución solo en CPU y en Apple Silicon no fue validada en la prueba registrada; el soporte puede variar.
- Es necesario normalizar el contenido del prompt a NFC antes de enviarlo, según la nota de compatibilidad del tokenizer.
- Las etiquetas de cuantización describen precisión mixta, no bits uniformes por tensor; el rendimiento puede variar entre recetas.
- El proyector de visión es opcional y debe descargarse por separado para entrada de imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrbitLabsCo/occamy-1.0-GGUF
- Modelo base: https://huggingface.co/Accio-Lab/occamy-1.0
- Colección de modelos: https://huggingface.co/collections/Accio-Lab/occamy-10-6ac00729659e8a86ec11e216
- Explorador de checkpoints: https://huggingface.co/spaces/Accio-Lab/Occamy-Explorer
- Página del proyecto: https://accio-lab.github.io/occamy/
- Paper: https://arxiv.org/abs/2609.11977
- Perfiles APEX GGUF: https://huggingface.co/Accio-Lab/occamy-1.0-APEX-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
