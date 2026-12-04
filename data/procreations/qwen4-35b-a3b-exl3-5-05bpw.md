# ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw

## Resumen

Qwen4-35B-A3B-EXL3-5.05bpw es una cuantización de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario ProCreations. Se trata de una conversión al formato EXL3 (ExLlamaV3) a 5,05 bits por peso, pensada para ejecutar el modelo base en GPUs con menos VRAM que la versión BF16 (113,7 GB) o la FP8 oficial (60,2 GB). El resultado ocupa 46,25 GB en disco, incluyendo la tabla de embeddings n-gram PLE de 128 dimensiones cuantizada aparte a 8 bits.

El modelo base es un transformer de tipo MoE con 30 capas Gated DeltaNet y 10 capas Qwen Sparse Attention, 256 expertos enrutados con top-8, hyper-conexiones de 4 flujos y una tabla PLE n-gram de 128 dimensiones. Según los safetensors del repositorio, el checkpoint cuantizado contiene 12.681.027.200 parámetros, aunque la nomenclatura del modelo base indica 35B totales con 3B activos. La ficha se centra en la versión cuantizada y en su receta de calibración.

La relevancia de esta publicación está en su metodología: usa Hessians de Fisher/KL del lado de la salida (YAQA) y calibración multi-dominio con trazas auto-destiladas en BF16 para minimizar la divergencia KL de salida en lugar del error cuadrático medio sobre pesos. El resultado reportado es una KLD media de 0,01981 en cuatro dominios, inferior a la FP8 oficial (0,02188) y a la NVFP4 de RadixArk (0,04120), con un tamaño en disco un 23% menor que la FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, 256 expertos enrutados top-8, hyper-conexiones de 4 flujos, tabla PLE n-gram de 128 dimensiones |
| Parametros totales | 12.681.027.200 (según safetensors del checkpoint cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (según nomenclatura del modelo base A3B); no confirmado en la información disponible |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso configura cache de 65.536 tokens) |
| Tipos de cuantizacion | EXL3 a 5,05 bpw; tabla PLE n-gram a 8 bits; `lm_head` a 8 bits; protección de alta precisión en columna GDN/QSA, routers, expertos compartidos y hyper-conexiones |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, requiere ExLlamaV3) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización, no un modelo entrenado desde cero. El modelo base Qwen4-35B-A3B combina capas Gated DeltaNet (atención lineal con estado recurrente) y capas Qwen Sparse Attention, con 256 expertos enrutados activando top-8 por token, hyper-conexiones de 4 flujos y una tabla de embeddings n-gram PLE de 128 dimensiones. ExLlamaV3 `dev` incorpora soporte nativo para `Qwen4MoeForConditionalGeneration`, lo que permite cuantizar esta arquitectura híbrida sin reescribir capas.

La receta de cuantización emplea 260 tensores Hessianos de Fisher/KL del lado de la salida, calculados con `yaqa_hessians.py` (`-s out -r 96 -n 2`), de modo que la asignación de bits y la optimización del trellis minimizan la divergencia KL de la salida en lugar del MSE bruto de pesos. La calibración usa 300 secuencias empaquetadas de 2048 tokens (~614K tokens en total), con aproximadamente un 40% de trazas de razonamiento y código auto-destiladas en BF16 desde el propio modelo base y un 60% de corpus disjuntos de coding agéntico, ingeniería de software, razonamiento matemático e instruction-following. La tabla PLE n-gram se pre-cuantiza a 8 bits (`rfn=0.00434`).

## Capacidades

- Generación de texto y razonamiento multi-paso, heredadas del modelo base Qwen4-35B-A3B.
- Generación de código, incluyendo código Python ejecutable y tareas de coding agéntico (evaluadas en el suite de 48 prompts del autor).
- Razonamiento matemático con respuestas de entero exacto (12 prompts del suite de evaluación).
- Instruction-following general (8 prompts del suite).
- Manejo de contexto largo: la evaluación incluye un dominio de long context a 8K tokens; el ejemplo de uso configura cache de 65.536 tokens, aunque la ventana nativa del modelo base no se detalla en la información disponible.
- Capacidades agénticas: el dominio "agentic coding" forma parte de la evaluación y de la calibración.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de coding agéntico en producción: el checkpoint mantiene una KLD de 0,01125 en el dominio agentic coding frente a BF16, por lo que puede sustituir al modelo completo en pipelines de generación de parches y edición de repositorios donde la VRAM es limitada.
- Asistente de programación integrado en IDE: con 46,25 GB en disco y licencia Apache 2.0, es viable servirlo en una GPU de 48 GB o en dos de 24 GB, ofreciendo generación de código con una degradación KL de 0,01202 en coding.
- Razonamiento matemático verificado: la KLD de 0,00959 en math_reasoning y el suite de 12 problemas de entero exacto lo hacen adecuado para asistentes de resolución de problemas con comprobación automática.
- Atención al cliente con contexto largo: el dominio long context a 8K muestra una KLD de 0,00758, la más baja de todos los dominios evaluados, lo que permite gestionar conversaciones multi-turno extensas con degradación mínima.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de distintas recetas (YAQA vs MSE, calibración multi-dominio vs única) en la calidad final, dado que el autor publica variantes a 3,05, 4,5, 5,05 y 6,05 bpw.
- Inferencia local en estaciones de trabajo con ExLlamaV3: el formato EXL3 y el ejemplo de uso con `exllamav3` permiten levantar el modelo con cache configurable, útil para prototipado e investigación sin depender de infraestructura en la nube.
- Servicio de instruction-following general: con KLD de 0,04637 en general_if, es aceptable para tareas de formato y seguimiento de instrucciones donde no se requiere precisión máxima.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre un suite de 48 prompts verificables y KLD en cinco dominios frente a BF16:

