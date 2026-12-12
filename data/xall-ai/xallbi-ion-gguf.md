# Xall-AI/XaLLbi-IoN-GGUF

## Resumen

XaLLbi IoN es una cuantización GGUF de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por Xall-AI. Se trata de un transformer de arquitectura MoE (mixture of experts) con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según declara el autor. El modelo base es Qwen4-35B-A3B de Alibaba Qwen, y esta versión redistribuye los pesos en formato GGUF con cuantización IQ4_XS para los expertos enrutados, IQ4_NL para la tabla PLE (per-layer embeddings) y F16 para 190 tensores de atención, SSM y expertos compartidos.

La propuesta principal es ofrecer contexto nativo de 1.048.576 tokens (1M) en un archivo de 31,95 GB con precisión media de 4,53 bits por peso, evitando tensores de 1 y 2 bits. El autor declara telemetría verificada en una RTX 3070 Ti de 8 GB con 32 GB de RAM, alcanzando 14,5–20 tokens por segundo y una ventana de 1M tokens con 7.004 MiB de VRAM mediante la opción `--cpu-moe` de llama.cpp.

Es relevante para desarrolladores que necesitan ejecutar un MoE de gran tamaño en hardware de consumo, priorizando ventanas de contexto extremas para auditoría de repositorios y razonamiento arquitectónico. La licencia es Apache 2.0 y los idiomas declarados son inglés y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con componentes SSM y tabla PLE (per-layer embeddings) |
| Parametros totales | 56.376.690.560 (56,38B) |
| Parametros activos | ~3B por token (según model card) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | IQ4_XS (expertos enrutados), IQ4_NL (tabla PLE), F16 (190 tensores de atención/SSM/expertos compartidos), Q6_K (capa de salida); 0% tensores de 1–2 bits |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `xallbi-ion-IQ4_XS.gguf`, 31,95 GB, 4,53 bpw) |
| SHA-256 | 06f85e104c4e78a45efae82e36c42917c2c3a7aa227cfbe37eef904de8852804 |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos en el que solo una fracción de los parámetros se activa por token. La model card de esta cuantización menciona además componentes SSM (state space model) y una tabla PLE (per-layer embeddings) de 11,52 GB, lo que sugiere una arquitectura híbrida que combina atención, capas de estado y embeddings por capa. Los detalles exactos de la arquitectura interna del modelo base no están disponibles en la información proporcionada.

El autor declara haber aplicado un ajuste de seguridad a nivel de pesos mediante un LoRA bilingüe (inglés/ruso) con `r=32` y `alpha=64`, entrenado con DPO y NLL, horneado en las 190 matrices compartidas de atención, SSM y expertos compartidos. Los expertos enrutados (IQ4_XS) y la tabla PLE (IQ4_NL) se mantienen bit a bit idénticos. No se especifican el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF adicional más allá de este ajuste de seguridad.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento arquitectónico y depuración de código, según el enfoque declarado por el autor (auditoría de repositorios largos).
- Procesamiento de contexto extremadamente largo (hasta 1M tokens nativos), adecuado para repositorios completos o documentos masivos.
- Capacidad de codificación, indicada por la etiqueta `coding` y por la suite de ingeniería de 48 preguntas (46/48, 95,8%) reportada por el autor.
- Modo "0-think" (sin razonamiento explícito) mencionado en la telemetría: 18/24 respuestas rápidas en ese modo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Auditoría de repositorios completos: con 1M tokens de contexto nativo, el modelo puede ingerir un repositorio entero y responder preguntas sobre dependencias, patrones arquitectónicos o deuda técnica sin fragmentar el código en trozos.
- Depuración de código en local: el autor lo orienta a depuración y razonamiento arquitectónico; un desarrollador puede ejecutarlo en una estación con GPU de consumo y 32 GB de RAM usando `--cpu-moe` para descargar los expertos a CPU.
- Asistente de codificación en inglés o ruso: los idiomas declarados permiten usarlo en equipos bilingües sin depender de traducción intermedia.
- Análisis de documentación técnica extensa: contratos, especificaciones o manuales de cientos de miles de tokens caben en la ventana, permitiendo resúmenes y extracción de requisitos con contexto completo.
- Evaluación de seguridad alineada: el ajuste DPO+NLL bilingüe incorporado en los tensores compartidos está pensado para reducir respuestas inseguras en despliegues públicos, lo que facilita su uso en entornos con requisitos de moderación.
- Prototipado de pipelines de generación de texto con llama.cpp u Ollama: la integración directa con `ollama run hf.co/Xall-AI/XaLLbi-IoN-GGUF:IQ4_XS` y `llama-server` permite montar un endpoint compatible con la API de OpenAI en hardware modesto.
- Investigación sobre cuantización de MoE: el diseño con 0% de tensores de 1–2 bits y la separación entre expertos enrutados y tabla PLE sirve como caso de estudio para quienes investigan técnicas de cuantización mixta.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son la telemetría local del autor y una suite interna de 48 preguntas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | Resultado medido (RTX 3070 Ti 8 GB + 32 GB RAM) |
|---|---|
| Tamaño de archivo / precisión media | 31,95 GB (4,53 bpw, 56,38B totales, ~3B activos, 0% 1–2 bits) |
| Ventana de contexto nativa | 1.048.576 tokens (7.004 MiB VRAM, 890 MiB libres con `--cpu-moe`) |
| Velocidad de decodificación | 14,5–20 t/s (15–16 t/s con 32 GB RAM; hasta 20 t/s con 48–64 GB RAM) |
| Suite de ingeniería 48Q | 46/48 (95,8%); 23/24 en modo checked, 18/24 en modo fast 0-think |

