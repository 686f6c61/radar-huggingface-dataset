# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix es una cuantizacion del modelo Qwen2.5-7B de Qwen (Alibaba) realizada por Xylolabs para su ejecucion en aceleradores NPU Tensix de Tenstorrent (familia Blackhole, placas TT-QuietBox 2 / p300c). El objetivo no es otro que permitir inferencia de un transformer de 7.600 millones de parametros sobre hardware no-GPU con un formato de pesos especifico: block floating point (bfloat4_b y bfloat8_b) empaquetado en tiles Tensix y consumido por el runtime tensix-runner sobre la pila tt-metal/ttnn.

El repositorio ofrece dos variantes empaquetadas: BFP4 (MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16, 6,269 GB) y BFP8 (atencion y MLP en bfloat8_b, resto en bf16, 9,121 GB). La variante BFP8 reporta una divergencia media KL frente a BF16 de 0,00133 sobre 8.184 posiciones de texto en ingles y coreano, y alcanza 4.959 tok/s de prefill (pp512) y 33,1 tok/s de decode (tg128) en un chip Blackhole con 59,8 W de consumo.

Es relevante porque demuestra un flujo de cuantizacion especifico para NPU (no reutiliza GGUF ni GPTQ estandar) que compite en eficiencia energetica con GPUs consumer, y porque publica metricas de fidelidad (KL) y de rendimiento en hardware real, algo poco comun en cuantizaciones orientadas a aceleradores alternativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en block floating point para Tensix |
| Parametros totales | 7.600 millones (base Qwen2.5-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B) |
| Tipos de cuantizacion | bfloat4_b (MLP, variante BFP4), bfloat8_b (atencion y MLP, variante BFP8), bf16 para el resto |
| Idiomas soportados | en (segun metadatos; la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); safetensors en el repo; desempaquetable a bf16 |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B, un transformer decoder-only con atencion por grupos (GQA), RoPE y normalizacion RMSNorm, entrenado por el equipo Qwen y descrito en el informe tecnico arXiv:2407.10671. Sobre esos pesos, Xylolabs aplica una cuantizacion post-entrenamiento en formato block floating point: los pesos de las capas MLP y de atencion se agrupan en bloques con exponente compartido y mantisa reducida (bfloat4_b para MLP en la variante BFP4, bfloat8_b para atencion y MLP en BFP8), mientras que el resto de tensores permanece en bf16.

Los pesos resultantes se almacenan como bytes de tiles Tensix (formato nativo de TT-NN) y se cargan con el runtime tensix-runner (commit e4361257 o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0. La model card reporta verificacion de fidelidad en dispositivo: 32 tokens greedy coinciden con transformers sobre los mismos pesos, y las capas 0, 14 y 27 presentan un PCC de al menos 0,99803. No se indica si hubo entrenamiento adicional, destilacion o ajuste fino tras la cuantizacion; la informacion disponible sugiere cuantizacion post-entrenamiento pura.

## Capacidades

- Generacion de texto autoregresiva en ingles (idioma declarado en metadatos).
- Razonamiento, codigo y matematicas heredados de Qwen2.5-7B (no se documentan evaluaciones especificas en la model card).
- Ejecucion en NPU Tensix mediante tensix-runner, con prefill y decode trazados.
- Soporte de decodificacion greedy verificada bit a bit frente a transformers en 32 tokens.
- Desempaquetado a checkpoint bf16 para uso con Transformers mediante `tensix_bfp.packed`.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion proporcionada.
- No se documenta soporte multilingue mas alla del ingles declarado y la evaluacion KL en coreano.

## Casos de uso

- Inferencia en servidores con NPU Tenstorrent Blackhole: el modelo esta disenado para ejecutarse en placas TT-QuietBox 2 / p300c con tensix-runner, ofreciendo 33,1 tok/s de decode y 59,8 W de consumo, adecuado para despliegues con restricciones de potencia.
- Prototipado de pipelines de IA sobre hardware no-GPU: permite validar cargas de trabajo de generacion de texto en aceleradores Tensix antes de migrar a produccion, usando la variante BFP8 (KL 0,00133) cuando la fidelidad es critica.
- Evaluacion de cuantizacion block floating point: investigadores pueden comparar BFP4 (6,269 GB, KL 0,05152) frente a BFP8 (9,121 GB, KL 0,00133) para medir el compromiso tamano-fidelidad en su propio corpus.
- Generacion de texto en ingles con latencia de primer token baja: con 103,2 ms para un prompt de 512 tokens en Blackhole, es viable para asistentes interactivos de un solo turno o conversaciones cortas.
- Desempaquetado a bf16 para servir con Transformers: mediante `tensix_bfp.packed unpack` se obtiene un checkpoint bf16 que puede cargarse en infraestructura GPU estandar, util como paso intermedio de validacion.
- Benchmarking de hardware Tensix: el modelo sirve como carga de referencia reproducible (pp512, tg128, decode a profundidad 4096) para comparar configuraciones de placa, relojes y versiones de TT-NN.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| BFP4 | MLP bfloat4_b, atencion bfloat8_b, resto bf16 | 6,269 | 0,05152 |
| BFP8 | Atencion y MLP bfloat8_b, resto bf16 | 9,121 | 0,00133 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decode trazado, relojes de stock, media de 3 ejecuciones):

