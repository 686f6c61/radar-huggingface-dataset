# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix es una versión cuantizada de Qwen3-8B-Base, el modelo denso de 8.000 millones de parámetros de la familia Qwen3 desarrollada por Alibaba. El modelo original se entrenó sobre 36 billones de tokens en 119 idiomas y emplea una arquitectura transformer densa con qk layernorm, orientada a generación de texto y conocimiento general. Esta variante, publicada por Xylolabs, no modifica la arquitectura: reempaqueta y cuantiza los pesos para ejecutarlos en NPUs Tensix de Tenstorrent (familia Blackhole) mediante el stack tt-metal/ttnn.

La relevancia de esta ficha radica en que es un ejemplo de cuantización específica para aceleradores no-GPU. Xylolabs aplica block floating point (BFP4 y BFP8) en las capas de atención y MLP, manteniendo el resto en bf16, y almacena los pesos como tiles Tensix. Según la model card, la cuantización BFP8 mantiene una divergencia KL media de 0,00161 frente a bf16 sobre 8.184 posiciones de texto en inglés y coreano, lo que la hace apta para inferencia en producción en hardware Tenstorrent.

El modelo no es un checkpoint estándar de Transformers: requiere `tensix-runner` para ejecutarse en dispositivo o el paquete `tensix-bfp-gptq` para desempaquetar a bf16. Su licencia Apache 2.0 heredada del modelo base permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con qk layernorm |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B-Base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3 soporta hasta 32k segun la model card upstream) |
| Tipos de cuantizacion | Block floating point BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atencion y MLP; resto en bf16; almacenado como tiles Tensix |
| Idiomas soportados | No disponible en esta ficha; el modelo base Qwen3 se entreno en 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetable a bf16 para Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B-Base: un transformer denso de 8.000 millones de parámetros con qk layernorm, entrenado por Alibaba en tres etapas sobre 36 billones de tokens en 119 idiomas. La etapa 1 cubre modelado de lenguaje general, la etapa 2 refuerza razonamiento STEM, código y lógica, y la etapa 3 extiende la longitud de secuencia hasta 32k tokens. La model card upstream menciona ajuste de hiperparámetros guiado por scaling laws y, para modelos MoE de la familia, una pérdida de balanceo de carga global por batch; Qwen3-8B-Base es denso, por lo que no aplica esa parte.

Sobre el modelo base, Xylolabs aplica cuantización block floating point en las capas de atención y MLP, dejando el resto en bf16. Los pesos se almacenan como tiles Tensix en dos carpetas: `bfp4-packed/` (6,404 GB empaquetados, KL media 0,04163 frente a bf16) y `bfp8-packed/` (9,877 GB, KL media 0,00161). La KL se midió sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). La model card indica que los valores empaquetados son idénticos a la rejilla desempaquetada salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generación de texto en modo base (no instruct): el checkpoint es Qwen3-8B-Base, sin ajuste de instrucciones ni modo thinking.
- Razonamiento, matemáticas y código heredados del modelo base Qwen3-8B-Base.
- Capacidades multilingües amplias (119 idiomas en el entrenamiento del modelo base).
- No incluye tool calling, function calling ni soporte de agentes de forma nativa, al ser un modelo base.
- No incluye visión, audio ni otras modalidades.
- Ejecución en NPUs Tensix de Tenstorrent mediante `tensix-runner` (versión e4361257 o posterior).
- Desempaquetado a bf16 para su uso con Transformers mediante `tensix_bfp.packed` de `tensix-bfp-gptq`.

## Casos de uso

- Inferencia de bajo consumo en hardware Tenstorrent: el modelo BFP8 consume 67,3 W en decodificación sobre un chip Blackhole, lo que lo hace adecuado para despliegues con restricciones energéticas en placas p300c o TT-QuietBox 2.
- Servicio de generación de texto en inglés y coreano con contexto de hasta 4.096 tokens: la model card reporta 26,5 tok/s de decodificación a profundidad 4.096, suficiente para asistentes de texto en tiempo real en esos idiomas.
- Evaluación de cuantización BFP en pipelines de investigación: los dos formatos (BFP4 y BFP8) con KL medida permiten comparar el compromiso entre tamaño (6,4 GB frente a 9,9 GB) y fidelidad frente a bf16.
- Prototipado de aplicaciones de razonamiento y código sin ajuste de instrucciones: al ser un modelo base, se usaría como punto de partida para fine-tuning o para tareas de continuación de texto y few-shot prompting.
- Despliegue en entornos edge con NPU dedicada: el empaquetado en tiles Tensix elimina la necesidad de conversión en tiempo de carga y reduce el tamaño del repositorio a 13,8 GB totales.
- Benchmarking de stacks alternativos (tt-metal/ttnn frente a GPU): permite comparar throughput de prefill (4.553 tok/s en pp512) y latencia de primer token (112,5 ms con prompt de 512 tokens) frente a implementaciones en GPU.
- Generación de texto multilingüe en producción con licencia permisiva: Apache 2.0 permite uso comercial sin restricciones adicionales más allá de las del modelo base.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante cuantizada. Sí publica métricas de fidelidad de cuantización y rendimiento en hardware Tenstorrent Blackhole:

| Metrica | BFP4 (`bfp4-packed/`) | BFP8 (`bfp8-packed/`) |
|---|---|---|
| Tamano empaquetado (GB) | 6,404 | 9,877 |
| KL media frente a BF16 | 0,04163 | 0,00161 |
| Prefill pp512 (tok/s) | No disponible | 4.553 |
| Primer token, prompt 512 (ms) | No disponible | 112,5 |
| Decode tg128 (tok/s) | No disponible | 27,6 |
| Decode a profundidad 4096 (tok/s) | No disponible | 26,5 |
| Consumo en decode (W) | No disponible | 67,3 |

Condiciones de medida: un chip Blackhole de una placa p300c, batch 1, decodificación simple sin MTP, decodificación trazada, relojes de fábrica, media de 3 ejecuciones con `tensix-runner` 580d273 sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0). La model card indica que 32 tokens greedy en dispositivo coinciden con Transformers sobre los mismos pesos (donde difieren, los dos logits superiores de Transformers están dentro de un paso de bfloat16) y que las capas 0, 18 y 35 coinciden con PCC de al menos 0,99999.

## Requisitos de hardware

- VRAM equivalente: no aplica; el modelo se ejecuta en NPUs Tensix, no en GPU con VRAM convencional. El tamaño empaquetado es 6,404 GB (BFP4) y 9,877 GB (BFP8).
- Hardware objetivo: NPUs Tenstorrent Tensix, familia Blackhole. La model card reporta medidas sobre un chip Blackhole de una placa p300c y menciona TT-QuietBox 2.
- GPU consumer: no soportado de forma nativa. Para usar en GPU sería necesario desempaquetar a bf16 con `tensix_bfp.packed` y cargar el checkpoint resultante en Transformers, lo que requiere VRAM equivalente a un modelo de 8.000 millones de parámetros en bf16 (aproximadamente 16 GB).
- Opciones de despliegue: `tensix-runner` (versión e4361257 o posterior) para ejecución en dispositivo; `tensix-bfp-gptq` para desempaquetar a bf16 y usar con Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: prefill pp512 de 4.553 tok/s, primer token en 112,5 ms con prompt de 512 tokens, decode tg128 de 27,6 tok/s, decode a profundidad 4.096 de 26,5 tok/s, consumo de 67,3 W en decode (solo BFP8, chip Blackhole, batch 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix (BFP8) | 8.000 M | No disponible (base hasta 32k) | Tiles Tensix, NPU Blackhole | Apache 2.0 | Hugging Face, 127 descargas |
| Qwen/Qwen3-8B-Base (original) | 8.000 M | Hasta 32k | Safetensors bf16, GPU/CPU | Apache 2.0 | Hugging Face, público |
| Qwen3-8B-Base en bf16 desempaquetado | 8.000 M | Hasta 32k | bf16 para Transformers | Apache 2.0 | Generado localmente con `tensix-bfp-gptq` |

La comparativa se limita al propio modelo base y a su versión desempaquetada, ya que la información proporcionada no incluye otros modelos de la misma categoría (cuantizaciones para NPU Tensix de otros autores). No se dispone de datos de benchmarks estándar para comparar rendimiento de tarea frente a alternativas.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable sin técnicas de prompting o fine-tuning.
- La cuantización BFP4 introduce una KL media de 0,04163 frente a bf16, considerablemente mayor que la de BFP8 (0,00161); para tareas sensibles a la fidelidad se recomienda BFP8.
- La KL se midió solo sobre 8.184 posiciones de inglés y coreano; no hay evaluación de fidelidad en otros idiomas.
- El modelo requiere `tensix-runner` e4361257 o posterior y TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0); versiones anteriores no son compatibles.
- No es un checkpoint estándar de Transformers: no se puede cargar directamente con `AutoModelForCausalLM` sin desempaquetar antes a bf16.
- Las métricas de rendimiento publicadas corresponden a un único chip Blackhole en una placa p300c con batch 1 y relojes de fábrica; no hay datos de escalado multi-chip ni de otros modelos de placa.
- Riesgo de alucinación inherente a un modelo de 8.000 millones de parámetros en modo base, sin ajuste de instrucciones ni verificación factual.
- La licencia Apache 2.0 del modelo base se mantiene, pero los cambios de cuantización están documentados en `NOTICE`; conviene revisar ese archivo antes de redistribuir.
- No se dispone de información sobre sesgos específicos del modelo base en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- README upstream del modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base/blob/49e3418fbbbca6ecbdf9608b4d22e5a407081db4/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper referenciado en tags (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