## Requisitos de hardware

- VRAM estimada: 7.004 MiB para el contexto de 1M tokens con `--cpu-moe` en la configuración del autor; el archivo completo ocupa 31,95 GB, por lo que sin descarga a CPU se necesita una GPU con al menos 32 GB de VRAM.
- GPU recomendadas: RTX 3070 Ti 8 GB (verificada por el autor con `--cpu-moe` y 32 GB de RAM), RTX 4090 24 GB (suficiente para descargar parte de los expertos a CPU), A100 40/80 GB y H100 para despliegue completo en GPU.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o más siempre que se use `--cpu-moe` y se disponga de al menos 32 GB de RAM; el autor reporta hasta 20 t/s con 48–64 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/Xall-AI/XaLLbi-IoN-GGUF:IQ4_XS`), llama.cpp (`llama-server` con `-c 1048576 -ngl 16 --cpu-moe --fit off -fa on -ctk q4_0 -ctv q4_0`). No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: 14,5–20 t/s de decodificación según la telemetría del autor; no se reportan métricas de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XaLLbi IoN (este modelo) | 56,38B totales / ~3B activos | 1M nativo | IQ4_XS + IQ4_NL + F16 (4,53 bpw) | Apache 2.0 | GGUF en Hugging Face |
| XaLLbi CoM (Xall-AI) | MoE compacto (tamaño no disponible) | 512K / 1M | GGUF, 19,46 GB | Apache 2.0 | GGUF en Hugging Face |
| XaLLmi LeM 9B (Xall-AI) | 9B | 512K (YaRN) | GGUF, 5,64 GB | Apache 2.0 | GGUF en Hugging Face |
| XaLLmi HoM 9B (Xall-AI) | 9B | 256K | GGUF, 4,38 GB | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el ajuste de seguridad DPO+NLL declarado por el autor no sustituye una evaluación independiente de sesgos.
- Riesgo de alucinación: no cuantificado; el autor advierte que la recuperación de agujas en contextos de 512K–1M requiere benchmarks dedicados de recall que no se han publicado.
- Limitaciones de idioma: solo se declaran inglés y ruso; el rendimiento en castellano no está verificado.
- Limitaciones de contexto: aunque la ventana de 1M tokens está verificada en asignación de KV cache y generación, la calidad de recuperación en contextos ultra largos no está validada con benchmarks públicos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribución documentada en `NOTICE.md`; conviene revisar la procedencia del modelo base Qwen4-35B-A3B.
- Caveat de producción: la telemetría procede de un único host (RTX 3070 Ti 8 GB + 32 GB RAM) y de una suite interna de 48 preguntas; no hay validación independiente.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de adopción verificable por la comunidad.
- El uso de `--cpu-moe` implica que parte de los expertos se ejecutan en CPU, con el consiguiente impacto en latencia y throughput según la RAM disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xall-AI/XaLLbi-IoN-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo hermano XaLLmi LeM 9B: https://huggingface.co/Xall-AI/XaLLmi-LeM-9B-GGUF
- Modelo hermano XaLLmi HoM 9B: https://huggingface.co/Xall-AI/XaLLmi-HoM-9B-GGUF
- Modelo hermano XaLLbi CoM: https://huggingface.co/Xall-AI/XaLLbi-CoM-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
