# strayaway/Qwen4-35B-A3B-Ukrainian-LoRA

## Resumen

Qwen4-35B-A3B-Ukrainian-LoRA es un adaptador LoRA publicado por el usuario strayaway sobre el modelo base Qwen/Qwen4-35B-A3B, orientado a mejorar la calidad del ucraniano generado. El adaptador corrige problemas concretos del modelo base: palabras escritas a medias en alfabeto latino, caracteres chinos insertados en mitad de frases, calcos lingüísticos y respuestas excesivamente largas o que no respetan el formato solicitado.

El modelo base es un MoE (Mixture of Experts) de 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del identificador, con soporte de decodificación especulativa mediante una cabeza MTP (multi-token prediction). El adaptador no modifica esa cabeza, por lo que la decodificación especulativa sigue operativa.

Es relevante porque demuestra un patrón de bajo coste para adaptar modelos multilingües grandes a un idioma concreto: un LoRA de unos 40 MB (repo de 0,1 GB en total, incluyendo los GGUF del adaptador) mejora la naturalidad del ucraniano en 43 de 56 respuestas en comparación ciega, sin degradar el conocimiento ni el rendimiento en inglés y código. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE; el modelo base Qwen4-35B-A3B es MoE con cabeza MTP |
| Parametros totales | 35B en el modelo base (el adaptador añade ~40 MB, no se detalla el número de parámetros del LoRA); recuento sin verificar |
| Parametros activos | 3B en el modelo base (según nomenclatura A3B; no verificado) |
| Longitud de contexto | 32.768 tokens en el ejemplo de uso con llama-server (`-c 32768`) |
| Tipos de cuantizacion | El adaptador se distribuye en F16 GGUF; el modelo base en GGUF de Unsloth: UD-IQ4_XS (32,0 GB), UD-IQ3_S (29,8 GB), UD-Q4_K_XL y GGUF estándar generados con convert_hf_to_gguf.py |
| Idiomas soportados | Ucraniano (uk) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json), GGUF (variante unsloth y estándar) |

## Arquitectura y entrenamiento

El artefacto principal es un adaptador LoRA (Liberia PEFT) que se aplica sobre Qwen/Qwen4-35B-A3B, un modelo MoE de 35B parámetros totales y 3B activos con cabeza MTP para decodificación especulativa. El adaptador no toca la cabeza MTP, lo que permite mantener la decodificación especulativa con borrador 2 del modelo base al cargarlo en llama.cpp.

No se publica información sobre el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO. La model card describe el objetivo como calidad lingüística, no mejora de conocimiento: el adaptador fue entrenado para reducir palabras híbridas latino/ucraniano, evitar caracteres chinos, suprimir calcos (*являється*, *на протязі*, *приймати участь*) y ajustar la longitud y el formato de las respuestas. Se mantiene el comportamiento en inglés y código, con una excepción en código documentada en la sección de limitaciones del autor. También se publica una versión fusionada (LoRA integrado en UD-Q4_K_XL, conservando MTP) en el repo strayaway/Qwen4-35B-A3B-Ukrainian-GGUF.

## Capacidades

- Generación de texto en ucraniano e inglés con mayor naturalidad que el modelo base: corrección de palabras a medio latinizar, eliminación de caracteres chinos y supresión de calcos.
- Razonamiento y conocimiento general al nivel del modelo base (el adaptador no añade conocimiento).
- Programación y matemáticas: el comportamiento en código y matemáticas se mantiene; el autor recomienda activar el modo thinking para programar.
- Soporte de decodificación especulativa mediante la cabeza MTP del modelo base.
- Control de formato y longitud de respuestas: 1 respuesta truncada por el límite de 1024 tokens de 42, frente a 7 en el base.
- Procesamiento de textos largos (5 de 5 sin truncar a 4096 tokens, frente a 2 en el base).
- Multilingüe limitado a ucraniano e inglés según la model card.
- Compatibilidad con llama.cpp y servidor llama-server con plantilla Jinja (`--jinja`).

## Casos de uso

