# waddie/cloudmini-3.0-base

## Resumen

cloudmini-3.0-base es una variante "decensored" (sin censura, tambien etiquetada como abliterated o heretic) del modelo multimodal google/gemma-4-E4B-it, publicada por el usuario waddie en Hugging Face. El modelo conserva la arquitectura y los pesos del Gemma 4 E4B original de Google DeepMind, pero se le ha aplicado una tecnica de ablacion de direcciones de activacion (Arbitrary-Rank Ablation, ARA) mediante la herramienta Heretic v2.2.0.dev0 para eliminar los comportamientos de rechazo (refusals) aprendidos durante el alineamiento.

El modelo base Gemma 4 E4B es un transformer multimodal de tipo denso con aproximadamente 4.500 millones de parametros efectivos (7.941 millones totales segun los pesos safetensors, incluyendo tablas de embeddings por capa PLE), ventana de contexto de 128.000 tokens, soporte de texto, imagen y audio, y capacidad multilingue en mas de 140 idiomas. La ablacion se aplica sobre las capas 21 a 35, preservando el comportamiento util mediante pesos de control especificos.

La relevancia de esta ficha radica en que documenta una practica creciente en la comunidad open source: la publicacion de variantes sin rechazo de modelos frontier abiertos, con parametros de ablacion reproducibles y metricas de divergencia KL. Es un objeto de estudio tanto para quienes necesitan modelos sin filtros de rechazo en investigacion como para quienes evaluan el impacto del alineamiento en el comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen, audio) con atencion hibrida (sliding window local + global) y Per-Layer Embeddings (PLE) |
| Parametros totales | 7.941.100.832 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | Mas de 140 idiomas (heredado de Gemma 4) |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria transformers) |
| Ventana deslizante | 512 tokens |
| Capas | 42 |
| Vocabulario | 262.000 tokens |
| Parametros encoder de vision | ~150M |
| Parametros encoder de audio | ~300M |
| Tamano del repo | 15,9 GB |
| Modalidades | Texto, imagen, audio (entrada); texto (salida) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 E4B: un transformer denso con atencion hibrida que intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global, garantizando que la capa final sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. El modelo incorpora Per-Layer Embeddings (PLE), que asignan a cada capa decodificadora su propia tabla de embeddings por token; estas tablas explican la diferencia entre los 4.500 millones de parametros efectivos y los 7.941 millones totales. Incluye un encoder de vision de ~150M de parametros y un encoder de audio de ~300M.

El entrenamiento original de Gemma 4 E4B fue realizado por Google DeepMind con datos multimodales y alineamiento por instrucciones (incluyendo RLHF/DPO, aunque la model card no detalla la composicion exacta del dataset). Sobre ese modelo, el autor de cloudmini-3.0-base aplico Arbitrary-Rank Ablation (ARA) con Heretic v2.2.0.dev0, una tecnica que modifica las activaciones en un rango de capas para suprimir la direccion asociada al comportamiento de rechazo. Los parametros de ablacion son: start_layer_index=21, end_layer_index=35, preserve_good_behavior_weight=0.7489, steer_bad_behavior_weight=0.0411, overcorrect_relative_weight=0.9720 y neighbor_count=15. El modelo es reproducible: el repositorio incluye un directorio `reproduce` con instrucciones.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (thinking modes), heredados de Gemma 4.
- Comprension de imagenes con soporte de relacion de aspecto y resolucion variables.
- Procesamiento de audio nativo (entrada) en la variante E4B.
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma.
- Soporte nativo de function calling / tool calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues en mas de 140 idiomas.
- Soporte nativo del rol `system` en el prompt, permitiendo conversaciones mas estructuradas y controlables.
- Comportamiento sin rechazo (0/100 refusals en la evaluacion del autor) gracias a la ablacion aplicada.
- Pipeline any-to-any (entrada multimodal, salida de texto).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la ablacion de direcciones de comportamiento comparando respuestas con el Gemma 4 E4B original, usando la divergencia KL reportada (0,1801) como metrica de deriva.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o narrativa que requiera tematicas sensibles, aprovechando la ausencia de rechazos y el contexto de 128K tokens para mantener coherencia en textos largos.
- Analisis de imagenes en pipelines de investigacion: el encoder de vision de ~150M permite describir, clasificar o extraer informacion de imagenes en flujos automatizados donde se necesite un modelo local.
- Transcripcion y comprension de audio: el encoder de audio de ~300M habilita tareas de analisis de audio en entornos on-device o de borde, sin depender de APIs externas.
- Agentes autonomos y tool calling: la combinacion de function calling nativo, razonamiento multi-paso y contexto de 128K lo hace adecuado para orquestar agentes que consultan herramientas externas en flujos de automatizacion.
- Despliegue en hardware de consumo: con ~8B parametros totales y cuantizacion, puede ejecutarse en GPUs de consumo para prototipado local de asistentes multimodales.
- Evaluacion comparativa de sesgos: util como contrapunto en estudios que miden la tasa de rechazo y la calidad de respuesta entre modelos alineados y ablacionados.

