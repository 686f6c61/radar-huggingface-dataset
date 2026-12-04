# vcruz305/MiniCPM5-15B-A2.5B-SAGE-REXL3-2.86bpw

## Resumen

MiniCPM5-15B-A2.5B-SAGE-REXL3-2.86bpw es una cuantización de tipo EXL3/REXL3 del modelo `openbmb/MiniCPM5-15B-A2.5B`, un transformer de mezcla de expertos (MoE) disperso desarrollado por OpenBMB dentro de la familia MiniCPM5. El checkpoint original cuenta con 15.000 millones de parámetros totales y 2.500 millones activos por token, lo que lo posiciona como una opción orientada a agentes que se ejecutan en dispositivo (movil y PC). Esta versión concreta, publicada por el usuario vcruz305, comprime los pesos a 2,86 bits por peso mediante un método de cuantización de precisión mixta llamado SAGE, cuyo algoritmo no está publicado.

El resultado es un paquete de un único shard de 5,99 GB (5,58 GiB) que cabe en GPUs de consumo desde 8 GB de VRAM, manteniendo la ventana de contexto nativa de 524.288 tokens (512K) del modelo original. La cuantización reporta una concordancia top-1 del 92,87% y una divergencia KL media de 0,0341 frente al checkpoint fuente, lo que la sitúa como una alternativa de bajo coste de memoria para despliegue local.

Su relevancia actual radica en la combinación de contexto extremadamente largo, arquitectura MoE eficiente en cómputo y un footprint reducido que permite ejecutar un modelo de 15B en hardware modesto mediante la librería exllamav3, con soporte opcional de decodificación especulativa a través de un draft pack complementario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (MoE disperso, 28 capas: 1 densa + 27 sparse, 160 expertos enrutados top-16 + 1 experto compartido, gated GQA) |
| Parametros totales | 15.000 millones (modelo base); 2.994.190.560 tensores en safetensors del repo cuantizado |
| Parametros activos | 2.500 millones (2,5B) por token |
| Longitud de contexto | 524.288 tokens (512K nativo) |
| Tipos de cuantizacion | EXL3 / REXL3 a 2,86 bits por peso (metodo SAGE, no publicado); draft pack complementario a 4,12 bpw y 3,17 bpw |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, un unico shard `model-00001-of-00001.safetensors`), cargable con exllamav3 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de 28 capas con una capa densa inicial y 27 capas sparse. Cada capa sparse enruta tokens hacia 160 expertos con seleccion top-16, mas un experto compartido siempre activo, y emplea atención de tipo gated GQA. Esta configuración permite que, pese a tener 15B parámetros totales, solo se activen 2,5B por token, reduciendo el coste computacional de la inferencia. El modelo base incorpora entrenamiento nativo de prefetch-routing (construido sobre LES 1.0), que mejora la precisión de predicción de expertos en aproximadamente un 11% de media, lo que facilita la carga eficiente de expertos en memoria durante la decodificación en dispositivo.

Los detalles concretos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no se especifican en la información disponible. La cuantización SAGE aplicada en este checkpoint modifica únicamente la precisión numérica de los tensores de pesos; los pesos, tokenizador, plantilla de chat y definiciones de arquitectura provienen íntegramente del release de OpenBMB. Los tensores EXL3 utilizan distintos valores de `K` por tensor, y los kernels leen ese valor directamente del trellis en tiempo de carga, lo que permite precisiones mixtas dentro del mismo paquete.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Capacidades de agente de trabajo y de agente de programación, compatible con arneses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Razonamiento multi-paso orientado a tareas de agente en local.
- Soporte multilingüe (inglés, chino y otros idiomas).
- Inferencia en dispositivo (móvil y PC) con datos privados que permanecen en el propio dispositivo.
- Contexto largo de hasta 512K tokens para conversaciones y documentos extensos.
- Decodificación especulativa opcional mediante el draft pack DSpark complementario.
- No se dispone de información sobre soporte explícito de tool calling, visión o audio en los datos proporcionados.

## Casos de uso

