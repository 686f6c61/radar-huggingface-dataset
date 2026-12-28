# zdh2026/TALA-1.2B-100B

## Resumen

TALA 1.2B-100B es un modelo de lenguaje de tipo transformer recursivo (looped transformer) desarrollado por el usuario zdh2026, publicado el 10 de diciembre de 2026. Se trata del checkpoint final de preentrenamiento de una tirada de 100.000 millones de tokens sobre FineWeb-Edu, con 1.252.518.784 parámetros únicos, 26 capas físicas y cuatro recursiones por pasada. Su propuesta técnica es compartir un latente Base derivado del token a lo largo de capas y recursiones, al que se suma un latente Stage compacto (1024 y 256 dimensiones, respectivamente) leído por lectores específicos de cada capa al construir claves y valores. El objetivo declarado en el paper asociado es romper el cuello de botella de la caché KV en transformers recursivos.

El modelo llega sin ajuste de instrucciones ni preferencias: es una base preentrenada en inglés, con tokenizador GPT-2 (`tiktoken`, 4.096 tokens de contexto de entrenamiento) y pesos en safetensors FP32 bajo un cargador propio, `tala`. Es relevante ahora porque el ecosistema de modelos recursivos que reutilizan parámetros está ganando tracción como vía para incrementar la profundidad efectiva sin multiplicar el coste de memoria, y TALA acompaña el lanzamiento con 94 checkpoints públicos intermedios y una configuración documentada, lo que facilita reproducir la curva de entrenamiento.

Para evaluar su utilidad práctica hay que tener presente su perfil: licencia Apache 2.0 permisiva, pero contexto corto (4.096 tokens), solo inglés y una arquitectura que no es compatible con los runners estándar (vLLM, llama.cpp, Transformers) sin adaptación, ya que requiere el loader nativo del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recursivo (looped) con latentes compartidos Base y Stage |
| Parametros totales | 1.252.518.784 (1,25B únicos) |
| Parametros activos | no disponible (no es MoE; reutiliza parámetros mediante 4 recursiones) |
| Longitud de contexto | 4.096 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos FP32 en safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), con `release_manifest.json` de tamaños y checksums |
| Capas fisicas | 26 |
| Recursiones por pasada | 4 |
| Dimension latente Base | 1024 |
| Dimension latente Stage | 256 |
| Tokenizador | GPT-2 vía `tiktoken` (EOS = token 50256) |
| Tamano del repo | 5,0 GB |
| Backend de inferencia documentado | `absorbed` (cargador `tala`, extra `release`) |

## Arquitectura y entrenamiento

TALA es un transformer recursivo en el que un latente Base derivado del token se comparte entre capas y entre recursiones, mientras que un latente Stage compacto transporta información del estado oculto actual en cada ejecución de capa. Unos lectores específicos por capa combinan ambas contribuciones para formar las claves y los valores de la atención. La configuración del checkpoint es de 26 capas físicas ejecutadas con 4 recursiones, latente Base de 1024 dimensiones y latente Stage de 256 dimensiones, lo que eleva la profundidad efectiva sin aumentar el número de parámetros únicos (1,25B). El paper de referencia, *Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents* (arXiv:2611.39694), describe la motivación: reducir el coste de la caché KV en transformers recursivos mediante estos latentes compartidos.

El entrenamiento se realizó sobre 100.000 millones de tokens con un corpus basado en FineWeb-Edu (distribuido bajo ODC-By 1.0 y sujeto a los términos de Common Crawl), con un contexto de 4.096 tokens y tokenizador GPT-2. La model card no indica que se haya aplicado RLHF, DPO ni ningún ajuste de instrucciones; se trata estrictamente de un modelo base de preentrenamiento. El repositorio acompaña el lanzamiento con una receta de entrenamiento completa (`configs/paper/fixed_depth/resolved/tala_l26_100b.json`), 94 checkpoints públicos y un índice navegable por tablas del paper, además de un modelo emparejado de 100B, LT-MLA 100B, y dos checkpoints con SFT sobre UltraChat para evaluaciones RULER-13.

## Capacidades

- Generación de texto autorregresiva en inglés, en modo completado de secuencia (modelo base, sin plantilla de chat).
- Modelado de lenguaje puro y continuaciones de documentos; no se documenta razonamiento encadenado, matemáticas, código ni capacidades de visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta comportamiento de agente ni razonamiento multi-paso más allá de las recursiones internas de la arquitectura.
- Sin capacidades multilingües declaradas: el tag de idioma es únicamente `en`.
- Inferencia incremental documentada (guía `docs/inference.md`) y backend `absorbed`, orientado a explotar la estructura de latentes compartidos.
- Carga estricta verificada: el loader comprueba tamaños y checksums del manifiesto y valida claves y formas del state dict.
- No se documentan modos especiales (pensamiento, visión, audio) ni plantilla de instrucciones.

## Casos de uso