| Variante | Prefill pp512 (tok/s) | Primer token, prompt 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP8 | 4.959 | 103,2 | 33,1 | 31,4 | 59,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: no aplica VRAM; requiere NPU Tenstorrent Tensix (Blackhole). El repo ocupa 13,2 GB en total; las carpetas empaquetadas pesan 6,269 GB (BFP4) y 9,121 GB (BFP8).
- GPU recomendadas: no disponible; el modelo esta orientado a NPU Tensix, no a GPU.
- Cabe en consumer GPU: no directamente en su formato Tensix; tras desempaquetar a bf16 el checkpoint de 7B requeriria aproximadamente 15-16 GB de VRAM, por lo que encajaria en GPUs consumer de 16 GB o mas (dato estimado, no confirmado en la model card).
- Opciones de despliegue: tensix-runner (e4361257 o posterior) sobre TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0; desempaquetado a bf16 para Transformers mediante `tensix_bfp.packed` de tensix-bfp-gptq.
- Latencia y throughput: 4.959 tok/s de prefill (pp512), 103,2 ms hasta el primer token con prompt de 512 tokens, 33,1 tok/s de decode (tg128) y 31,4 tok/s a profundidad 4096, con 59,8 W de consumo en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen2.5-7B-Tenstorrent-Tensix (BFP8) | 7,6B | no disponible | Tiles Tensix (bfloat8_b) | Apache 2.0 | NPU Tenstorrent Blackhole |
| Qwen2.5-7B-Tenstorrent-Tensix (BFP4) | 7,6B | no disponible | Tiles Tensix (bfloat4_b) | Apache 2.0 | NPU Tenstorrent Blackhole |
| Qwen/Qwen2.5-7B (base) | 7,6B | no disponible | safetensors bf16 | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones de Qwen2.5-7B (GGUF, AWQ, GPTQ) | 7,6B | no disponible | GGUF / safetensors | Apache 2.0 | GPU/CPU |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada; la comparativa se limita a formato, licencia y hardware objetivo.

## Limitaciones y advertencias

- El formato de pesos es propietario de la pila Tensix: no se carga directamente en vLLM, llama.cpp, Ollama ni TGI sin desempaquetar previamente a bf16.
- Requiere versiones concretas del stack (tensix-runner e4361257 o posterior, TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0); versiones distintas pueden no ser compatibles.
- La variante BFP4 introduce una divergencia KL de 0,05152 frente a BF16, notablemente superior a la de BFP8 (0,00133); para tareas sensibles a fidelidad se recomienda BFP8.
- Solo se declara ingles en los metadatos del modelo, aunque la evaluacion KL incluye coreano; el soporte multilingue real no esta documentado.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking en la informacion disponible.
- La cuantizacion es post-entrenamiento: los sesgos y riesgos de alucinacion del modelo base Qwen2.5-7B se heredan sin mitigacion adicional documentada.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se detallan en el archivo NOTICE del repositorio, que conviene revisar.
- El numero de descargas (138) y likes (0) indica un modelo poco adoptado; el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Qwen2: https://arxiv.org/abs/2407.10671
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