- Atención al cliente en ucraniano: el adaptador está entrenado para responder mensajes cotidianos con formato y longitud controlados, lo que reduce respuestas truncadas o demasiado extensas en conversaciones multi-turno con 32K de contexto.
- Reescritura y corrección de texto: eliminación de calcos y palabras híbridas en textos ucranianos de más de 1000 palabras (5 textos de 1000+ palabras sin truncar a 4096 tokens).
- Generación de documentación y explicaciones técnicas en ucraniano: 24 de 26 respuestas sin errores detectados por el verificador automático, frente a 17 del base.
- Despliegue en hardware limitado: con la cuantización UD-IQ3_S (29,8 GB) y el adaptador (~40 MB) se obtienen ~25 tokens/s en prosa ucraniana sobre una iGPU Radeon 780M con DDR5-5600 y Vulkan, y ~35 tokens/s en código/matemáticas en inglés.
- Asistentes de código con salida en inglés: el adaptador mantiene el comportamiento en inglés, código y matemáticas, con ~35 tok/s en UD-IQ3_S.
- Localización de contenido: sustitución de un modelo base que genera caracteres chinos en mitad de frases ucranianas por uno limpio, sin necesidad de reentrenar el modelo completo.
- Servidor de inferencia con decodificación especulativa: integrar el LoRA en llama-server conservando el borrador MTP del base (~3% de coste de decode por el adaptador, ~7% total en prosa ucraniana por peor aceptación del MTP).
- Evaluación y filtrado de calidad lingüística: el tautológico verificador automático del autor (listas de errores) puede reutilizarse como test de regresión en pipelines de evaluación.

## Benchmarks y rendimiento

Todas las comparativas son base frente a base + LoRA sobre la misma cuantización, en llama.cpp, con temperatura 0 y thinking desactivado.

### UD-IQ4_XS

| Métrica | Base | v1.0 |
|---|---:|---:|
| Respuestas en ucraniano sin error detectado (26 prompts, verificador automático) | 17 | **24** |
| Palabras rotas (medio latín o chino) en 26 respuestas + 5 textos largos | 8 | **0** |
| Respuestas cortadas por límite de 1024 tokens (42 prompts) | 7 | **1** |
| Textos largos cortados por límite de 4096 tokens (5 prompts) | 2 | **0** |
| Global-MMLU ucraniano (200 muestras) | 64,5% | 65,0% |

### Comparativa ciega A/B sobre 31 respuestas en ucraniano (UD-IQ4_XS)

Jueces: Claude Opus 5.6 y GPT-6.3 Astra, cada uno dos veces con A/B intercambiados. Celdas en formato v1.0 / base / empate.

| Criterio | Opus 5.6 | Opus 5.6 (intercambiado) | GPT-6.3 Astra | GPT-6.3 Astra (intercambiado) |
|---|---:|---:|---:|---:|
| Ucraniano natural | **21** / 2 / 8 | **24** / 3 / 4 | **23** / 6 / 2 | **23** / 4 / 4 |
| Global | **21** / 9 / 1 | **21** / 9 / 1 | **18** / 11 / 2 | **18** / 11 / 2 |
| Calidad de contenido | 15 / 10 / 6 | 13 / 10 / 8 | 14 / 12 / 5 | 13 / 12 / 6 |

### Comparativa ciega con juez LLM (UD-IQ3_S)

56 prompts en ucraniano (reescritura de calcos, explicaciones técnicas, mensajes cotidianos, preguntas abiertas, textos de 1000+ palabras), juzgados por Gemini antes de desvelar la identidad. En la model card solo aparecen publicadas las filas de Global, Ucraniano natural y Calidad de contenido.

| Criterio | v1.0 | Base | Empate |
|---|---:|---:|---:|
| Global | **38** | 17 | 1 |
| Ucraniano natural | **43** | 6 | 7 |
| Calidad de contenido | 23 | 23 | 10 |

## Requisitos de hardware

