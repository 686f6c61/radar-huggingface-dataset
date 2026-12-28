# strangecreator/Conductor-2665

## Resumen

Conductor-2665 es un fine-tune directo de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text, publicado por el usuario strangecreator bajo licencia Apache 2.0. El modelo parte del checkpoint base de Qwen y aplica una edición de pesos basada en activation steering con preferencias, orientada a modular el comportamiento del modelo sin reentrenarlo desde cero.

La modificación afecta a las proyecciones de salida de atención en 14 de las 40 capas del modelo (capas 14 a 27, alternando atención lineal y atención completa). El ajuste añade una corrección de bajo rango (rango 58) y un reescalado por fila de salida, fusionada directamente en los pesos BF16. El resto de tensores coincide con el checkpoint original de Qwen.

Con 56.823.261.843 parámetros en pesos completos (modelo MoE del linaje Qwen4-35B-A3B), el modelo se distribuye en varias build: BF16 (113,65 GB), MLX 8-bit y 4-bit para Apple silicon, y GGUF Q8_0 y Q4_K_M para llama.cpp. Su relevancia radica en que demuestra una técnica de edición de pesos con bajo coste computacional y publica una evaluación comparativa frente al modelo base en benchmarks de razonamiento, código y recuperación de memoria en herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal image-text-to-text, linaje Qwen4 |
| Parametros totales | 56.823.261.843 (pesos completos, metadatos del Hub) |
| Parametros activos | No disponible (el nombre del base sugiere 35B totales / 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | Hasta 32.768 tokens segun el ejemplo de despliegue con vLLM (`--max-model-len 32768`) |
| Tipos de cuantizacion | BF16, MLX 8-bit, MLX 4-bit, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y MLX), GGUF (llama.cpp); proyector de vision F16 en GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen/Qwen4-35B-A3B, una arquitectura MoE multimodal con 40 capas y atención mixta: capas de atención lineal (`linear_attn.out_proj.weight`) y capas de atención completa (`self_attn.o_proj.weight`). Cada proyección de salida de atención mapea 4.096 características de atención a 2.048 canales de salida.

El entrenamiento no es un fine-tune convencional, sino una edición de pesos mediante activation steering con preferencias. El proceso parte de una edición de steering y ajusta la corrección para que las activaciones del modelo editado se mantengan alineadas con los ejemplos de preferencia y permanezcan cercanas a las activaciones originales de Qwen en ejemplos de programación, matemáticas y conocimiento general. El ajuste introduce una corrección de bajo rango `A @ B` (A de forma 4.096 × 58 y B de 58 × 2.048) y un reescalado por fila (`scale`) de 2.048 valores por capa, con la formula `W_new = ((W.float() + (A @ B).T) * scale[:, None]).bfloat16()`.

