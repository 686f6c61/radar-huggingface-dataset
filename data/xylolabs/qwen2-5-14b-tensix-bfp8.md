# Xylolabs/Qwen2.5-14B-Tensix-BFP8

## Resumen

Xylolabs/Qwen2.5-14B-Tensix-BFP8 es una cuantizacion en bloque de punto flotante (block floating point) del modelo Qwen/Qwen2.5-14B, empaquetada en el formato de tiles Tensix para NPUs de Tenstorrent (Wormhole y Blackhole). La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su objetivo es ejecutar el modelo de 14.000 millones de parametros sobre aceleradores Tenstorrent mediante el runtime tensix-runner y la pila TT-NN.

El repo contiene dos variantes empaquetadas: `bfp8-packed/` (atencion y MLP en bfloat8_b, resto en bf16, 17,161 GB, KL media de 0,00178 frente a BF16) y `bfp4-packed/` (MLP gate y up en bfloat4_b, atencion y MLP down en bfloat8_b, resto en bf16, 13,764 GB, KL media de 0,08835). La variante BFP8 logra en una sola chip Blackhole de una placa p300c 2.693 tok/s de prefill (pp512) y 18,0 tok/s de decodificacion (tg128) con 62,9 W de consumo.

Es relevante para quienes despliegan modelos Qwen2.5 en hardware Tenstorrent y necesitan pesos ya tileados y cuantizados con verificacion numerica frente a BF16, sin tener que reproducir el pipeline de conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-14B) |
| Parametros totales | 14B (modelo base Qwen2.5-14B); recuento no verificado en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: bfloat8_b y bfloat4_b (BFP8 y BFP4 empaquetados) |
| Idiomas soportados | en (segun metadatos del repo); el KL se evaluo con texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (safetensors); desempaquetables a rejilla BF16 safetensors para Transformers |
| Tamano del repo | 27,8 GB |
| Variantes | `bfp8-packed/` (17,161 GB) y `bfp4-packed/` (13,764 GB) |
| Hardware objetivo | NPUs Tenstorrent Wormhole y Blackhole (TT-NN 0.83.0, tt-metal, tt-forge) |
| Runtime | tensix-runner (commit e4361257 o posterior) |
| Modelo base | Qwen/Qwen2.5-14B |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ, etiquetada como GPTQ en el nombre del repositorio de herramientas) del transformer denso Qwen2.5-14B. No se ha reentrenado: los pesos se convierten a formatos de punto flotante en bloque propios de Tensix (bfloat8_b y bfloat4_b) y se empaquetan en tiles con la disposicion que espera el hardware Tenstorrent. En la variante BFP8 solo atencion y MLP pasan a bfloat8_b y el resto queda en bf16; en BFP4, las proyecciones gate y up del MLP bajan a bfloat4_b, las de atencion y la proyeccion down del MLP quedan en bfloat8_b y el resto en bf16.

La fidelidad numerica se reporta como divergencia KL respecto a BF16 sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,00178 para BFP8 y 0,08835 para BFP4. Ademas, en dispositivo 32 tokens greedy coinciden con transformers sobre los mismos pesos y las capas 0, 24 y 47 coinciden con PCC >= 0,99995. El modelo base Qwen2.5-14B es un modelo preentrenado, no instruction-tuned; la model card no detalla datos de entrenamiento, tokens vistos ni fases de RLHF/DPO.

## Capacidades

