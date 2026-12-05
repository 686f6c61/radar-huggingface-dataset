# zviratko/Qwen3.8-Flash-Next-oQ4h-mtp-plefp8

## Resumen

Qwen3.8-Flash-Next-oQ4h-mtp-plefp8 es una cuantizacion mixta de precisión del modelo experimental Qwen/Qwen3.8-Flash-Next, publicada por el usuario zviratko. El modelo base es un avance de la arquitectura que Qwen prepara para su próxima generación (Qwen4): un modelo de lenguaje y visión con mezcla de expertos (MoE) de 125B parámetros totales y 6B activados, complementado con una tabla de embeddings de n-gramas de 51B parámetros y un módulo de predicción multi-token (MTP) de 4B. La arquitectura combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual).

Esta variante concreta aplica la cuantizacion oQh de oQ (omlx), un esquema de precisión mixta que almacena las proyecciones de los expertos enrutados como códigos enteros sobre una rotación Hadamard con signo por bloques de 128 pesos. El checkpoint resultante ocupa 100,18 GiB con una media efectiva de 4,781 bits por peso, manteniendo atención, expertos compartidos, embeddings, cabeza de salida y cabeza MTP en grupos afines de mayor precisión.

La relevancia de esta ficha radica en que documenta una de las primeras cuantizaciones públicas de la arquitectura Qwen4 experimental y en que incluye un transplante de tabla PLE en FP8 que el propio autor describe como experimental y potencialmente inestable. No es un modelo para producción sin validación previa: el autor advierte explícitamente que "funciona a primera vista y las salidas son coherentes, pero úsalo bajo tu propio riesgo".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-language con Gated DeltaNet, Qwen Sparse Attention (QSA), Gated Residual, n-gram embedding y módulo MTP |
| Parametros totales | 180.000B lógicos en el checkpoint (125.744B backbone + 51.200B n-gram + 0.449B visión + 2.607B MTP); 77.108.737.939 según safetensors |
| Parametros activos | 6B (según model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh 4-bit y 5-bit grupo 128, affine 4-bit grupo 64, affine 8-bit grupos 128 y 64, BF16, n-gram affine 4-bit grupo 32; media 4,781 bits/peso |
| Idiomas soportados | no disponible (la model card menciona prompts en 7 idiomas para evaluación KL, sin listarlos) |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors en formato MLX (oQh), requiere oMLX 0.8.0 o superior |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un MoE vision-language con 125B parámetros en el backbone y 6B activados por token. La arquitectura sustituye la atención estándar por una combinación de Gated DeltaNet (atención lineal con estado recurrente) y Qwen Sparse Attention, e incorpora flujos residuales con compuertas. Además del backbone incluye un codificador de visión de 0,449B parámetros, una tabla de embeddings de n-gramas de 51,2B parámetros y una cabeza de predicción multi-token (MTP) de 2,607B parámetros que permite decodificación especulativa.

Esta versión concreta no ha sido reentrenada: es una cuantizacion del checkpoint base. El proceso oQh sustituye las proyecciones de los expertos enrutados por códigos enteros sobre una rotación Hadamard con signo, con un grupo de 128 pesos compartiendo escala y offset; el planificador de cuantizacion reinvierte los bytes ahorrados en bits adicionales para los tensores más sensibles. La model card reporta divergencia KL frente al modelo FP8 original: 0,029 en FLORES+, 0,018 en Aya y 0,058 en código Python para el nivel oQ4, con mejoras del 15 %, 3 % y 12 % respectivamente frente al esquema oQe del mismo tamaño. Adicionalmente, el autor ha transplantado una tabla PLE en FP8, modificación que describe como experimental y no validada en profundidad. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en lenguaje natural.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) mediante el codificador de visión integrado.
- Generación de código: la model card reporta 95,1 % en HumanEval completo (156/164).
- Razonamiento de conocimiento general y profesional: 85,3 % en MMLU y 74,3 % en MMLU-Pro sobre muestras de 300 preguntas.
- Predicción multi-token (MTP) para decodificación especulativa y aceleración de inferencia.
- Capacidades multilingües: la evaluación KL usa prompts en 7 idiomas (FLORES+ y Aya), aunque no se listan explícitamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: la model card indica que las evaluaciones se ejecutaron con "Think: No", lo que sugiere que el modelo base soporta un modo de razonamiento, pero no se detalla su comportamiento en esta cuantizacion.

## Casos de uso