Las capas modificadas son 14, 16–18, 20–22 y 24–26 (atención lineal) y 15, 19, 23 y 27 (atención completa). Cada capa tiene sus propios factores y valores de escala; el resto de tensores del release BF16 coincide con el checkpoint original de Qwen (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`). No se informa del numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion disponible; el metodo descrito es steering basado en preferencias, no RLHF.

## Capacidades

- Generacion de texto multimodal (image-text-to-text): procesamiento de imagenes junto con texto gracias al proyector de vision F16.
- Razonamiento con niveles de esfuerzo configurables: el tokenizador Qwen4 soporta los modos `off`, `low`, `high` y `xhigh` de esfuerzo de razonamiento.
- Generacion de codigo: evaluado en CodeMMLU (completion y repair) y LiveCodeBench Lite hard.
- Matematicas: evaluado en AIME 2024/2025 y tinyGSM8K.
- Tool calling y function calling: soporte nativo en vLLM mediante `--reasoning-parser qwen4`, `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Uso como agente multi-paso: evaluado en BFCL V4 Memory retrieval y BrowseComp-Plus con busqueda local en 6 rondas.
- Recuperacion de contexto largo: evaluado en RULER-style retrieval a 4K y 8K.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con contexto de hasta 32.768 tokens y puede gestionar hilos largos de soporte combinando texto e imagenes (capturas de pantalla, fotos de productos) mediante el proyector de vision.
- Generacion de codigo en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para tareas de completion y reparacion de codigo, con resultados documentados en CodeMMLU superiores al modelo base en completion (88,41 % Q4_K_M frente a 84,76 % Qwen BF16).
- Agentes con memoria y herramientas: los resultados en BFCL V4 Memory retrieval (84,52 % frente a 78,71 % del base) lo hacen adecuado para asistentes que precalculan sesiones y ejecutan rondas de llamadas a herramientas.
- Busqueda web integrada: evaluado en BrowseComp-Plus con busqueda BM25 local en 6 rondas, sirve para agentes de investigacion documental que planifican consultas iterativas.
- Razonamiento matematico asistido: con esfuerzo de razonamiento `low` obtiene 85,00 % en AIME 2024+2025, util para tutoria o comprobacion de ejercicios en un entorno controlado.
- Extraccion de informacion en contexto largo: la evaluacion RULER-style a 4K y 8K con 100 % de exito en recuperacion sintetica lo orienta a tareas de RAG con ventanas de hasta 32K tokens.
- Despliegue en portatiles Apple: las build MLX 4-bit (35,27 GB) y 8-bit (60,33 GB) permiten ejecutar el modelo en Apple silicon para prototipado local de aplicaciones multimodales.

## Benchmarks y rendimiento

Ranking por respuesta directa con razonamiento desactivado (zero-shot, 12.330 preguntas, acierto de la siguiente letra tras barajar opciones):

| Benchmark | Protocolo | Items | Qwen BF16 | BF16 | MLX 8 | MLX 4 | Q8_0 | Q4_K_M |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| MMLU-Pro | 14 materias, deduplicado, tinyMMLU excluido | 11.590 | 50,47 % | 49,96 % | 49,67 % | 48,75 % | 49,86 % | 50,22 % |
| CodeMMLU | Completion choice | 164 | 84,76 % | 86,59 % | 86,59 % | 87,20 % | 85,37 % | 88,41 % |
| CodeMMLU | Repair choice | 76 | 59,21 % | 65,79 % | 59,21 % | 51,32 % | 63,16 % | 63,16 % |
| tinyARC | Challenge test | 100 | 97,00 % | 98,00 % | 96,00 % | 96,00 % | 94,00 % | 97,00 % |
| tinyHellaSwag | Next event | 100 | 84,00 % | 86,00 % | 86,00 % | 84,00 % | 83,00 % | 81,00 % |
| tinyMMLU | Todas las materias | 100 | 74,00 % | 78,00 % | 77,00 % | 71,00 % | 74,00 % | 74,00 % |
| tinyTruthfulQA | Single choice, MC1 | 100 | 78,00 % | 73,00 % | 73,00 % | 77,00 % | 76,00 % | 74,00 % |
| tinyWinoGrande | XL, fill the blank | 100 | 83,00 % | 78,00 % | 77,00 % | 74,00 % | 73,00 % | 78,00 % |

Comparaciones BF16 previas (un intento greedy por pregunta en vLLM; algunas preguntas sirvieron para seleccionar el checkpoint):

| Benchmark | Esfuerzo | Protocolo / limite de salida | Items | Qwen BF16 | Conductor BF16 |
|---|---|---|---:|---:|---:|
| AIME 2024 + 2025 | low | Entero exacto, 32.768 | 60 | 88,33 % | 85,00 % |
| LiveCodeBench Lite hard | low | test5-6, Python pass@1, 32.768 | 154 | 30,52 % | 24,68 % |
| BFCL V4 Memory retrieval | low | 37 sesiones precargadas, 6 rondas de herramientas, 6.144 | 155 | 78,71 % | 84,52 % |
| BrowseComp-Plus local search | low | Primer shard, BM25 local, 6 rondas, juez Qwen3-32B, 6.144 | 139 | 34,53 % | 35,97 % |
| tinyGSM8K | off | Ultimo numero, 1.024 | 100 | 98,00 % | 99,00 % |
| RULER-style retrieval | off | Recuperacion sintetica de claves a 4K y 8K, 48 | 32 | 100,00 % | 100,00 % |

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 113,7 GB de pesos; con overhead de activaciones y cache KV para 32K de contexto se requiere un sistema con 140–160 GB de memoria GPU agregada o descarga de tablas n-gram a CPU (`--engram-config '{"cpu_offload":true}'`).
- Quantizaciones GGUF: Q8_0 (59,51 GB) y Q4_K_M (37,11 GB), aptas para servidores con 48–80 GB de VRAM o configuraciones multi-GPU; el proyector de vision F16 añade 0,90 GB.
- MLX en Apple silicon: MLX 8-bit (60,33 GB) y MLX 4-bit (35,27 GB), orientadas a equipos Apple con memoria unificada de al menos 64 GB y 36 GB respectivamente.
- GPU recomendadas: para BF16 se necesitan GPUs de clase A100 80 GB (dos unidades) o H100 80 GB; para Q4_K_M puede caber en una RTX 6000 Ada, L40S o A100 40 GB con contexto limitado.
- GPU consumer: el modelo no cabe en una RTX 4090 (24 GB) ni en GPUs de 24–32 GB en ninguna cuantizacion publicada.
- Despliegue: vLLM con build compatible con Qwen4 (`--dtype bfloat16 --trust-remote-code --tokenizer-mode qwen4`), llama.cpp para GGUF y entorno MLX para Apple silicon. No se mencionan Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Formato |
|---|---|---|---|---|---|
| Conductor-2665 | 56,8B (MoE, base Qwen4-35B-A3B) | 32.768 | CodeMMLU completion 88,41 % (Q4_K_M); BFCL V4 84,52 % | Apache 2.0 | safetensors, MLX, GGUF |
| Qwen/Qwen4-35B-A3B (base) | No disponible (denominacion 35B-A3B) | No disponible | MMLU-Pro 50,47 %; AIME 88,33 %; LiveCodeBench 30,52 % | Apache 2.0 (base) | safetensors |
| Qwen3-32B (utilizado como juez en BrowseComp-Plus) | 32B denso (segun denominacion) | No disponible | No disponible como comparativa directa | No disponible | No disponible |

No hay otros modelos comparables documentados en la informacion proporcionada; las unicas alternativas identificables son el propio checkpoint base Qwen4-35B-A3B y Qwen3-32B, empleado como juez en una de las evaluaciones.

## Limitaciones y advertencias

- El fine-tune sacrifica rendimiento en tareas de codigo y matematicas: AIME baja de 88,33 % a 85,00 % y LiveCodeBench de 30,52 % a 24,68 %; en CodeMMLU repair el base obtiene 59,21 % frente a 51,32 % en MLX 4-bit. Conviene evaluar por tarea antes de sustituir al modelo base.
- Algunas preguntas de las comparaciones BF16 previas sirvieron para seleccionar el checkpoint, lo que puede introducir sesgo de seleccion en esos resultados.
- La ventana de contexto documentada es de 32.768 tokens en el ejemplo de vLLM, inferior a los contextos de referencia de modelos actuales; la recuperacion evaluada solo se comprueba hasta 8K.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue mas alla del comportamiento del modelo base.
- La cuantizacion MLX 4-bit degrada apreciablemente tinyMMLU (71 % frente a 78 %) y CodeMMLU repair (51,32 % frente a 65,79 %).
- El metodo de edicion asume cargar el tokenizador original Qwen4 y requiere un build de vLLM compatible con Qwen4; no funcionara con infraestructura estandar sin esa compatibilidad.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni olvido de conocimientos tras la edicion de pesos; el riesgo de deriva en dominios no evaluados existe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado antes de producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no existe validacion externa de terceros.

## Enlaces

- [Hugging Face: Conductor-2665](https://huggingface.co/strangecreator/Conductor-2665)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Checkpoint original de Qwen (commit c93e56b)](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8)
- [MLX 8-bit](https://huggingface.co/strangecreator/Conductor-2665-MLX-8bit)
- [MLX 4-bit](https://huggingface.co/strangecreator/Conductor-2665-MLX-4bit)
- [GGUF Q8_0](https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/Conductor-2665-Q8_0.gguf)
- [GGUF Q4_K_M](https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/Conductor-2665-Q4_K_M.gguf)
- [Proyector de vision F16](https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/mmproj-Conductor-2665-F16.gguf)
- [Guia del tokenizador](./README-tokenizer.md)
- [Resultados y huellas de entrada (benchmarks.json)](./benchmarks.json)
- [Receta de vLLM para Qwen4](https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B)
- [Dataset MMLU-Pro](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro)
- [Dataset CodeMMLU](https://huggingface.co/datasets/Fsoft-AIC/CodeMMLU/tree/main/code_completion)
- [tinyARC](https://huggingface.co/datasets/tinyBenchmarks/tinyAI2_arc)
- [tinyHellaSwag](https://huggingface.co/datasets/tinyBenchmarks/tinyHellaswag)
- [tinyMMLU](https://huggingface.co/datasets/tinyBenchmarks/tinyMMLU)
- [tinyTruthfulQA](https://huggingface.co/datasets/tinyBenchmarks/tinyTruthfulQA)
- [tinyWinoGrande](https://huggingface.co/datasets/tinyBenchmarks/tinyWinogrande)
- [tinyGSM8K](https://huggingface.co/datasets/tinyBenchmarks/tinyGSM8k)
- [AIME 2024](https://huggingface.co/datasets/HuggingFaceH4/aime_2024)
- [AIME 2025](https://huggingface.co/datasets/math-ai/aime25)
- [LiveCodeBench Lite](https://huggingface.co/datasets/livecodebench/code_generation_lite)
- [BFCL V4 Memory (blog)](https://gorilla.cs.berkeley.edu/blogs/16_bfcl_v4_memory.html)
- [BrowseComp-Plus](https://huggingface.co/datasets/Tevatron/browsecomp-plus)
- [Repositorio RULER](https://github.com/NVIDIA/RULER)
