# SJTU-DAI-Sys/Qwen3-4B-DFlux

## Resumen

Qwen3-4B-DFlux es un modelo borrador (draft model) de decodificacion especulativa desarrollado por SJTU-DAI-Sys para acelerar la inferencia de Qwen/Qwen3-4B. No es un modelo generativo autonomo: se usa junto al modelo objetivo Qwen3-4B, con el que comparte embeddings y cabeza de salida, y su funcion es proponer bloques de tokens candidatos que el modelo objetivo verifica mediante rejection sampling. La arquitectura DFlux combina un backbone hibrido SWA-GQA (4 capas de sliding-window attention seguidas de 1 capa de atencion completa GQA) con convolucion agrupada local por bloque, un modulo R-Corrector que calcula correcciones residuales paralelas sobre los 16 candidatos mas probables y una supervision jerarquica que optimiza directamente la longitud de aceptacion por bloque.

El checkpoint se entrena con el framework LEGOSpec (paper arXiv:2611.33004) sobre 1,4 millones de muestras procedentes de Open-PerfectBlend (900K), Nemotron-Post-Training-Dataset-v2 (300K) y WildChat (200K), con respuestas regeneradas por Qwen3-4B a temperatura 1. Su relevancia practica es el ahorro de latencia en despliegues de Qwen3-4B: segun la model card, alcanza una longitud media de aceptacion (tau) de 4,03 en Alpaca y 4,08 en SWE-bench con tamano de bloque 8, frente a valores de 3,2-3,6 de los borradores comparables.

