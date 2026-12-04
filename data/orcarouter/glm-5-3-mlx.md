# orcarouter/GLM-5.3-MLX

## Resumen

GLM-5.3-MLX es una compilación cuantizada en formato MLX del modelo `zai-org/GLM-5.3` de Z.AI, publicada por orcarouter. Se trata de un modelo de lenguaje de arquitectura MoE (mezcla de expertos) con 753B parámetros totales y aproximadamente 39B activos por token, construido sobre la arquitectura propietaria `glm_moe_dsa`, que combina atención multi-cabeza latente (MLA) con atención dispersa de estilo DeepSeek provista de un indexador compartido. Su ventana de contexto alcanza el millón de tokens, lo que lo orienta a tareas de ingeniería agéntica de largo horizonte y generación de código de frontera.

La aportación principal de esta ficha no es el modelo base, sino el trabajo de cuantización: cuatro precisiones (2, 3, 4 y 6 bits) generadas con OrcaSAQ, un método de cuantización sensible a la sensibilidad de cada tensor que asigna más bits a las capas críticas (expertos compartidos +2 bits, `down_proj` +1 bit) mientras mantiene la atención en 8 bits y el indexador DSA en BF16. El objetivo es hacer viable la inferencia en Apple Silicon y en el backend CUDA de MLX, donde el modelo original en FP8 no cabría en la mayoría de equipos.

El interés actual radica en que permite ejecutar un modelo de escala frontera en hardware de estación de trabajo con memoria unificada, a cambio de requisitos de RAM muy elevados (desde ~390 GB en la variante de 3 bits hasta ~700 GB en la de 6 bits) y de una licencia restrictiva propia de Z.AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `glm_moe_dsa`: transformer MoE con MLA y atención dispersa (DSA) con indexador compartido |
| Parametros totales | 753B (803.774.997.504 según safetensors del repo) |
| Parametros activos | ~39B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MLX 2, 3, 4 y 6 bits (OrcaSAQ, group size 64); atención a 8 bits e indexador DSA en BF16 en todas las variantes |
| Idiomas soportados | en, zh |
| Licencia | `glm-5.3` (licencia propia de Z.AI, etiquetada como `other`) |
| Formato de pesos | safetensors en formato MLX (subcarpetas `2-bit/`, `3-bit/`, `4-bit/`, `6-bit/`; el 4-bit está replicado en la raíz del repo) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `glm_moe_dsa`, una variante de transformer con mezcla de expertos que incorpora atención multi-cabeza latente (MLA) para comprimir el estado de clave-valor y, sobre todo, atención dispersa con un indexador compartido (DSA, al estilo de DeepSeek). Este indexador selecciona qué tokens atender, lo que reduce el coste computacional y de memoria en contextos de hasta un millón de tokens, algo imprescindible para un modelo de 753B parámetros con decenas de miles de millones activos.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del corpus ni si hubo fases de RLHF o DPO; estos datos corresponden a la model card del modelo original de Z.AI y no se reproducen en esta compilación. La innovación técnica documentada aquí es la cuantización OrcaSAQ: sin calibración, consciente de la arquitectura, asigna precisión diferencial por tensor (expertos compartidos con +2 bits, `down_proj` con +1 bit, atención fija a 8 bits, indexador DSA en BF16), de modo que las partes más sensibles del grafo conservan precisión mientras los expertos rutados se comprimen agresivamente.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con soporte de modo de pensamiento (etiquetas think) según los tags del modelo.
- Generación y revisión de código, con orientación explícita a ingeniería de software de frontera.
- Razonamiento agéntico de largo horizonte sobre contextos de hasta 1M tokens.
- Capacidad declarada de *tool calling* / *function calling* (etiqueta `agentic` y uso previsto en pipelines de agentes).
- Soporte multilingüe limitado a inglés y chino.
- Integración con el ecosistema MLX (`mlx-lm`) tanto en Apple Silicon como en el backend CUDA de MLX.
- No se documentan capacidades de visión, audio ni otros dominios multimodales.

## Casos de uso

