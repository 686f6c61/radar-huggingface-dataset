# sh0ck0r/gemma-4-12B-it-heretic-2

## Resumen

`sh0ck0r/gemma-4-12B-it-heretic-2` es una variante "decensored" (abliterated) del modelo multimodal `google/gemma-4-12B-it` de Google DeepMind, generada con la herramienta Heretic v2.1.0. El objetivo del autor es eliminar los comportamientos de rechazo (refusals) del modelo original mediante una tecnica de ablacion de direcciones en el espacio de activaciones, manteniendo al mismo tiempo la mayor parte del comportamiento original. Segun la model card, los rechazos bajan de 99/100 en el modelo base a 14/100 en esta variante, con una divergencia KL de 0,0237 respecto al original.

El modelo base pertenece a la familia Gemma 4, que introduce arquitecturas densas y MoE, soporte nativo de multimodalidad (texto, imagen, audio y video), ventana de contexto de hasta 256K tokens y modos de razonamiento configurables. La variante 12B Unified es la unica de la familia que combina texto, imagen y audio sin encoder separado, lo que la hace especialmente adecuada para despliegue local en GPUs de consumo.

Esta ficha describe la variante publicada por sh0ck0r, que conserva la licencia Apache 2.0 declarada en el repo (aunque el modelo base remite a la Gemma 4 License de Google). Es relevante para quienes necesitan un modelo multimodal de ~12B sin filtros de rechazo para investigacion sobre alineacion, red-teaming o generacion de contenido sin restricciones, asumiendo los riesgos eticos y legales asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (encoder-free), atencion hibrida con sliding window local + atencion global, p-RoPE en capas globales |
| Parametros totales | 11.959.730.176 (~11,95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | No disponible en la informacion proporcionada; el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 (declarada en el repo); el modelo base remite a la Gemma 4 License de Google |
| Formato de pesos | safetensors (libreria transformers, pipeline any-to-any) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 12B Unified emplea una arquitectura transformer densa con 48 capas, vocabulario de 262K tokens y una ventana de atencion deslizante de 1024 tokens combinada con capas de atencion global (la ultima capa siempre es global). Para reducir el coste de memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). La multimodalidad es nativa y sin encoder separado: texto, imagen y audio se procesan directamente por el mismo modelo, lo que reduce el tamano de despliegue frente a arquitecturas con encoders dedicados.

Sobre el entrenamiento del modelo base no se detallan en la informacion proporcionada el numero de tokens, la composicion del dataset ni si hubo RLHF/DPO, mas alla de que existen variantes pre-entrenada e instruction-tuned. La variante heretic se genera aplicando Arbitrary-Rank Ablation (ARA) sobre las capas 24 a 40 del modelo original, con los parametros: `preserve_good_behavior_weight` 0,4143, `steer_bad_behavior_weight` 0,0001, `overcorrect_relative_weight` 0,6366 y `neighbor_count` 15. El proceso es reproducible segun el autor (directorio `reproduce/` en el repo).

## Capacidades

- Generacion de texto y razonamiento con modos de "thinking" configurables (heredado de Gemma 4).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variables.
- Comprension de audio nativa (sin encoder separado) en la variante 12B.
- Entrada de video (segun la model card del modelo base).
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores.
- Soporte nativo de function calling / tool calling.
- Soporte nativo del rol `system` en el prompt.
- Capacidades multilingues amplias (el modelo base declara mas de 140 idiomas).
- Comportamiento "decensored": reduccion drastica de rechazos (14/100 frente a 99/100 del original), manteniendo supuestamente las capacidades del modelo base.

## Casos de uso