El modelo pesa 632 millones de parametros en safetensors (2,5 GB de repositorio), esta publicado bajo licencia Apache 2.0 y se distribuye como complemento del ecosistema LEGOSpec, que incluye scripts de servicio en SGLang. No sustituye a Qwen3-4B ni genera texto por si solo sin el modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlux: backbone hibrido SWA-GQA (4 capas sliding-window attention + 1 capa GQA full-attention) con convolucion agrupada local por bloque; R-Corrector sobre top-16 candidatos |
| Parametros totales | 632.360.192 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; evaluado con entradas de 32K-64K tokens en benchmarks de contexto largo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (heredados de Qwen3-4B, no declarados en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DFlux es una arquitectura de borrador especulativo disenada para equilibrar rendimiento general y contexto largo. El backbone alterna capas de sliding-window attention (SWA) con capas de atencion completa GQA en una proporcion 4:1, y cada capa incorpora una convolucion agrupada local por bloque que preserva dependencias dentro del bloque tanto en contextos cortos como largos, acotando el crecimiento de la cache KV historica. Sobre la cabeza del modelo, el R-Corrector calcula correcciones residuales paralelas entre predecesor y sucesor sobre los 16 candidatos mas probables, manteniendo los logits completos del vocabulario base para preservar la distribucion exacta del modelo objetivo bajo rejection sampling. El entrenamiento es jerarquico: el backbone se entrena con KL forward para cobertura de candidatos y la salida final con la perdida D-PAL para optimizar directamente la longitud de aceptacion a nivel de bloque.

Los datos de entrenamiento suman 1,4 millones de muestras: 900K de Open-PerfectBlend, 300K de Nemotron-Post-Training-Dataset-v2 y 200K de WildChat. Los prompts se conservan y las respuestas se regeneran con Qwen/Qwen3-4B a T = 1. El entrenamiento dura 6 epocas sobre 16 GPU NVIDIA H800 con batch global 128, usando Adam (lr = 6e-4) y Muon (lr = 0.01). El checkpoint depende del modelo objetivo para embeddings compartidos, cabeza de salida y verificacion.

## Capacidades

- Generacion especulativa de tokens como borrador para Qwen3-4B: propone bloques de candidatos que el modelo objetivo verifica.
- Aceleracion de decodificacion con rejection sampling, preservando la distribucion exacta del modelo objetivo.
- Manejo de contexto largo: evaluado en LongBench-v2 (MD-QA, L-ICL, SD-QA) y SWE-bench con entradas de 32K-64K tokens.
- Rendimiento en tareas de codigo (MBPP, LCB, SWE), matematicas (GSM8K, MATH-500) y conversacion (MT-Bench, Alpaca) medido por longitud de aceptacion.
- Integracion con el framework LEGOSpec para generacion y servicio (incluye scripts para SGLang).
- No soporta tool calling, agentes ni vision de forma autonoma; esas capacidades dependen del modelo objetivo Qwen3-4B.
- Capacidades multilingues: no declaradas de forma especifica; dependen de Qwen3-4B.

## Casos de uso

- Aceleracion de inferencia de Qwen3-4B en produccion: desplegar el par draft + target con LEGOSpec para reducir la latencia por token mediante decodificacion especulativa con bloques de 8 tokens.
- Servicio de chat de baja latencia: usar el borrador en un endpoint de atencion conversacional donde Qwen3-4B responde en tiempo real y el borrador amortiza el coste por token generado.
- Generacion de codigo asistida: en pipelines de autocompletado o generacion de parches, el borrador mantiene una longitud de aceptacion de 5,74 en MBPP y 4,95 en LCB, lo que reduce el numero de pasos de verificacion.
- Razonamiento matematico por lotes: para tareas GSM8K y MATH-500 (tau de 6,47 y 6,35), el borrador acelera la generacion de cadenas de razonamiento largas donde la decodificacion autoregresiva es el cuello de botella.
- Procesamiento de documentos largos: con entradas de 32K-64K tokens en tareas de QA e ICL (MD-QA, L-ICL, SD-QA), el borrador acota la cache KV y mantiene aceptacion util para resumen y extraccion sobre documentos extensos.
- Agentes de codigo sobre repositorios: en SWE-bench el borrador alcanza tau de 4,08, adecuado para pipelines de reparacion de bugs donde el modelo objetivo itera sobre parches.
- Evaluacion y experimentation de tecnicas de decodificacion especulativa: el checkpoint sirve como referencia reproducible para comparar arquitecturas de borrador (DFlash, DFlash2, DSpark, DLite) bajo el mismo protocolo.

## Benchmarks y rendimiento

Longitud media de aceptacion (tau) a T = 1, tamano de bloque 8 (DFlash2 conserva su tamano nativo 9), longitud maxima de generacion 1.024 tokens, rejection sampling, media de 5 semillas aleatorias.

| Metodo | Alpaca | MT-Bench | GSM8K | MATH-500 | MBPP | LCB | MD-QA | L-ICL | SD-QA | SWE |
|---|---|---|---|---|---|---|---|---|---|---|
| DFlash | 3,23 | 3,75 | 5,63 | 5,32 | 4,77 | 3,97 | 2,14 | 2,52 | 2,50 | 1,58 |
| DFlash2 | 3,25 | 3,88 | 5,87 | 5,64 | 4,83 | 3,89 | 3,12 | 3,45 | 3,17 | 2,96 |
| DSpark | 3,57 | 3,89 | 6,04 | 5,61 | 5,12 | 4,30 | 2,42 | 2,75 | 2,67 | 2,24 |
| DLite | 3,56 | 3,88 | 6,12 | 5,98 | 5,14 | 4,04 | 2,74 | 3,11 | 2,98 | 3,03 |
| DFlux (este modelo) | 4,03 | 4,39 | 6,47 | 6,35 | 5,74 | 4,95 | 3,60 | 3,81 | 3,63 | 4,08 |

No se han publicado en la informacion disponible resultados de benchmarks de calidad generativa (MMLU, HumanEval, GSM8K en exactitud) para este checkpoint, ya que se trata de un modelo borrador y no de un generador autonomo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,5 GB en safetensors; en bfloat16 requiere aproximadamente 1,3 GB de pesos, mas la cache KV del modelo objetivo Qwen3-4B (que domina el consumo).
- GPU recomendadas: el entrenamiento se realizo en 16 NVIDIA H800; para inferencia basta con una GPU con suficiente memoria para el par draft + target, como A100, H100 o L40S.
- Cabe en GPU de consumo: si, el borrador por si solo cabe en RTX 4090, RTX 3090 o similares; el conjunto con Qwen3-4B en bfloat16 requiere aproximadamente 9-10 GB, viable en RTX 4090 (24 GB) y ajustado en GPUs de 12-16 GB.
- Opciones de despliegue: LEGOSpec (generacion via `spec_generate`), con scripts de servicio en SGLang; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles de forma directa; la ganancia depende de la longitud de aceptacion medida (tau entre 3,6 y 6,5 segun tarea), que reduce el numero de pasos de verificacion del modelo objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tau medio (Alpaca/SWE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-DFlux | 632 M | no disponible (evaluado a 32K-64K) | 4,03 / 4,08 | apache-2.0 | Hugging Face |
| DFlash2 | no disponible | no disponible | 3,25 / 2,96 | no disponible | no disponible |
| DSpark | no disponible | no disponible | 3,57 / 2,24 | no disponible | no disponible |
| DLite | no disponible | no disponible | 3,56 / 3,03 | no disponible | no disponible |

Los modelos comparables son otros borradores especulativos para Qwen3-4B evaluados bajo el mismo protocolo; no se dispone de sus parametros, contexto ni licencia en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen/Qwen3-4B para embeddings compartidos, cabeza de salida y verificacion; sin el modelo objetivo no genera texto util.
- Dependencia del framework LEGOSpec: la generacion y el servicio requieren esta libreria y sus scripts; no hay soporte documentado para otros runners.
- Sesgos conocidos: no documentados de forma especifica; al heredar la distribucion de Qwen3-4B y entrenarse con WildChat, puede reflejar sesgos del corpus conversacional.
- Riesgo de alucinacion: el rejection sampling preserva la distribucion del modelo objetivo, por lo que el borrador no introduce alucinaciones adicionales, pero tampoco las corrige.
- Limitaciones de contexto o idioma: la model card no declara idiomas soportados ni una longitud de contexto nominal; el rendimiento en contexto largo se ha medido hasta 64K tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso combinado con Qwen3-4B queda sujeto a la licencia de este ultimo.
- Caveat para produccion: la ganancia real depende del hardware, del tamano de bloque y de la temperatura; los valores de tau publicados son a T = 1 y con rejection sampling, por lo que el speedup efectivo puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/SJTU-DAI-Sys/Qwen3-4B-DFlux
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Paper LEGOSpec: https://arxiv.org/abs/2611.33004
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