- Revisión automática de *pull requests*: el autor enlaza explícitamente OrcaCode Review; con 1M de contexto el modelo puede ingerir un diff completo más el histórico relevante del repositorio y emitir comentarios de revisión sin truncar.
- Agentes de refactorización multiarchivo: la ventana de 1M tokens permite mantener en contexto varios módulos, sus tests y las trazas de ejecución, y el soporte de *tool calling* habilita ciclos de edición-verificación sobre el sistema de ficheros.
- Asistente de ingeniería en estación de trabajo Apple Silicon: la variante de 3 o 4 bits permite ejecutar el modelo en un Mac Studio con memoria unificada amplia, sin depender de la nube.
- Análisis de bases de código extensas: indexación semántica, búsqueda de dependencias cruzadas y explicación de arquitecturas de proyectos que no caben en ventanas de 128K.
- Migración y traducción técnica inglés-chino: el modelo cubre ambos idiomas de forma nativa, útil para documentación y localización de productos.
- Generación de código en pipelines de CI/CD: integrado como servicio MLX, puede invocarse desde *hooks* de pre-commit o bots de revisión para detectar regresiones y proponer parches.
- Evaluación comparativa de cuantizaciones: las cuatro variantes permiten medir la degradación de calidad frente a FP8 en un mismo *harness*, útil para investigación en cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una valoración cualitativa de la calidad relativa frente a FP8 por variante de cuantización:

| Variante | Bits base de expertos | Tamaño | RAM mínima | Calidad frente a FP8 |
|---|---|---:|---:|---|
| `6-bit/` | 6 | 671 GB (625 GiB) | ~700 GB | Prácticamente sin pérdida |
| `4-bit/` | 4 | 459 GB (427 GiB) | ~480 GB | Muy buena; opción por defecto recomendada |
| `3-bit/` | 3 | 368 GB (343 GiB) | ~390 GB | Buena (descripción truncada en la fuente) |
| `2-bit/` | 2 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada: ~390 GB para 3 bits, ~480 GB para 4 bits y ~700 GB para 6 bits. La variante de 2 bits no publica cifra.
- En Apple Silicon se requiere memoria unificada de al menos esas cifras; en la práctica, equipos con 512 GB o más de memoria unificada para las variantes de 4 y 6 bits.
- En el backend CUDA de MLX se necesitan GPUs con memoria agregada suficiente: varias H100 80 GB o H200 141 GB en paralelo, o configuraciones con memoria de sistema respaldada por MLX.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de uno o dos aceleradores convencionales.
- Despliegue mediante `mlx-lm`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-5.3-MLX (esta ficha) | 753B | ~39B | 1M | MLX 2-6 bits | `glm-5.3` | Hugging Face |
| zai-org/GLM-5.3 (base) | 753B | ~39B | 1M | safetensors FP8 | `glm-5.3` | Hugging Face, API OrcaRouter |
| Alternativas de escala comparable | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos competidores que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Solo cubre inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación inherente a modelos de esta escala; no se documentan tasas de error ni evaluaciones de fidelidad.
- La licencia `glm-5.3` es propia y etiquetada como `other`: es imprescindible revisar el fichero LICENSE del repositorio antes de cualquier uso comercial.
- La cuantización a 2 y 3 bits puede degradar tareas sensibles a precisión numérica (matemáticas, código con aritmética estricta); la propia model card recomienda 4 bits como opción por defecto.
- Los requisitos de memoria (desde ~390 GB) excluyen el despliegue en hardware de consumo y limitan el uso a estaciones de trabajo de gama alta o clústeres.
- El ecosistema de ejecución es MLX; no hay pesos GGUF ni integración con los servidores de inferencia más habituales (vLLM, TGI), lo que reduce las opciones de producción.
- El repositorio ocupa 1820,1 GB al alojar las cuatro variantes simultáneamente; la descarga selectiva de una sola subcarpeta es necesaria para un uso práctico.
- No se documentan sesgos específicos del modelo base en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/GLM-5.3-MLX
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Licencia: https://huggingface.co/orcarouter/GLM-5.3-MLX/blob/main/LICENSE
- Paper de referencia (arXiv): https://arxiv.org/abs/2602.15763
- Sitio de OrcaRouter: https://www.orcarouter.ai
- Catálogo de modelos: https://www.orcarouter.ai/models
- API alojada de GLM-5.3: https://www.orcarouter.ai/models/z-ai/glm-5.3
- OrcaPod: https://www.orcarouter.ai/pod
- GitHub de Continuum AI Corp: https://github.com/Continuum-AI-Corp
- OrcaCode Review: https://github.com/Continuum-AI-Corp/Orca-Code-Review
- Discord: https://discord.gg/yAh6Tex6kx
- X (Twitter): https://x.com/OrcaRouter