- Investigacion sobre alineacion y red-teaming: util para estudiar como responde un modelo sin capas de rechazo ante prompts sensibles, comparando con el modelo base para analizar el efecto de la ablacion.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas donde el modelo original rechazaria la peticion.
- Analisis de contenido multimodal: transcripcion y descripcion de imagenes y audio en pipelines de catalogacion, aprovechando la entrada nativa de imagen y audio sin encoders adicionales.
- Asistentes locales en dispositivo: con ~12B parametros y contexto de 256K, puede ejecutarse en GPUs de consumo (por ejemplo, RTX 4090 con cuantizacion) para asistentes personales con vision y audio.
- Procesamiento de documentos largos: la ventana de 256K permite resumir o extraer informacion de contratos, informes o expedientes extensos en una sola pasada.
- Agentes autonomos con tool calling: integracion en flujos multi-paso donde el modelo invoca APIs o funciones, gracias al soporte nativo de function calling y del rol `system`.
- Evaluacion comparativa de tecnicas de abliteration: al ser reproducible, sirve como referencia para medir el impacto de ARA en calidad y seguridad.

## Benchmarks y rendimiento

La model card solo publica metricas del proceso de ablacion, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Este modelo | Modelo original (google/gemma-4-12B-it) |
|---|---|---|
| Rechazos (sobre 100) | 14/100 | 99/100 |
| Divergencia KL | 0,0237 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 24 GB solo para pesos, mas overhead de contexto y activaciones (el repo ocupa 24,0 GB), por lo que se requiere una GPU de 40-80 GB para contexto largo sin cuantizar.
- Cuantizacion a 8 bits: ~12-13 GB de VRAM, viable en RTX 4090 (24 GB) o A6000.
- Cuantizacion a 4 bits: ~7-8 GB de VRAM, viable en RTX 3090/4090, RTX 4080 y GPUs consumer de gama alta.
- GPU recomendadas: A100 80 GB o H100 para inferencia sin cuantizar con contexto largo; RTX 4090 / A6000 para cuantizacion 8 bits; RTX 3090/4090 para 4 bits.
- Despliegue: transformers (libreria declarada); no se confirman en la informacion proporcionada soportes especificos de vLLM, llama.cpp, Ollama o TGI para esta variante. El tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| sh0ck0r/gemma-4-12B-it-heretic-2 | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 (repo) / Gemma 4 License (base) | Variante decensored con 14/100 rechazos |
| google/gemma-4-12B-it | 11,95B | 256K | Texto, imagen, audio | Gemma 4 License | Modelo base con 99/100 rechazos |
| google/gemma-4-31B | 30,7B | 256K | Texto, imagen | Gemma 4 License | Version densa mayor, sin audio |
| google/gemma-4-26B A4B | No disponible | 256K | No disponible | Gemma 4 License | Variante MoE de la familia |

No se dispone en la informacion proporcionada de datos de benchmarks comparativos con modelos de otros fabricantes (Llama, Qwen, Mistral) para esta variante.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o eticamente problematico; no es apto para despliegues publicos sin moderacion externa.
- La ablacion puede degradar capacidades no medidas: la divergencia KL de 0,0237 indica cambios en la distribucion de salida que podrian afectar a tareas especificas no evaluadas.
- Riesgo de alucinacion inherente a los LLM, sin datos especificos publicados para esta variante.
- La licencia declarada en el repo es Apache 2.0, pero el modelo base remite a la Gemma 4 License de Google; conviene verificar la compatibilidad antes de uso comercial.
- Idiomas soportados no detallados para esta variante; se asume la cobertura del modelo base (mas de 140 idiomas) sin garantia.
- Solo 59 descargas y 1 like en el momento de la consulta: comunidad muy reducida, sin validacion independiente.
- No hay confirmacion de soporte en frameworks de inferencia optimizados (vLLM, llama.cpp, TGI) para esta variante concreta.
- El uso de un modelo "uncensored" puede incumplir terminos de servicio de plataformas y legislacion local sobre contenido.

## Enlaces

- Hugging Face: https://huggingface.co/sh0ck0r/gemma-4-12B-it-heretic-2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Heretic: https://heretic-project.org
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- GitHub de Google Gemma: https://github.com/google-gemma
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