- Generacion de texto autoregresiva en continuacion de contexto (modelo base, no ajustado a instrucciones).
- Razonamiento y conocimiento general heredados de Qwen2.5-14B, condicionados a la degradacion introducida por la cuantizacion (especialmente en BFP4).
- Ejecucion nativa en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner y TT-NN.
- Desempaquetado a rejilla BF16 safetensors para uso con Transformers en GPU/CPU.
- Evaluacion multilingue limitada: el KL se midio en ingles y coreano, aunque el metadato de idioma del repo solo declara `en`.
- No se documentan tool calling, function calling, modo agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia en hardware Tenstorrent Blackhole: desplegar Qwen2.5-14B en una placa TT-QuietBox 2 usando `bfp8-packed/` con tensix-runner, aprovechando los 2.693 tok/s de prefill y 18,0 tok/s de decodificacion medidos con 62,9 W.
- Prototipado de pipelines de generacion de texto en Wormhole/Blackhole: usar el modelo como base para continuacion de texto y evaluar la pila TT-NN/tt-forge antes de integrar modelos ajustados.
- Validacion de fidelidad de cuantizacion: comparar las salidas de `bfp8-packed/` y `bfp4-packed/` frente a BF16 con la metrica KL reportada para decidir el compromiso tamano-calidad (17,161 GB frente a 13,764 GB).
- Investigacion en cuantizacion de punto flotante en bloque: emplear los pesos empaquetados y el pipeline `tensix_bfp.packed` como referencia reproducible para estudiar bfloat8_b y bfloat4_b en transformers de 14B.
- Despliegue con requisitos de eficiencia energetica: escenarios donde el consumo de 62,9 W por chip en decodificacion es un criterio relevante frente a GPU.
- Evaluacion comparativa de aceleradores: usar el modelo como carga de trabajo estandar para medir prefill, latencia de primer token (190,1 ms con prompt de 512 tokens) y decodificacion a profundidad 4096 (16,7 tok/s) en Blackhole.
- Generacion de texto en ingles como modelo base: continuacion de documentos o datos sinteticos en ingles, teniendo en cuenta que no sigue instrucciones sin ajuste posterior.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, una chip de placa p300c, batch 1, decodificacion trazada sin MTP, relojes de fabrica, media de 3 ejecuciones, tensix-runner commit 5fd3503, TT-NN 0.83.0):

| Metrica | BFP8 (`bfp8-packed/`) |
|---|---|
| Prefill pp512 (tok/s) | 2.693 |
| Primer token, prompt de 512 tokens (ms) | 190,1 |
| Decodificacion tg128 (tok/s) | 18,0 |
| Decodificacion a profundidad 4096 (tok/s) | 16,7 |
| Consumo en decodificacion (W) | 62,9 |

Fidelidad frente a BF16 (8.184 posiciones de ingles y coreano):

| Variante | Tamano (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 13,764 | 0,08835 |
| `bfp8-packed/` | 17,161 | 0,00178 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las cifras de rendimiento corresponden a una chip Blackhole de una placa p300c (TT-QuietBox 2).
- Tamano en disco: 17,161 GB para `bfp8-packed/` y 13,764 GB para `bfp4-packed/`; el repo completo ocupa 27,8 GB.
- No se proporcionan cifras de VRAM para GPU; el modelo esta pensado para ejecutarse en Tenstorrent y, tras desempaquetar a BF16, en Transformers sobre GPU/CPU (tamano resultante no disponible).
- Despliegue: tensix-runner (commit e4361257 o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 190,1 ms hasta el primer token con prompt de 512 tokens, 18,0 tok/s de decodificacion a batch 1 y 16,7 tok/s a profundidad 4096.
- Consumo medido: 62,9 W en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Tensix-BFP8 | 14B | no disponible | Tiles Tensix BFP8/BFP4 | Apache 2.0 | Cuantizacion para NPUs Tenstorrent; KL 0,00178 (BFP8) |
| Qwen/Qwen2.5-14B | 14B | no disponible en esta ficha | safetensors BF16 | Apache 2.0 | Modelo base original; referencia de fidelidad |
| Otras cuantizaciones de Qwen2.5-14B (GPTQ, AWQ, GGUF) | 14B | no disponible | safetensors / GGUF | Apache 2.0 (heredada) | No evaluadas en la informacion disponible; orientadas a GPU/CPU |

No hay datos comparativos de rendimiento con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo preentrenado, no instruction-tuned: no sigue instrucciones ni formatos de chat sin ajuste posterior.
- BFP4 introduce una divergencia notable frente a BF16 (KL 0,08835, unas 50 veces mayor que BFP8); usarlo solo si esa degradacion es aceptable.
- El metadato de idioma declara solo `en`, aunque el KL se evaluo tambien con coreano; el soporte multilingue no esta garantizado.
- Dependencia estricta de hardware y software Tenstorrent: tensix-runner (commit e4361257 o posterior), TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0; los pesos empaquetados no se cargan directamente en Transformers sin desempaquetar.
- Las cifras de rendimiento corresponden a una configuracion concreta (una chip Blackhole, batch 1, decodificacion trazada, relojes de fabrica); no son extrapolables a otras placas o lotes.
- Licencia Apache 2.0 heredada del modelo base; los cambios se documentan en `NOTICE`. Proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc.
- Riesgo de alucinacion y sesgos propios de Qwen2.5-14B, no evaluados en la informacion disponible.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Commit de referencia de tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/5fd350392f5354d3226a7308a6cccb6106af653b
- Herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repo: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tensix-BFP8/blob/main/BENCHMARKS.md
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
