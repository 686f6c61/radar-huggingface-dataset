# pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-8bit

## Resumen

Qwen3.5-9B-DeltaSoftmax-MLX-8bit es una build cuantizada a 8 bits en formato MLX del modelo pgg3/Qwen3.5-9B-DeltaSoftmax, que a su vez deriva del backbone Qwen/Qwen3.5-9B. La modificacion clave es la sustitucion del mecanismo de atencion estandar por Delta-Softmax Attention, un esquema de atencion con borrado selectivo de claves (key-selective erasure) que, segun el autor, mantiene un estado de cache constante en memoria (0,0 B por token) a lo largo de ventanas de 4K a 262K tokens. El modelo esta pensado para ejecutarse en Apple Silicon mediante MLX, con un runtime Metal personalizado que implementa un shader SIMDgroup de supervivencia de paginas y una cache paginada DeltaSoftmaxPagedCache.

La relevancia de esta ficha radica en que propone una alternativa a las tecnicas clasicas de memoria acotada (como StreamingLLM) para contextos largos, con resultados reportados en LongBench v2 y RULER que superan tanto a StreamingLLM como, en algunos ajustes, al propio Qwen3.5-9B con memoria completa. La cuantizacion es mixta: el backbone Qwen3.5-9B se cuantiza en 8 bits afinos con group_size=64, mientras que los 120 tensores del erase_kernel se preservan en FP32. El repo ocupa 9,7 GB, con pesos de 8,99 GiB (8,590 bpw) y un pico de memoria de 10,37 GB en prompts cortos.

Es un modelo de nicho, orientado a desarrolladores con Mac de 24 GB o mas que necesiten inferencia de contexto largo con huella de memoria plana. No dispone de datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los unicos resultados reportados son los del paper y la model card sobre tareas de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Delta-Softmax Attention (atencion con borrado selectivo de claves); backbone Qwen3.5-9B |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir el tamano de pesos a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262K tokens en la verificacion reportada (rango 4K-262K con memoria constante) |
| Tipos de cuantizacion | 8-bit afino (group_size=64) en el backbone; tensores del erase_kernel en FP32; existe tambien build MLX 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica Delta-Softmax Attention, descrita en el paper arXiv:2612.20844 "Delta-Softmax Attention: Unbounded Recall with Key-Selective Erasure and Constant-Memory Scaling" (Guo et al., 2026). El mecanismo introduce un erase_kernel de 120 tensores que decide que claves se conservan o se borran mediante un criterio de "supervivencia de paginas" implementado como shader SIMDgroup en Metal. El resultado declarado es una cache de atencion que no crece con la longitud de la secuencia (0,0 B/tok entre 4K y 262K tokens), a diferencia de la atencion completa o de tecnicas de ventana deslizante.

La cuantizacion es mixta: el backbone se cuantiza en 8 bits afinos con group_size=64, y los 120 tensores del erase_kernel se mantienen en FP32 para preservar la precision del mecanismo de borrado (hash SHA-256 reportado: c42917f6...). El runtime incluye DeltaSoftmaxPagedCache y serializacion de cache de prompt entre procesos via mlx_lm.cache_prompt. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni si hubo etapas de RLHF o DPO; el modelo base Qwen3.5-9B conserva su entrenamiento original y la modificacion Delta-Softmax se aplica como modulo sobre el.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y recall de contexto largo hasta 262K tokens con memoria constante.
- Atencion con borrado selectivo de claves que preserva hechos persistentes con decaimiento cero, segun la model card.
- Manejo limpio de tokens de parada `<|im_end|>` y `<|endoftext|>`.
- Serializacion de cache de prompt entre procesos (mlx_lm.cache_prompt).
- Ejecucion en Apple Silicon mediante MLX y Metal.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de documentos largos en local: el modelo mantiene 0,0 B/tok de cache entre 4K y 262K tokens, por lo que permite procesar contratos, informes o libros completos en un Mac de 24 GB sin que la memoria crezca con la longitud del prompt.
- Asistentes conversacionales con historial extenso: la cache paginada DeltaSoftmaxPagedCache y la serializacion de cache de prompt entre procesos permiten reanudar sesiones largas sin recalcular el prefijo.
- Recuperacion de hechos persistentes en contextos muy largos: el mecanismo de borrado selectivo de claves esta disenado para retener informacion relevante con decaimiento cero, adecuado para tareas de needle-in-a-haystack y RULER.
- Evaluacion comparativa de tecnicas de memoria acotada: util como referencia para investigadores que quieran reproducir los resultados del paper frente a StreamingLLM en LongBench v2 y RULER 128K.
- Inferencia en Apple Silicon con requisitos de memoria estrictos: con 8,99 GiB de pesos y 10,37 GB de pico en prompts cortos, cabe en Macs de 24 GB o mas y evita el coste de GPU dedicada.
- Prototipado de atencion con borrado selectivo: el modulo FP32 de 130 MB y el fork de mlx-lm permiten integrar Delta-Softmax en otros backbones Qwen3.5.
- Procesamiento por lotes de prompts largos con cache reutilizada: la serializacion de cache de prompt reduce el coste de prefijos repetidos en pipelines de evaluacion.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los reportados en la model card, medidos en BF16 de referencia con EvalScope 1.15.1 y RULER de 500 prompts. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