- Agentes de programación en local: el modelo está diseñado para integrarse en arneses de código (Codex, Claude Code) y ejecutar tareas de edición y generación de código sin enviar datos a la nube, gracias a sus 2,5B parámetros activos y su footprint de 5,58 GiB.
- Asistentes personales en dispositivo: con 30 tokens/s en un iPhone 18 Pro Max usando unos 3 GB de memoria (modelo base), permite desplegar asistentes conversacionales que mantienen la privacidad del usuario.
- Análisis de documentos largos: la ventana de 512K tokens permite procesar libros completos, expedientes o bases de código extensas en una sola pasada, con un coste de caché KV Q4 de 8.064 B/token.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad multilingüe, desplegables en una GPU de 16 GB con contexto completo.
- Procesamiento por lotes en GPU de consumo: con 8 GB de VRAM se puede ejecutar el modelo con aproximadamente 110K tokens de contexto (sin draft), adecuado para tareas de resumen y extracción en máquinas modestas.
- Investigación y evaluación de cuantizaciones: sirve como caso de estudio de cuantización de precisión mixta a 2,86 bpw con métricas de fidelidad reportadas (top-1 agreement y KLD), útil para comparar métodos de compresión.
- Prototipado de agentes con decodificación especulativa: el draft pack DSpark permite acelerar la generación en entornos con VRAM suficiente (12 GB o más) manteniendo contexto completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente reporta métricas de fidelidad de la cuantización frente al checkpoint fuente:

| Metrica | Valor |
|---|---|
| Top-1 Agreement (greedy, logits float64, vocabulario completo) | 92,87% |
| Mean KLD frente a `openbmb/MiniCPM5-15B-A2.5B` | 0,0341 |

La model card del modelo base afirma que es "el LLM con mejor rendimiento por debajo de 20B", pero el texto disponible está truncado y no incluye cifras concretas de benchmarks.

## Requisitos de hardware

- VRAM de pesos: 5,58 GiB (5,99 GB) residentes en dispositivo, en un único shard.
- Caché KV Q4 paginada: 8.064 B/token en las 28 capas; 9.504 B/token si se empareja con el draft especulativo de 5 capas (+0,30 GiB de pesos del draft). Se suman unos 1,5 GiB de scratch en tiempo de ejecución.
- GPU de 8 GB: contexto máximo estimado de ~110K tokens sin draft y ~60K con draft; no cabe el contexto completo de 512K (requeriría ~11,3–12,4 GiB).
- GPU de 12 GB: contexto completo de 262K con draft o hasta ~512K sin draft; 512K completo requiere ~11,3 GiB sin draft y ~12,4 GiB con draft.
- GPU de 16 GB: contexto completo de 512K tanto sin draft como con draft.
- GPU de 24 GB o más (y 1x DGX Spark): contexto completo de 512K con caché KV en Q4 (~11,3–12,4 GiB), Q8 (~15,1–16,8 GiB) o BF16 (~21,1–24,1 GiB).
- Cabe en GPUs de consumo desde 8 GB de VRAM.
- Despliegue: librería exllamav3 (carga mediante `Model.from_directory`, `Config.from_model`, `Cache` y `Tokenizer`). No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI para este formato EXL3.
- Latencia y throughput: en el modelo base se reportan 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de uso. No se aportan cifras de throughput para esta cuantización en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia estructural, el propio modelo base `openbmb/MiniCPM5-15B-A2.5B` (sin cuantizar) es la alternativa directa: misma arquitectura, mismo contexto de 512K y misma licencia Apache 2.0, pero con pesos en mayor precisión y mayor footprint de memoria. La model card menciona comparaciones con modelos de la familia Qwen por debajo de 20B, pero el texto está truncado y no incluye cifras verificables.

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-SAGE-REXL3-2.86bpw (esta ficha) | 15B / 2,5B | 512K | Apache 2.0 | safetensors EXL3 (2,86 bpw) |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B / 2,5B | 512K | Apache 2.0 | safetensors (precisión original) |
| Alternativas de menos de 20B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El método de cuantización SAGE no está publicado, lo que dificulta la reproducibilidad y la auditoría del proceso de compresión.
- La cuantización introduce degradación numérica: la concordancia top-1 es del 92,87%, por lo que aproximadamente un 7% de las predicciones greedy difieren del modelo fuente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- El texto de la model card del modelo base está truncado, por lo que no se pueden verificar afirmaciones de rendimiento ni detalles de entrenamiento.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación específico ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El formato EXL3 requiere la librería exllamav3; no es directamente compatible con otros runners sin conversión.
- El contexto completo de 512K no cabe en GPUs de 8 GB y requiere al menos 12–16 GB según se use o no el draft especulativo.
- El soporte de idiomas se limita principalmente a inglés y chino, con cobertura multilingüe no detallada.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/vcruz305/MiniCPM5-15B-A2.5B-SAGE-REXL3-2.86bpw
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Draft pack especulativo DSpark: https://huggingface.co/vcruz305/MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3
- Informe técnico MiniCPM (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Referencia arXiv 2602.09003: https://arxiv.org/abs/2602.09003
- Repositorio GitHub de OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Model card en chino del modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/main/README-cn.md
