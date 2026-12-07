# vantbhp/VME-1.0-GGUF

## Resumen

VME-1.0-GGUF es la colección de cuantizaciones GGUF oficiales del modelo VME-1.0, un transformer multimodal con arquitectura "looped" (12-24-12) construido a partir de `google/gemma-4-12B` y orientado a educación STEM en vietnamita. Lo desarrolla Van Le (usuario `vantbhp`), investigador independiente, y esta pensado para su ejecución local en `llama.cpp`, Ollama y LM Studio sobre GPUs de consumo. El modelo completo tiene 11.907.350.576 parámetros (~11,9 mil millones) y combina capacidades de texto y visión mediante un proyector multimodal que permite procesar diagramas e imágenes de contenido científico.

La relevancia de esta publicación radica en que ofrece cuantizaciones "listas para ejecutar" diseñadas de forma consciente respecto a la topología del modelo: en lugar de aplicar un esquema uniforme, el autor asigna precisiones distintas a bloques concretos (núcleo recurrente y coda final en Q8_0, preludio y cabeza en Q4_K_M) para preservar la calidad del bucle recurrente. Incluye tres ficheros: una versión mixta de 9,6 GB para GPUs de 16 GB, una Q4_K_M estándar de 6,9 GB para GPUs de 8-12 GB y un proyector multimodal de 167 MB para inferencia con imágenes.

