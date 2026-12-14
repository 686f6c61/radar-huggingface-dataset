# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix es una cuantizacion especializada del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs y optimizada para su ejecucion en aceleradores NPU de Tenstorrent basados en la arquitectura Tensix (Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una redistribucion de los pesos originales en formatos de bloque en coma flotante (block floating point, BFP) que el hardware Tensix procesa de forma nativa, empaquetados como tiles TT-NN.

El modelo conserva la arquitectura transformer decoder-only de Mistral-7B-Instruct-v0.3, con aproximadamente 7.200 millones de parametros y una ventana de contexto de 32.768 tokens. La contribucion de Xylolabs es el pipeline de cuantizacion (tensix-bfp-gptq) y el runtime de inferencia (tensix-runner), que permiten ejecutar el modelo en NPUs de Tenstorrent con dos niveles de precision: BFP8 (cuantizacion de 8 bits en bloques para atencion y MLP, resto en bf16) y BFP4 (4 bits en bloques para atencion y MLP, resto en bf16).

Es relevante porque demuestra la viabilidad de servir un modelo de 7B en hardware no-GPU (NPUs Tensix) con perdida de calidad medida y documentada (KL respecto a BF16), y porque ofrece un camino alternativo a las GPU para despliegues de inferencia en produccion. El repositorio ocupa 11,9 GB e incluye unicamente las carpetas empaquetadas en formato tile, que requieren el runtime tensix-runner para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.200 millones (aproximado, segun el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el modelo base) |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP, resto bf16); BFP4 (bfloat4_b en atencion y MLP, resto bf16) |
| Idiomas soportados | No disponible en la informacion proporcionada (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); no safetensors estandar para carga directa en Transformers, aunque se pueden desempaquetar a bf16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-Instruct-v0.3: un transformer decoder-only con atencion de ventana deslizante (sliding window attention), activacion SwiGLU, RMSNorm y embeddings rotatorios (RoPE), afinado por instrucciones. Xylolabs no reentrena el modelo; aplica cuantizacion post-entrenamiento de tipo GPTQ adaptada al formato de bloque en coma flotante de Tensix, en la que cada bloque de valores comparte un exponente y los elementos se representan con mantisa reducida (bfloat8_b o bfloat4_b).

El proceso de cuantizacion se documenta en el repositorio tensix-bfp-gptq y se evalua mediante divergencia KL frente a la referencia BF16 sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con la plantilla de chat. Los resultados reportados son una KL media de 0,00070 para BFP8 y de 0,03221 para BFP4, con un limite de referencia de 1,5 veces la KL del formato Q4_K_M. Los pesos empaquetados conservan los valores de la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0). El runtime tensix-runner (version e4361257 o posterior) es necesario para cargar y ejecutar las carpetas empaquetadas.

## Capacidades

- Generacion de texto e instrucciones en ingles (principal) y otros idiomas cubiertos por el modelo base, aunque la evaluacion documentada solo cubre ingles y coreano.
- Razonamiento y respuesta a instrucciones conversacionales, heredados del ajuste de Mistral-7B-Instruct-v0.3.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de plantilla de chat (chat template) de Mistral, evaluado explicitamente en el calculo de KL.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Desempaquetado a bf16 para su uso con Transformers mediante la herramienta tensix_bfp.packed.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: el modelo esta disenado para ejecutarse en NPUs Wormhole y Blackhole mediante tensix-runner, lo que permite desplegar un 7B sin GPU en entornos con aceleradores Tensix.
- Servicio de generacion de texto en produccion con BFP8: con una KL media de 0,00070 frente a BF16 y 30,9 tok/s de decodificacion en Blackhole, es adecuado para asistentes conversacionales donde la fidelidad al modelo original es prioritaria.
- Despliegue con restricciones de memoria: la carpeta BFP4 ocupa 4,466 GB empaquetada frente a 7,956 GB de BFP8, lo que permite ejecutar el modelo en configuraciones con menos memoria a costa de mayor divergencia (KL 0,03221).
- Prototipado y evaluacion de hardware: util para equipos que quieran medir el rendimiento real de un transformer de 7B en NPUs Tensix (prefill de 4.714 tok/s en pp512 y 108,6 ms hasta el primer token con prompt de 512 tokens).
- Investigacion en cuantizacion: las carpetas permiten comparar el impacto de BFP4 y BFP8 sobre la calidad mediante la metrica KL documentada, sirviendo como referencia para experimentos con otros modelos.
- Recuperacion del modelo en bf16: mediante tensix_bfp.packed se puede desempaquetar a un checkpoint bf16 y usarlo con el ecosistema Transformers estandar, por ejemplo para fine-tuning o evaluacion con herramientas convencionales.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones con tensix-runner 580d273 sobre TT-NN 0.83.0):