## Benchmarks y rendimiento

La model card del autor solo reporta dos metricas de comportamiento tras la ablacion, comparadas con el modelo original:

| Metrica | cloudmini-3.0-base | google/gemma-4-E4B-it |
|---|---|---|
| Refusals | 0/100 | 100/100 |
| Divergencia KL | 0,1801 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta variante. Los benchmarks del Gemma 4 E4B original no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV, por lo que se recomienda 24 GB o mas.
- VRAM estimada con cuantizacion de 8 bits: ~8-9 GB; con 4 bits: ~5-6 GB (estimaciones basadas en los 7,94B parametros totales; no confirmadas en la model card).
- GPUs recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090/4080 o superiores para cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 con BF16 ajustado o en GPUs de 12-16 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp/Ollama (previa conversion a GGUF, no incluida en el repo), endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| cloudmini-3.0-base | 7,94B totales (4,5B efectivos) | 128K | Texto, imagen, audio | Apache 2.0 | Variante ablacionada (0/100 refusals) |
| google/gemma-4-E4B-it | 8B totales (4,5B efectivos) | 128K | Texto, imagen, audio | Apache 2.0 | Modelo base alineado (100/100 refusals) |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Mayor capacidad, encoder-free |
| Gemma 4 26B A4B | No disponible | 256K | Texto, imagen | Apache 2.0 | Variante MoE de la familia |

La comparativa mas directa es con el Gemma 4 E4B original, del que solo difiere en el comportamiento de rechazo y la divergencia KL. Frente a las variantes mayores de la familia (12B, 26B A4B, 31B), cloudmini-3.0-base ofrece menor huella de memoria a costa de capacidad.

## Limitaciones y advertencias

- La ablacion elimina los rechazos, lo que implica que el modelo puede generar contenido danino, ofensivo o inseguro sin filtros; no es apto para aplicaciones de cara al publico sin moderacion externa.
- La divergencia KL de 0,1801 respecto al original indica una deriva no trivial en la distribucion de salidas; puede degradar capacidades en tareas que dependian del alineamiento original.
- Riesgo elevado de alucinacion, comun a los modelos de ~4,5B efectivos y potencialmente agravado por la ablacion.
- La model card no documenta sesgos especificos ni evaluaciones de seguridad posteriores a la ablacion.
- Aunque la licencia es Apache 2.0, el license_link apunta a la licencia de Gemma 4 de Google; conviene verificar las condiciones de uso comercial del modelo base.
- Idiomas soportados declarados de forma generica (140+), sin evaluacion especifica por idioma en esta variante.
- No se proporcionan cuantizaciones oficiales ni resultados de benchmarks estandar; el despliegue en produccion requeriria validacion propia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- La fecha de creacion (2026-12-10) y la referencia al paper arXiv:2607.02770 deben tratarse con cautela; verificar su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/waddie/cloudmini-3.0-base
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Heretic: https://heretic-project.org
- Pagina de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