- Investigación en transformers recursivos: el modelo sirve como referencia reproducible para estudiar el efecto de las recursiones y los latentes compartidos en la calidad del modelado, dado que se publican 94 checkpoints intermedios y la configuración exacta de entrenamiento.
- Experimentos de eficiencia de caché KV: al estar diseñado para mitigar el cuello de botella de la caché KV, es adecuado para medir memoria y latencia en decodificación incremental frente a transformers densos de tamaño similar (backend `absorbed`).
- Completado de texto en inglés sobre documentos educativos: el preentrenamiento sobre FineWeb-Edu lo hace razonable para generar continuaciones de prosa divulgativa o técnica en inglés dentro de la ventana de 4.096 tokens.
- Evaluación comparativa de arquitecturas: permite contrastar la curva de pérdida por tokens vistos con modelos densos de ~1,2B usando el índice de checkpoints por tabla del paper.
- Reproducción académica: los scripts y la receta publicados permiten replicar el entrenamiento o reanudar desde checkpoints intermedios para estudios de escalado en profundidad recursiva.
- Base para ajuste fino posterior: con licencia Apache 2.0 y pesos safetensors, puede servir como inicialización para tareas en inglés que requieran un modelo pequeño (1,25B) desplegable en hardware modesto, siempre que se adapte el pipeline al cargador `tala`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona únicamente que existen dos checkpoints con SFT sobre UltraChat recomendados para evaluar RULER-13, pero no incluye cifras de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP32 (5,0 GB de repo), el modelo requiere del orden de 5 GB solo para pesos, más activaciones y estado de decodificación; no se publican cifras de memoria de la caché KV ni de los latentes. No hay versiones cuantizadas oficiales.
- GPU recomendadas: no disponible (no se especifican GPU objetivo). Por tamaño, cabría en GPUs de consumo con 8-16 GB en FP32 si el cargador `tala` lo permite; no hay confirmación del autor.
- Cabe en GPU de consumo: probablemente sí en tarjetas con ≥8 GB de VRAM para inferencia en FP32, sin datos oficiales de latencia ni de pico de memoria.
- Opciones de despliegue: únicamente el cargador nativo `tala` (extra `release`, backend `absorbed`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Existe una guía de arranque rápido en CPU en el repositorio de checkpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| TALA 1.2B-100B | 1,25B únicos (26 capas x 4 recursiones) | 4.096 | en | Apache 2.0 | Cargador propio `tala`, sin cuantizaciones publicadas |
| LT-MLA 100B (emparejado, zdh2026) | 100B | no disponible | no disponible | no disponible | Modelo emparejado del mismo proyecto; no hay especificaciones detalladas en la información disponible |
| Alternativas densas de ~1,2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones ni de preferencias: no responde bien a formatos de chat ni a instrucciones directas sin ajuste previo.
- Ventana de contexto de solo 4.096 tokens, insuficiente para tareas de contexto largo o RAG documental extenso.
- Entrenado únicamente en inglés; el rendimiento en castellano u otros idiomas no está soportado ni evaluado.
- Sesgos heredados de FineWeb-Edu y de Common Crawl, con los sesgos y la distribución de la web filtrada educativa; no se documenta ninguna mitigación.
- Riesgo de alucinación propio de un modelo base de 1,25B entrenado con 100B de tokens; no hay evaluación de fidelidad factual publicada.
- Sin resultados de benchmarks publicados en la model card: no hay evidencia cuantitativa de su calidad frente a alternativas.
- Compatibilidad limitada: requiere el cargador `tala` con verificación estricta de claves y formas; no funciona con runners estándar sin adaptación.
- Ausencia de cuantizaciones oficiales (GGUF, AWQ, GPTQ) limita el despliegue en hardware de baja memoria.
- Licencia Apache 2.0 permisiva para uso comercial, pero los datos de entrenamiento (FineWeb-Edu / Common Crawl) imponen sus propios términos de uso que conviene revisar.
- El número de descargas es 0 y la fecha de creación es muy reciente (10 de diciembre de 2026): el ecosistema de soporte, herramientas de terceros y validación independiente es mínimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zdh2026/TALA-1.2B-100B
- Revisión de release con los archivos del modelo: https://huggingface.co/zdh2026/TALA-1.2B-100B/tree/741592cb8b69c2eaf8a0b3fb8dd71d3625a2cf17
- Paper: https://arxiv.org/abs/2611.39694
- Código: https://github.com/ddshif/TALA
- Proyecto: https://ddshif.github.io/TALA/
- Colección de modelos: https://huggingface.co/collections/zdh2026/tala-research-models
- Checkpoints públicos del paper: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints
- Índice de checkpoints: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/blob/main/INDEX.md
- Configuración del modelo: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/blob/main/SETTINGS.md
- Arranque rápido en CPU: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints#run-a-real-checkpoint-on-cpu
- Modelo emparejado LT-MLA 100B: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/tree/a1fc3295674a04542f78eeef895fa98a6a07efaf/looped/100b/lt_mla_l26_100b/step-00190735
- Guía de E/S del modelo: https://github.com/ddshif/TALA/blob/fcaad1ab85bebf65813068cb9c8ab4762e124794/docs/model_io.md
- Inferencia incremental: https://github.com/ddshif/TALA/blob/fcaad1ab85bebf65813068cb9c8ab4762e124794/docs/inference.md
- Receta de entrenamiento: https://github.com/ddshif/TALA/blob/fcaad1ab85bebf65813068cb9c8ab4762e124794/configs/paper/fixed_depth/resolved/tala_l26_100b.json
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
