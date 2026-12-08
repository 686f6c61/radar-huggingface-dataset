# SargeDev/Qwen4-35B-A3B-Looped-2X

## Resumen

Qwen4-35B-A3B-Looped-2X es una variante experimental del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE, 35B parametros totales y 3B activos segun la nomenclatura del autor) publicada por el usuario SargeDev. La modificacion consiste en un adaptador LoRA de rango 16 y escala 2.0, entrenado sobre las capas core 20-29 y la coda 30-37, que se ha plegado directamente en los pesos del modelo para que las capas 20-29 se ejecuten dos veces por token (50 evaluaciones efectivas de capa frente a 40 del modelo original). El resultado se distribuye en FP8 junto con un sidecar de recurrencia (`looped_adapter.pt`) que contiene la puerta de entrada al workspace y los mezcladores cruzados por capa.

El repositorio incluye ademas un drafter especulativo DFlash2 en BF16 (754 MB, 395M parametros, 5 capas GQA causales) procedente de RadixArk/Qwen4-35B-A3B-Dflash2, con verificacion por bloques de 8 tokens y capas auxiliares del target en [19, 23, 27, 31, 35]. Segun la model card, esta combinacion eleva el throughput de decodificacion single-stream de aproximadamente 20,1 tok/s a 39,9 tok/s con una longitud media de aceptacion de 2,04-3,45 tokens por paso de draft.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de "looping" de capas aplicada a un MoE de gran tamano, y por otro demuestra un pipeline de decodificacion especulativa acoplado a un plugin propio de vLLM (`vllm_looped_qwen4_moe`). El modelo se distribuye bajo licencia Apache-2.0 y esta pensado para servir en vLLM sobre CUDA (probado en GB10) con contexto declarado de hasta 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (capas 20-29 ejecutadas 2 veces por token) + drafter especulativo DFlash2 |
| Parametros totales | 56.823.261.843 (pesos safetensors del repo); nomenclatura del autor: 35B-A3B |
| Parametros activos | 3B (según denominacion del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | 262.144 tokens (segun el comando de despliegue de la model card) |
| Tipos de cuantizacion | FP8 (pesos del modelo principal); BF16 (drafter DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards FP8) + `looped_adapter.pt` + `adapter.json` + `dflash2/model.safetensors` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un Mixture-of-Experts con 35B parametros totales y 3B activos. Sobre ese backbone, SargeDev entrena un adaptador LoRA (rank 16, escala 2.0) sobre las capas core 20-29 y la coda 30-37, y lo pliega en los pesos con la transformacion `base + scale·B·A`. La model card afirma que el plegado es bit-exacto (72/72 pesos plegados coinciden con la formula) y que los pesos no objetivo no se tocan. El efecto del bucle es que las capas 20-29 se evaluan dos veces por token, pasando de 40 a 50 evaluaciones efectivas de capa.

La recurrencia no es puramente estatica: se distribuye un sidecar `looped_adapter.pt` que contiene una puerta de entrada al workspace y mezcladores cruzados por capa, gestionados por el plugin `vllm_looped_qwen4_moe` con las variables `VLLM_LOOPED_NUM_PASSES=2` y `VLLM_LOOPED_CD_OMEGA=0.0`. El adaptador se entreno sobre `SargeDev/jev-distill-corpus-v3` y FineWeb-Edu. La matematica del bucle procede de `alesha-pro/Looped-Qwen3.8-Flash-Next` (port a CUDA). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO.

El componente DFlash2 es un drafter especulativo de 395M parametros con 5 capas GQA causales, capas auxiliares del target en [19, 23, 27, 31, 35] y verificacion por bloques de 8 tokens. La model card advierte explicitamente de que no debe usarse el metodo `mtp` estandar de vLLM con este modelo, porque la cabeza MTP del Qwen4 base no coincide con los pesos con bucle y la aceptacion cae por debajo del 1%.

## Capacidades

- Generacion de texto autoregresiva con el modelo base Qwen4-35B-A3B.
- Razonamiento y codigo heredados del modelo base (no se detallan capacidades especificas adicionales en la informacion disponible).
- Decodificacion especulativa integrada mediante DFlash2, con verificacion por bloques de 8 tokens y aceptacion media de 2,04-3,45 tokens por paso.
- Soporte de contexto largo: hasta 262.144 tokens configurados en el ejemplo de despliegue con vLLM.
- Integracion con vLLM mediante el plugin `vllm_looped_qwen4_moe` y el tap parcheado de DFlash2.
- Capacidades multilingues: no disponible.
- Tool calling, function calling y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de alta concurrencia en vLLM: el modelo esta empaquetado con DFlash2 y un plugin de vLLM, por lo que puede desplegarse como endpoint OpenAI-compatible con decodificacion especulativa activada y contexto de 262.144 tokens.
- Decodificacion single-stream de baja latencia: la model card reporta 39,9 tok/s frente a 20,1 tok/s sin DFlash2, lo que lo hace adecuado para asistentes interactivos donde la latencia por token es critica.
- Procesamiento de documentos largos: con 262.144 tokens de contexto puede ingerir contratos, informes o bases de codigo extensas en una sola pasada, siempre que el hardware lo permita.
- Investigacion sobre looping de capas: el repositorio incluye el sidecar de recurrencia y el adaptador plegado, lo que permite reproducir y analizar el efecto del bucle 2X sobre las capas 20-29.
- Experimentacion con decodificacion especulativa: el drafter DFlash2 empaquetado y los taps parcheados permiten medir tasas de aceptacion y throughput en distintos prompts sin descargar componentes adicionales.
- Multi-agent decoding: la model card menciona explicitamente el uso en "multi-agent decoding" de alto throughput, escenario en el que varios agentes comparten un mismo servidor vLLM.
- Fine-tuning posterior sobre el modelo plegado: al ser Apache-2.0 y distribuirse en safetensors, puede servir como base para adaptaciones adicionales, aunque el bucle complica la compatibilidad con herramientas estandar.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| Throughput single-stream con DFlash2 | 39,9 tok/s |
| Throughput single-stream sin DFlash2 | ~20,1 tok/s |
| Tokens aceptados por paso de draft | ~3,45 (medio 2,04-3,45 segun longitud de prompt) |
| Aceptacion con metodo `mtp` estandar | <1% (no usar) |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 61,1 GB en FP8, por lo que se necesita al menos ~62-70 GB de VRAM para cargar los pesos, mas overhead de KV cache para contexto largo.
- GPU recomendadas: la model card cita GB10 (Grace Blackwell) como plataforma de referencia; por tamano, tambien encajan H100 80GB, H200 y A100 80GB.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB en FP8 sin offloading o cuantizacion adicional no documentada.
- Opciones de despliegue: vLLM con el plugin `vllm_looped_qwen4_moe` y el parche de tap DFlash2; no se documentan llama.cpp, Ollama ni TGI para este modelo.
- Contexto maximo configurado en el ejemplo: `--max-model-len 262144`, lo que exige planificacion cuidadosa de memoria para KV cache.
- Latencia y throughput: 39,9 tok/s single-stream con DFlash2 en GB10; no se reportan metricas de throughput agregado multi-stream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Looped-2X (este) | 56,8B totales / 3B activos | 262.144 | Apache-2.0 | MoE con bucle 2X en capas 20-29 + DFlash2 |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache-2.0 | Sin bucle ni drafter; referencia de partida |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B activos + 395M drafter | no disponible | no disponible | Solo aporta el drafter DFlash2 |
| alesha-pro/Looped-Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Referencia metodologica del bucle |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: la modificacion de bucle y el plegado del adaptador no han pasado por una validacion publica amplia; la model card solo verifica la equivalencia bit-exacta del plegado, no la calidad final.
- No usar el metodo `mtp` de vLLM: la cabeza MTP del Qwen4 base no coincide con los pesos con bucle y la aceptacion cae por debajo del 1%.
- Requiere parches especificos de vLLM (`vllm/model_executor/models/config.py` y `vllm/models/qwen4_exp/nvidia/model.py`) y el plugin `vllm_looped_qwen4_moe`; no funciona con vLLM estandar sin ellos.
- El sidecar `looped_adapter.pt` es imprescindible para la recurrencia; sin el, el modelo no reproduce el comportamiento documentado.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al derivar de Qwen4-35B-A3B, hereda los del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero la model card indica que la licencia Qwen del base "se mantiene"; conviene revisar los terminos del modelo base antes de produccion.
- El contexto de 262.144 tokens exige VRAM considerable para KV cache; no se documentan recetas de cuantizacion del KV cache.
- El repositorio tiene 318 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-2X
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-2X-adapter
- Dataset de entrenamiento: `SargeDev/jev-distill-corpus-v3` (referenciado en la model card)
- Metodo de bucle: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Parche vLLM DFlash2: https://github.com/tonyd2wild/Qwen4-35B-A3B-DFlash2
