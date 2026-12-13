# Sunholo/ailang-gemma-4-12b

## Resumen

AILANG 12B es un ajuste fino (fine-tuning) del modelo multimodal Gemma 4 12B de Google, desarrollado por Sunholo, especializado en la generación y verificación de código en AILANG, un lenguaje de programación funcional puro con tipado de efectos por filas (row-polymorphic effect typing) e Hindley-Milner, y con verificación de contratos mediante el solver SMT Z3. El modelo se distribuye con licencia Apache 2.0 y está pensado como sustrato de ejecución determinista para agentes de IA que necesitan escribir código verificable.

El problema que resuelve es concreto: los modelos de pesos abiertos de 12B no entrenados en AILANG solo pueden escribir código en este lenguaje si se les inyecta un prompt de enseñanza de aproximadamente 27.000 tokens en cada petición, lo que consume unos 78 GB de memoria KV (con contexto de 131k), entre 5.000 y 8.800 tokens de razonamiento por turno y degrada el batching paralelo en GPU a un factor de 1,26x. AILANG 12B comprime ese prompt unas 13 veces, hasta unos 2.000 tokens mediante el formato `ft-compact-v1`, manteniendo la fluidez en el lenguaje.

El modelo conserva las torres de visión y audio del Gemma 4 base, con 11.907.350.272 parámetros totales (unos 12B). Se publica en BF16 safetensors fusionado junto con un adaptador LoRA de rango 32 de 525 MB, y también en variantes cuantizadas para Ollama y MLX orientadas a equipos de consumo. La versión documentada es la `v1.1.0`, con la `v1.0.0` fijada de forma permanente como etiqueta inmutable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, `gemma4_unified`), con torres de visión y audio |
| Parametros totales | 11.907.350.272 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131k en el modelo base; 16.384 tokens configurados por defecto en las imágenes de Ollama (`num_ctx 16384`) |
| Tipos de cuantizacion | BF16 (pesos completos), mxfp8 (12 GB), nvfp4 4-bit (8,0 GB), MLX 4-bit (11,4 GiB fusionado; 7,3 GiB base + LoRA) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado), adaptador LoRA (rango 32, 525 MB), GGUF vía Ollama, MLX |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12b-it`, un transformer multimodal con torres de visión y audio que se conservan en el ajuste fino. El repositorio principal contiene los pesos BF16 fusionados con esas torres intactas y una plantilla de chat (`chat_template.jinja`) que activa el modo de razonamiento (`enable_thinking=true`) por defecto. Además se publica el adaptador LoRA de rango 32 entrenado sobre el modelo base.

El entrenamiento se centró en tres ejes: fluidez verificada en AILANG (módulos de repositorio verificados por compilador y por `ailang run`, ejemplos, tarjetas de la biblioteca estándar y episodios de contratos Z3 `requires`/`ensures` con tablas de tests en línea), hábitos de autodescubrimiento en tiempo de ejecución (el modelo llama a `ailang docs <module>` en lugar de alucinar funciones de biblioteca, lee diagnósticos de compilador codificados y verifica la salida con `ailang check`, `ailang test` y `ailang run`) y consistencia de modo en el razonamiento mediante etiquetas think del canal `<|channel>thought`, con inmunidad a bucles de herramientas y recuperación de archivos completos mediante `write` (sin espirales de muerte en `edit` y con 0,00% de respuestas descartadas de 500 tokens o más). La destilación de contexto se realizó dentro de la misma familia Gemma 4 y el entrenamiento se hizo con el modo de razonamiento activo al 100%.

## Capacidades

- Generación de código AILANG: funciones puras, tipado Hindley-Milner, efectos por filas (`! {IO, FS, Net}`) y tablas de tests en línea.
- Verificación formal: escritura de contratos `requires`/`ensures` verificables con Z3 mediante `ailang ai-check`.
- Autodescubrimiento en tiempo de ejecución: consulta de documentación (`ailang docs`), lectura de diagnósticos de compilador y verificación con `ailang check`/`test`/`run`.
- Razonamiento en modo thinking con etiquetas think y canal `<|channel>thought`.
- Uso de herramientas (tool calling) dentro de bucles de agente, con inmunidad a bucles de herramientas.
- Recuperación de archivos completos mediante escritura (`write`) en lugar de edición incremental.
- Capacidades multimodales heredadas del base: visión y audio (pipeline `image-text-to-text`).
- Multilingüe: únicamente inglés según la model card.

## Casos de uso

- Generación de módulos AILANG verificables: el modelo escribe funciones puras con contratos `requires`/`ensures` que se validan con Z3, lo que permite integrar la verificación formal en el flujo de desarrollo sin intervención manual.
- Agentes de codificación autónomos: gracias a sus hábitos de autodescubrimiento (consulta de `ailang docs`, lectura de diagnósticos y verificación con `ailang check`), el modelo puede iterar sobre su propio código sin alucinar funciones de biblioteca.
- Sustrato de ejecución determinista para pipelines de agentes: al comprimir el prompt de enseñanza de 27k a 2k tokens, reduce el consumo de KV-cache y permite mantener sesiones multi-turno con contexto de 16k tokens en hardware de consumo.
- Despliegue en portátiles Apple Silicon: la variante nvfp4 (8,0 GB) cabe en Macs de 16-24 GB con decodificación de 48,9 tok/s en M4 Max, lo que habilita asistentes de código locales sin conexión.
- Enjambres de agentes en estación de trabajo: con `OLLAMA_NUM_PARALLEL=4..8` en Mac Studio de 64-128 GB se alcanzan 76-178 tok/s agregados en 29-45 GB de memoria unificada, adecuado para orquestar varios agentes en paralelo.
- Enseñanza y prototipado de lenguajes con verificación formal: el modelo sirve como referencia para demostrar cómo un LLM puede escribir código con contratos SMT y tests en línea, útil en investigación sobre generación de código verificable.
- Migración o traducción de lógica a AILANG: el modelo puede reescribir algoritmos en el lenguaje funcional con tipado de efectos, apoyándose en la verificación del compilador para validar la corrección.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Held-Out Core (Ollama `:latest`, mxfp8) | 75,0% |
| Held-Out Core (Motoko `ollama_12b`) | 75,0% |
| Decodificación M4 Max (nvfp4) | 48,9 tok/s (mediana de pasada 21,0 s) |
| Decodificación M4 Max (mxfp8) | 33,5 tok/s |
| Decodificación base M2 (100 GB/s) | ~5,2-9,5 tok/s |
| Throughput agregado (4-8 workers) | 76-178 tok/s |
| Mejora de decodificación nvfp4 frente a mxfp8 | +45,7% |
| Respuestas descartadas (>=500 tokens) | 0,00% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 7,4-9,5 GB en nvfp4 (sin swap en 16-24 GB), 12-15 GB en mxfp8 (hace swap en escritorio de 24 GB), 11,4 GiB en MLX 4-bit fusionado, 29-45 GB para 4-8 workers con contexto de 16k.
- GPU recomendadas: Apple Silicon M2/M3/M4 base para nvfp4; Mac con 32 GB o GPU Linux con 16 GB o más de VRAM para mxfp8; Mac Studio M4 Max (546 GB/s) para enjambres.
- Cabe en GPU de consumo: sí, en Macs de 16-24 GB con la variante nvfp4 o con base MLX 4-bit más LoRA.
- Opciones de despliegue: Ollama (`marked/ailang-gemma-4-12b`), MLX (`mlx-lm >= 0.32.2`), transformers con safetensors, servidor compatible con OpenAI en MLX.
- Latencia y throughput: 48,9 tok/s en M4 Max con nvfp4; 33,5 tok/s con mxfp8; 5,2-9,5 tok/s en M2 base; 76-178 tok/s agregados en enjambre de 4-8 workers.
- Nota de descarga: usar `HF_HUB_DISABLE_XET=1` si el CDN Xet de Hugging Face se bloquea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AILANG 12B (Sunholo) | ~12B | 131k (16k por defecto) | Código AILANG verificado con Z3 | Apache 2.0 | Hugging Face, Ollama, MLX |
| Gemma 4 12B IT (Google) | ~12B | 131k | Multimodal generalista | Gemma license | Hugging Face |
| Modelos 12B generalistas sin ajuste AILANG | ~12B | variable | Código general | variable | variable |

La comparación con alternativas específicas de código verificable no está disponible en la información proporcionada; el modelo base Gemma 4 12B IT no incluye el ajuste en AILANG ni los hábitos de autodescubrimiento descritos.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se documenta soporte multilingüe.
- El modo thinking es obligatorio: ejecutar con `enable_thinking=false` omite la etiqueta think y saca al modelo de distribución, degradando la calidad.
- Depende de un prompt de sistema específico (`ft-compact-v1`, ~2k tokens) y de parámetros de muestreo concretos (temperatura 1, top_k 64, top_p 0,95); desviarse puede reducir el rendimiento.
- Riesgo de alucinación de funciones de biblioteca si no se permite el autodescubrimiento mediante `ailang docs`.
- El modelo está especializado en AILANG; su utilidad fuera de ese lenguaje no está documentada.
- La licencia Apache 2.0 permite uso comercial, pero Gemma es una marca registrada de Google LLC y el modelo base está sujeto a los términos de Google.
- La variante mxfp8 hace swap en escritorios de 24 GB; conviene usar nvfp4 en esos equipos.
- El repositorio ocupa 48,8 GB, lo que exige espacio de disco considerable para la descarga completa.

## Enlaces

- Hugging Face: https://huggingface.co/Sunholo/ailang-gemma-4-12b
- AILANG: https://ailang.sunholo.com
- Ollama (calidad): https://ollama.com/marked/ailang-gemma-4-12b
- Ollama (nvfp4): https://ollama.com/marked/ailang-gemma-4-12b:nvfp4
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Variante MLX 4-bit: https://huggingface.co/Sunholo/ailang-gemma-4-12b-mlx-4bit