| Benchmark | Delta-Softmax (2048 MB) | Delta-Softmax (sin tope) | Qwen3.5-9B memoria completa | StreamingLLM (pool 640 MB) |
|---|---|---|---|---|
| LongBench v2 | 54,87 % | 55,47 % | 53,28 % | 38,77 % (46,92 % Delta-Softmax en pool 640 MB) |
| EvalScope 5 tareas | 78,86 % | 80,13 % | 77,60 % | No disponible |
| RULER 128K, 500 prompts | 78,99 % | No disponible | No disponible | 28,25 % (Delta-Softmax en pool 640 MB: 68,34 %, +40,09 pts) |

Notas de rendimiento: en un pool de 640 MB (689 MB de estado total a 262K, 12,0x mas pequeno) Delta-Softmax supera a StreamingLLM en LongBench v2 y en RULER 128K. En Apple Silicon (M3 Ultra, MLX 0.32.5) se reportan 103,5 tok/s con un pico de 10,37 GB en prompts cortos.

## Requisitos de hardware

- VRAM/RAM estimada: 8,99 GiB de pesos (8,590 bpw) y 10,37 GB de pico en prompts cortos; el estado de cache de 262K ocupa 689 MB en el pool de 640 MB reportado.
- GPU recomendadas: Apple Silicon con Metal y MLX; verificado en M3 Ultra con MLX 0.32.5. No hay datos para A100, H100 ni RTX 4090, ya que el runtime es especifico de MLX/Metal.
- Cabe en consumer GPU: si, en Macs con 24 GB o mas de memoria unificada; no se documenta soporte en GPUs NVIDIA o AMD.
- Opciones de despliegue: mlx-lm (fork pgg3/mlx-lm, rama feat/delta-softmax-qwen35) con mlx_lm.generate y mlx_lm.cache_prompt; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 103,5 tok/s en M3 Ultra con MLX 0.32.5 para prompts cortos; no se reportan latencias para contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento contexto largo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-DeltaSoftmax-MLX-8bit | No disponible (backbone 9B) | 262K con memoria constante | LongBench v2 54,87 % @ 2048 MB; RULER 128K 78,99 % @ 2048 MB | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-9B (memoria completa) | 9B (segun nombre) | No disponible | LongBench v2 53,28 %; EvalScope 77,60 % | No disponible | Hugging Face |
| StreamingLLM sobre Qwen3.5-9B (pool 640 MB) | 9B (segun nombre) | Ventana acotada | LongBench v2 38,77 %; RULER 128K 28,25 % | No disponible | Implementacion externa |
| pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit | No disponible | 262K con memoria constante | No disponible | Apache 2.0 | Hugging Face, MLX |

La comparativa se limita a variantes del mismo backbone porque no se dispone de datos de modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo hereda los sesgos de Qwen3.5-9B, no documentados en la ficha.
- Riesgo de alucinacion: no se reportan tasas; el mecanismo de borrado selectivo podria descartar informacion relevante si el criterio de supervivencia de paginas falla en dominios no evaluados.
- Limitaciones de contexto o idioma: el rango verificado es 4K-262K tokens; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y el fork de mlx-lm tienen sus propias condiciones que deben verificarse.
- Dependencia de un fork no oficial de mlx-lm (rama feat/delta-softmax-qwen35); no hay soporte en vLLM, llama.cpp, Ollama ni TGI, lo que limita el despliegue en produccion fuera de Apple Silicon.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Los benchmarks reportados son del autor en BF16 de referencia y en un entorno concreto (M3 Ultra, MLX 0.32.5); no hay evaluacion independiente.
- El modelo tiene 55 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se documentan capacidades de tool calling, agentes, vision ni audio, por lo que no es adecuado para pipelines que las requieran.

## Enlaces

- Hugging Face: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modulo FP32: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax
- Build MLX 4-bit: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit
- Paper: https://arxiv.org/abs/2612.20844
- Pagina de proyecto interactiva: https://papers.guo-ping.com/delta-softmax/
- GitHub: https://github.com/pgg3/delta-softmax
- Fork de mlx-lm: https://github.com/pgg3/mlx-lm/tree/feat/delta-softmax-qwen35