- Evaluación de arquitecturas Qwen4 experimentales: investigadores que quieran estudiar el comportamiento de Gated DeltaNet + QSA + MTP en un checkpoint cuantizado de 100 GiB sin necesidad de disponer de los 360 GB en BF16 del modelo original.
- Generación de código asistida en local sobre Apple Silicon: con 95,1 % en HumanEval y un tamaño de 100 GiB, puede ejecutarse en estaciones Mac Studio con memoria unificada alta para tareas de autocompletado y refactorización.
- Procesamiento de documentos con imagen y texto: el codificador de visión permite extraer información de capturas, diagramas o formularios combinándolos con instrucciones textuales en un mismo pipeline.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite medir aceleraciones de inferencia frente a decodificación autoregresiva clásica en el stack MLX.
- Investigación sobre cuantizacion de precisión mixta: sirve como referencia práctica del esquema oQh frente a oQe, con métricas KL publicadas por el autor para FLORES+, Aya y código.
- Pruebas de robustez de transplantes PLE: el propio autor lo plantea como banco de pruebas para validar la coherencia de una tabla PLE FP8 transplantada antes de adoptar la técnica en otros checkpoints.
- Evaluación comparativa de modelos MoE de gran tamaño en hardware de consumo: permite comparar la calidad de un MoE de 125B/6B activos frente a modelos densos de tamaño similar en el mismo equipo.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, ejecutados sin modo thinking:

| Benchmark | Muestras | Precisión | Correctas/Total | Tiempo (s) | Límite de tokens |
|---|---|---|---|---|---|
| MMLU | 300/14042 | 85,3 % | 256/300 | 201,2 | 128 |
| MMLU-Pro | 300/12032 | 74,3 % | 223/300 | 276,6 | 2048 |
| HumanEval | 164 (completo) | 95,1 % | 156/164 | 331,7 | 2048 |

En MMLU-Pro, 1 de 300 respuestas alcanzó el límite de tokens; la precisión sobre respuestas finalizadas fue del 74,6 % (n = 299). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 100,18 GiB para el checkpoint completo en oQ4h (68,13 GiB backbone + 29,80 GiB n-gram + 0,84 GiB visión + 1,41 GiB MTP), más overhead de activaciones y caché KV.
- El modelo requiere el runtime oMLX 0.8.0 o superior con soporte oQh; versiones anteriores no pueden cargarlo.
- Al ser un checkpoint MLX, está pensado para Apple Silicon con memoria unificada. No es directamente compatible con CUDA, vLLM, TGI, llama.cpp ni Ollama en su formato actual.
- GPU recomendadas: no aplica en el sentido tradicional; se requiere un Mac con memoria unificada superior a 100 GiB (por ejemplo, Mac Studio con M3 Ultra de 192 GB o 512 GB, o Mac Pro equivalente).
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en A100 de 80 GB en su formato actual; requeriría conversión y recuantizacion a otros formatos.
- Latencia y throughput: la model card reporta tiempos de ejecución de benchmarks (201 s para 300 preguntas MMLU con 128 tokens máximos; 331 s para HumanEval completo con 2048 tokens), pero no se especifica el hardware empleado, por lo que no se pueden extrapolar cifras de throughput fiables.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ4h-mtp-plefp8 (esta ficha) | 180B lógicos (125,7B backbone) | 6B | no disponible | Qwen Community 1.0 | MLX oQh safetensors | Hugging Face, 177 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | 125B backbone + 51B n-gram + 4B MTP | 6B | no disponible | Qwen Community 1.0 | safetensors BF16/FP8 | Hugging Face |
| Otras cuantizaciones oQ del mismo base (oQ2, oQ3, oQ4) | mismos | 6B | no disponible | Qwen Community 1.0 | MLX oQe/oQh | referenciadas en la model card |

No se dispone en la información proporcionada de comparaciones con modelos de otras familias (Llama, Mistral, DeepSeek) en el mismo rango de tamaño o tarea.

## Limitaciones y advertencias

- Modelo experimental: el autor advierte explícitamente que el transplante PLE en FP8 "funciona a primera vista" y que debe usarse "bajo tu propio riesgo". No hay garantías de estabilidad en producción.
- La cuantizacion introduce degradación medible: divergencia KL de 0,029 en FLORES+, 0,018 en Aya y 0,058 en código frente al modelo FP8 original en el nivel oQ4.
- Dependencia estricta de oMLX 0.8.0 o superior con soporte oQh; no es portable a otros runtimes sin conversión.
- Requiere más de 100 GiB de memoria unificada, lo que excluye prácticamente todo el hardware de consumo basado en GPU discreta.
- No se han publicado datos sobre sesgos, alucinación, comportamiento multilingüe detallado ni seguridad alineada en la información disponible.
- La licencia Qwen Community 1.0 puede imponer restricciones adicionales al uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar.
- El modelo base es una "preview experimental" de la arquitectura Qwen4; su API, comportamiento y soporte pueden cambiar sin previo aviso.
- El repositorio tiene 0 likes y 177 descargas, sin validación comunitaria independiente de los resultados reportados.
- No se especifica la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zviratko/Qwen3.8-Flash-Next-oQ4h-mtp-plefp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio oQ / omlx: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
- Licencia: archivo LICENSE dentro del repositorio de Hugging Face