- VRAM estimada: no es el adaptador (~40 MB) lo que domina, sino el modelo base. Con UD-IQ4_XS el base pesa 32,0 GB; con UD-IQ3_S, 29,8 GB. La VRAM necesaria debe cubrir esos pesos más la caché KV para 32K de contexto; no se publica una cifra exacta de VRAM total.
- GPUs recomendadas: no se indican GPUs dedicadas en la model card.
- GPU de consumo: en la model card se reporta funcionamiento en una iGPU integrada (Radeon 780M, DDR5-5600, llama.cpp con Vulkan), es decir, el modelo puede ejecutarse sin GPU dedicada a costa de ir por memoria del sistema.
- Opciones de despliegue: llama.cpp / llama-server con `--lora` y `--jinja`, o PEFT / transformers / Unsloth cargando el adaptador safetensors sobre Qwen/Qwen4-35B-A3B.
- Latencia y throughput: en el equipo de referencia (Radeon 780M, DDR5-5600, Vulkan, borrador MTP 2), ~25 tok/s en prosa ucraniana y ~35 tok/s en código y matemáticas en inglés con UD-IQ3_S; prefill de ~320 tok/s para 2–5K tokens. El adaptador cuesta ~3% de velocidad de decode y ~7% total en prosa ucraniana por menor aceptación del MTP; en inglés código/matemáticas la aceptación del MTP no cambia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ukrainian-LoRA (este) | LoRA sobre MoE | 35B totales / 3B activos en base | 32.768 tokens (ejemplo) | Apache 2.0 | HF, 109 descargas | Mejora ucraniano en 43/56 comparativas ciegas |
| Qwen4-35B-A3B (base) | MoE | 35B / 3B | no disponible en esta ficha | Apache 2.0 | HF | Base de la comparación; palabras híbridas y caracteres chinos en ucraniano |
| Qwen4-35B-A3B-Ukrainian-GGUF (fusión del autor) | MoE fusionado (LoRA integrado) | 35B / 3B | no disponible | Apache 2.0 | HF | Variante UD-Q4_K_XL con MTP conservado; no se han publicado benchmarks separados |

No hay disponibles en la información proporcionada otras alternativas comparables de adaptación al ucraniano.

## Limitaciones y advertencias

- El adaptador no añade conocimiento: el nivel de conocimiento es el del modelo base.
- En código y programación el autor indica una excepción al mantenimiento del comportamiento; recomienda activar el modo thinking para programar.
- Los errores de palabras híbridas y caracteres chinos se reducen, pero no desaparecen por completo (según el propio autor, "no es cero").
- El verificador automático solo detecta errores de su lista; no mide naturalidad del texto.
- Las muestras de evaluación son pequeñas (26, 31, 42, 56 prompts; Global-MMLU con 200 muestras), por lo que los datos tienen ruido estadístico.
- Las respuestas con el LoRA son aproximadamente la mitad de largas que las del base, lo que también deja menos espacio para errores de palabras rotas: la métrica de palabras rotas está parcialmente confundida con la longitud.
- En la comparativa ciega de Opus 5.6 y GPT-6.3 Astra, la preferencia global es más débil que la preferencia de naturalidad y no es significativa para GPT-6.3 Astra; la calidad de contenido está a la par.
- El modelo base más a menudo añade detalle técnico extra (tablas, comandos) que el adaptador.
- Los resultados de código y matemáticas se ejecutaron en UD-IQ3_S y no se repitieron en UD-IQ4_XS.
- La variante GGUF estándar (convert_hf_to_gguf.py) no fue probada; todos los resultados usan la variante de Unsloth.
- El recuento de parámetros está sin verificar: no se deben inferir tamaños de pesos ni VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador hereda las limitaciones del modelo base Qwen/Qwen4-35B-A3B, cuyos términos no se detallan en la información disponible.
- Con 109 descargas y 0 likes, el modelo tiene validación muy limitada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/strayaway/Qwen4-35B-A3B-Ukrainian-LoRA
- Versión fusionada GGUF: https://huggingface.co/strayaway/Qwen4-35B-A3B-Ukrainian-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