| Checkpoint | Tamano | Agentic KLD | Coding KLD | Math KLD | General KLD | LongCtx 8K KLD | Media 4 dominios KLD | Precision 48 prompts | Longitud tokens vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (BF16 ref) | 113,7 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000x |
| Qwen4-35B-A3B-FP8 (oficial) | 60,2 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048x |
| RadixArk NVFP4 | 46,9 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042x |
| EXL3 3.05bpw | 33,00 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010x |
| EXL3 4.5bpw | 39,02 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) | 1,087x |
| **EXL3 5.05bpw** | **46,25 GB** | **0,01125** | **0,01202** | **0,00959** | **0,04637** | **0,00758** | **0,01981** | **56,25% (27/48)** | **1,026x** |
| EXL3 6.05bpw | 50,28 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051x |

Observaciones: la variante de 5,05 bpw supera a la FP8 oficial en KLD media (0,01981 frente a 0,02188) con un 23% menos de tamaño en disco. La precisión en el suite de 48 prompts es de 56,25%, inferior a la de BF16 (60,42%) y a la de 4,5 bpw (64,58%), aunque el autor no reporta intervalos de confianza ni repeticiones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 46,25 GB en disco; con overhead de cache KV y contexto, se recomienda un mínimo de 48 GB de VRAM para contexto corto y 64 GB o más para contextos largos.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB (ajustado), RTX 6000 Ada 48 GB. En configuraciones multi-GPU, dos RTX 4090 de 24 GB pueden alojar los pesos, aunque el reparto y el rendimiento dependen de ExLlamaV3.
- Cabe en GPU consumer: una RTX 4090 de 24 GB no es suficiente para los pesos completos; se requiere al menos una GPU de 48 GB o un setup multi-GPU.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3); el formato no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | KLD media (4 dominios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-5.05bpw | 35B totales / 3B activos (nomenclatura) | No disponible | 46,25 GB | 0,01981 | Apache 2.0 | Hugging Face (ProCreations) |
| Qwen4-35B-A3B-FP8 (oficial) | 35B / 3B | No disponible | 60,2 GB | 0,02188 | Apache 2.0 | Hugging Face (Qwen) |
| RadixArk NVFP4 | 35B / 3B | No disponible | 46,9 GB | 0,04120 | No disponible | Hugging Face (RadixArk) |
| Qwen4-35B-A3B-EXL3-4.5bpw | 35B / 3B | No disponible | 39,02 GB | 0,02174 | Apache 2.0 | Hugging Face (ProCreations) |

La comparativa se limita a las variantes del mismo modelo base publicadas en la model card. No se dispone de datos de benchmarks estándar ni de modelos competidores de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- La precisión en el suite de 48 prompts es del 56,25%, inferior a la de BF16 (60,42%) y a la de la variante de 4,5 bpw (64,58%); el autor no reporta desviaciones ni repeticiones, por lo que la diferencia puede no ser significativa.
- La KLD en el dominio general_if (0,04637) es la más alta de los cuatro dominios y supera ligeramente la de la FP8 oficial (0,04396), lo que sugiere mayor degradación en instruction-following general.
- La longitud media de salida es 1,026x la de BF16, lo que puede afectar a costes de inferencia y a la paridad en tareas con restricciones de longitud.
- El checkpoint solo es compatible con ExLlamaV3; no funciona con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; heredados del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.

## Enlaces

- Modelo cuantizado: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante EXL3 3.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Variante EXL3 4.5bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante EXL3 6.05bpw: no disponible en la información proporcionada
- FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8 (referenciado en la model card)
- NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4 (referenciado en la model card)
- ExLlamaV3: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