El modelo base emplea una arquitectura de transformer con bucle recurrente de dos pasadas (48 capas en modo single-pass, 72 capas en modo completo de 2 pasadas) y un mecanismo de compuerta de profundidad adaptativa. La licencia es Gemma Terms of Use, lo que condiciona el uso comercial. El modelo está orientado a vietnamita e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con bucle recurrente (12-24-12 Looped Multimodal Transformer), basado en Gemma 4 (Gemma4UnifiedForConditionalGeneration) |
| Parametros totales | 11.907.350.576 (~11,9 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no especificada en la informacion disponible; los ejemplos de despliegue usan `--ctx-size 8192` |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q6_K (esquema mixto topología-aware), Q4_K_M estándar; proyector multimodal en BF16 |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (safetensors para el modelo base; BF16, Mixed-16GB-QAT, 4-bit NF4 y TurboQuant-3bit en el repo base) |

## Arquitectura y entrenamiento

El modelo base VME-1.0 es un transformer multimodal derivado de `google/gemma-4-12B` mediante "upcycling" hacia una arquitectura de bucle recurrente de 12-24-12: un preludio de 12 bloques, un núcleo recurrente de 24 bloques ejecutado en bucle y una coda de 12 bloques. En modo single-pass estándar ejecuta 48 capas; en modo completo de dos pasadas alcanza 72 capas efectivas e incorpora una compuerta de profundidad adaptativa (Adaptive Depth Gate) y caché KV cuantizada TurboQuant-3bit para caber en GPUs de 16 GB. La conversión a GGUF se realizó directamente desde el checkpoint `vme-1.0-bf16` con `llama.cpp`, con soporte nativo de `Gemma4UnifiedForConditionalGeneration`, y se verificó localmente con pruebas de humo en `llama-cli` sobre Metal sin fugas de caracteres CJK.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona una estrategia de cuantización mixta "topology-aware" que mantiene en Q8_0 el núcleo recurrente (`blk.12..35`) y la coda final (`blk.44..47`), mientras que el preludio (`blk.0..11`) y la cabeza (`blk.36..43`) se cuantizan en Q4_K_M, con embeddings en Q6_K. El proyector multimodal `mmproj-VME-1.0-bf16.gguf` cubre visión (`gemma4uv`) y audio (`gemma4ua`).

## Capacidades

- Generación de texto y razonamiento en vietnamita e inglés, con orientación específica a contenido STEM educativo.
- Procesamiento multimodal de imágenes y diagramas científicos mediante el proyector `mmproj-VME-1.0-bf16.gguf`.
- Soporte de audio a través del proyector multimodal (`gemma4ua`).
- Inferencia local en `llama.cpp`, Ollama y LM Studio con soporte de `llama-server` y `llama-mtmd-cli`.
- Ejecución en dos modos: single-pass de 48 capas (compatible con `llama-server` estándar) y modo completo de 2 pasadas y 72 capas con cargador específico.
- Caché KV cuantizada (TurboQuant-3bit) para contextos largos y concurrencia multi-slot en GPUs de 16 GB.
- Soporte de endpoints compatibles con OpenAI mediante `scripts/serve_vme_openai.py`.
- No se documentan en la información disponible capacidades de tool calling o function calling.

## Casos de uso

- Tutoría de matemáticas y ciencias en vietnamita: el modelo puede resolver y explicar paso a paso problemas de física, química y matemáticas, aprovechando su entrenamiento orientado a educación STEM y su capacidad de procesar enunciados con diagramas adjuntos.
- Corrección automática de ejercicios con imágenes: gracias al proyector multimodal, un estudiante puede enviar una foto de un problema manuscrito o de un diagrama y el modelo lo interpreta y responde en vietnamita.
- Generación de material didáctico bilingüe vietnamita-inglés: útil para centros educativos que necesitan traducir y adaptar contenidos científicos manteniendo terminología técnica precisa.
- Despliegue en laboratorios escolares con hardware modesto: la cuantización Q4_K_M de 6,9 GB permite ejecutar el modelo en una RTX 3060 de 12 GB o incluso en una RTX 4060 de 8 GB, facilitando su uso en entornos con presupuesto limitado.
- Asistente de estudio offline en Apple Silicon: la versión mixta de 9,6 GB cabe en Macs con 16-24 GB de memoria unificada, permitiendo inferencia local sin conexión ni envío de datos a la nube.
- Investigación sobre arquitecturas recurrentes: el modelo sirve como banco de pruebas para estudiar el efecto del bucle recurrente y la compuerta de profundidad adaptativa en tareas de razonamiento, con scripts de carga específicos en el repositorio del autor.
- Procesamiento de documentación técnica en vietnamita: resumen y extracción de información de manuales y papers científicos con soporte de imágenes.

## Benchmarks y rendimiento

La model card reporta resultados parciales del modo single-pass de 48 capas ejecutado con `llama-server` estándar:

| Benchmark | Resultado (single-pass 48 capas) |
|---|---|
| VMLU | 64,5 % |
| VMMU | 32,0 % |
| vn-sovereignty-eval | 100,0 % |
| Fugas de caracteres CJK | 0 |

No se han publicado en la información disponible resultados del modo completo de 2 pasadas y 72 capas, ni comparaciones con otros modelos en MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: 9,6 GB para la cuantización mixta `Mixed-16GB-Q8_0-Q4_K_M` (deja ~6 GB libres en tarjetas de 16 GB para contexto KV largo y concurrencia multi-slot); 6,9 GB para `Q4_K_M` estándar; 167 MB adicionales para el proyector multimodal.
- GPUs objetivo declaradas: RTX 5060 y RTX 4060 Ti de 16 GB para la versión mixta; RTX 3060 de 12 GB y RTX 4060 de 8 GB para la Q4_K_M.
- Apple Silicon: 16-24 GB de memoria unificada para la versión mixta; 16 GB para la Q4_K_M.
- Cabe en GPU de consumo: sí, en las tarjetas mencionadas.
- Opciones de despliegue: `llama.cpp` (requiere versión reciente con soporte `gemma4`), `llama-server`, `llama-cli`, `llama-mtmd-cli`, Ollama, LM Studio; cargador específico `scripts/load_vme_16gb.py` y servidor compatible con OpenAI `scripts/serve_vme_openai.py` para el modo completo de 2 pasadas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VME-1.0-GGUF | ~11,9 mil millones | no disponible (ejemplos con 8192) | Gemma Terms of Use | Hugging Face (GGUF) |
| google/gemma-4-12B (modelo base) | ~12 mil millones | no disponible | Gemma Terms of Use | Hugging Face |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- El modo single-pass de 48 capas ejecutado con `llama-server` estándar pierde capacidades frente al modo completo: retiene el 64,5 % en VMLU y el 32,0 % en VMMU, por lo que el rendimiento real depende del cargador utilizado.
- El modelo está especializado en vietnamita e inglés; no se garantiza un comportamiento fiable en castellano u otros idiomas.
- No se documentan datos sobre sesgos, pero al derivar de Gemma 4 hereda los sesgos potenciales del modelo base.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en contenido STEM donde una respuesta incorrecta puede tener consecuencias educativas.
- La licencia Gemma Terms of Use impone restricciones al uso comercial; es necesario revisar `NOTICE` y `LICENSE` antes de un despliegue en producción.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- La fecha de creación del repositorio (2026-12-07) es posterior a la fecha actual, lo que conviene verificar antes de asumir su disponibilidad estable.
- El soporte de `gemma4` en `llama.cpp` requiere una versión reciente; versiones antiguas no cargarán el modelo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/vantbhp/VME-1.0-GGUF
- Modelo base: https://huggingface.co/vantbhp/VME-1.0
- Repositorio de código y cargador de 16 GB: https://github.com/vantbhp/VME-1.0
- Informe técnico (Zenodo): https://doi.org/10.5281/zenodo.24903721
- Portal de investigación: https://vantbhp.github.io
- ORCID del autor: https://orcid.org/0009-0005-3514-106X
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