| Metrica | Xylolabs BFP8 |
|---|---|
| Prefill pp512 (tok/s) | 4.714 |
| Primer token con prompt de 512 tokens (ms) | 108,6 |
| Decodificacion tg128 (tok/s) | 30,9 |
| Decodificacion a profundidad 4096 (tok/s) | 29,7 |
| Potencia en decodificacion (W) | 63,2 |

Calidad de cuantizacion (KL media frente a BF16 sobre 16.288 posiciones de ingles y coreano):

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| Xylolabs BFP8 | 7,956 | 0,00070 |
| Xylolabs BFP4 | 4,466 | 0,03221 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica que en el dispositivo 32 tokens greedy coinciden con transformers sobre los mismos pesos y que las capas 0, 16 y 31 coinciden con un PCC de al menos 0,99998.

## Requisitos de hardware

- VRAM/memoria: no aplica VRAM de GPU; el modelo se ejecuta en NPUs Tensix. El almacenamiento requerido es de 4,466 GB (BFP4) o 7,956 GB (BFP8) empaquetados, dentro de un repositorio de 11,9 GB.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las mediciones publicadas corresponden a un chip Blackhole de una placa p300c (TT-QuietBox 2).
- GPU consumer: no es el objetivo del modelo; no se documenta ejecucion en GPU. Para uso en GPU habria que desempaquetar a bf16 y disponer de memoria suficiente para un 7B en bf16 (aproximadamente 14-15 GB), aunque esto no esta validado en la informacion disponible.
- Despliegue: tensix-runner (version e4361257 o posterior) para las carpetas empaquetadas; tensix_bfp.packed para desempaquetar a bf16 y usar con Transformers. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 4.714 tok/s en pp512, 108,6 ms hasta el primer token con prompt de 512 tokens, 30,9 tok/s de decodificacion (tg128) y 29,7 tok/s a profundidad 4096, con 63,2 W de potencia en decodificacion (Blackhole, batch 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix | 7.200 M | 32.768 | BFP4/BFP8 para NPU Tensix | Apache 2.0 | Hugging Face (116 descargas) |
| mistralai/Mistral-7B-Instruct-v0.3 | 7.200 M | 32.768 | bf16/fp16, GPU/CPU | Apache 2.0 | Hugging Face (modelo base) |
| Mistral-7B-Instruct-v0.2 | 7.200 M | 32.768 | bf16/fp16, GPU/CPU | Apache 2.0 | Hugging Face (version anterior) |

La comparativa se limita al modelo base y su version anterior porque la informacion proporcionada no incluye otros modelos cuantizados para Tensix ni datos de benchmarks que permitan una comparacion de rendimiento entre alternativas. No disponible para comparaciones de rendimiento con modelos de otros fabricantes.

## Limitaciones y advertencias

- El modelo no es autonomo: las carpetas empaquetadas solo cargan con tensix-runner (e4361257 o posterior); sin ese runtime no se pueden usar directamente.
- Dependencia de hardware especifico: esta optimizado para NPUs Tenstorrent Wormhole y Blackhole; no se documenta su funcionamiento en GPU o CPU sin desempaquetar a bf16.
- Perdida de calidad en BFP4: la KL media de 0,03221 frente a BF16 es notablemente superior a la de BFP8 (0,00070), por lo que BFP4 puede degradar respuestas en tareas sensibles a la precision.
- Evaluacion de calidad limitada: el calculo de KL cubre solo ingles y coreano (WikiText-2 test y Wikipedia en coreano); no hay evaluacion en castellano ni en otros idiomas.
- Sin benchmarks estandar publicados: no hay resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible, lo que dificulta comparar su calidad con otros modelos.
- Riesgo de alucinacion y sesgos: heredados del modelo base Mistral-7B-Instruct-v0.3; no se documentan mitigaciones adicionales.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de cambios (NOTICE) y citar el modelo base segun indica la model card.
- El modelo base tiene una ventana de contexto de 32.768 tokens; no se documenta soporte de contextos mayores en esta version.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
