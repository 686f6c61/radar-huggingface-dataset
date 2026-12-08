# TSUKINOKAN-STUDIO/Qwen4-35B-A3B-W4A16-AutoRound-FP8PLE

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound-FP8PLE es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B, desarrollada por TSUKINOKAN-STUDIO sobre el modelo base de Qwen. Se trata de una variante Mixture-of-Experts (MoE) con vision y lenguaje, cuantizada mediante AutoRound 0.17.0 en formato W4A16 (pesos INT4, activaciones en BF16) con `group_size=128` y simetria, tras 200 rondas de optimizacion (cuatro veces mas que el estandar de 50 pasos). El resultado son aproximadamente 20,09 GiB de pesos en GPU, lo que permite servir el modelo en una unica GPU de 96 GB con espacio para una cache KV de 71,34 GiB (unos 3,28 millones de tokens).

La innovacion principal es la combinacion de cuantizacion agresiva de los expertos con preservacion selectiva en BF16 de las capas sensibles: las 495 capas de vision y las 797 tensores `mtp.*` se mantienen sin cuantizar, al igual que `embed_tokens`, `lm_head`, routers y expertos compartidos. Ademas, la tabla FP8 PLE (`ngram_embedding`) de unos 20 GB se descarga automaticamente a RAM de CPU fijada (pinned) mediante vLLM, liberando VRAM. El modelo soporta contexto de 1M de tokens, decodificacion especulativa MTP y un parser de razonamiento especifico (`qwen4`).

Es relevante ahora porque demuestra que es posible reducir un MoE multimodal de ~27.000 millones de parametros totales a un footprint de inferencia inferior a 21 GiB sin degradar capacidades clave (vision, MTP, routers), manteniendo throughput de 1.541 tok/s en concurrencia 8 y verificacion NIAH al 100% en 33K y 100K tokens. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal vision-language, transformer con capas MTP; tag `qwen4_moe` |
| Parametros totales | 26.942.564.755 (~26,9 B, segun safetensors) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3 B activos, no confirmado en la informacion) |
| Longitud de contexto | 1M tokens (1.000.000+ segun tag `1m-context`; `--max-model-len 262144` en el quickstart) |
| Tipos de cuantizacion | W4A16 INT4 (AutoRound, `group_size=128`, `sym=True`), FP8 PLE (`float8_e4m3fn`), BF16 para capas sensibles |
| Idiomas soportados | en, zh, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (vLLM, AutoRound/GPTQ-Marlin) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts multimodal con torre de vision, disenado para tareas de image-text-to-text. Esta version cuantizada emplea AutoRound 0.17.0 con configuracion W4A16 (pesos INT4, activaciones BF16), `group_size=128`, simetria y calibracion de 128 muestras x 2048 tokens: 96 de `UltraChat-200k` y 32 de `OpenCodeInstruct`. Se ejecutaron 200 rondas de optimizacion (frente a las 50 habituales), lo que segun el autor produce una cuantizacion mas estable en capas sensibles.

La estrategia de preservacion es selectiva: 495 capas sensibles y de vision, `embed_tokens`, `lm_head`, routers, expertos compartidos y los 797 tensores `mtp.*` se mantienen en BF16 al 100%. La tabla de embeddings PLE (`ngram_embedding`) se almacena en FP8 (`float8_e4m3fn`) y se descarga a RAM de CPU fijada (`weight_device=cpu, pinned=True`) via `--engram-config '{"cpu_offload": true}'`. El modelo incluye soporte de decodificacion especulativa MTP (Multi-Token Prediction) con `num_speculative_tokens=2` y un parser de razonamiento `qwen4`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso (tag `reasoning`, parser `qwen4`).
- Generacion de codigo (tag `coding`, calibracion con `OpenCodeInstruct`).
- Vision y comprension de imagenes (pipeline `image-text-to-text`, torre de vision en BF16).
- Soporte de contexto largo de hasta 1M tokens, con verificacion NIAH al 100% en 33K y 100K.
- Decodificacion especulativa MTP integrada (hasta 303,3 tok/s en pico).
- Capacidades multilingues: ingles, chino, japones y multilingue general.
- Compatibilidad con vLLM y transformers; soporte de tool calling no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Analisis de documentos largos con imagenes: gracias a su contexto de 1M tokens y su torre de vision, puede procesar informes escaneados, manuales tecnicos o expedientes completos en una sola pasada, respondiendo preguntas sobre el contenido textual y visual.
- Asistencia de codigo en produccion: calibrado con `OpenCodeInstruct` y con soporte de decodificacion especulativa, es adecuado para autocompletado y generacion de codigo en IDE o pipelines de CI/CD, con throughput de 1.541 tok/s en concurrencia 8.
- Atencion al cliente automatizada: el contexto largo permite mantener conversaciones multi-turno con historial extenso y adjuntar capturas o documentos, reduciendo la perdida de contexto.
- Razonamiento sobre bases de conocimiento extensas (RAG a gran escala): con 3,28 millones de tokens de capacidad KV en una GPU de 96 GB, puede indexar y consultar corpus muy grandes sin fragmentacion.
- Procesamiento de documentacion multilingue (en/zh/ja): util para empresas con operaciones en Asia Oriental que necesitan extraccion y resumen de informacion en varios idiomas.
- Despliegue en infraestructura de una sola GPU: el offload del PLE a RAM de CPU permite servir un MoE multimodal de ~27 B en una RTX PRO 6000 Blackwell de 96 GB, reduciendo costes frente a configuraciones multi-GPU.
- Evaluacion e investigacion de cuantizacion: sirve como referencia para estudiar el impacto de W4A16 con preservacion selectiva en BF16 sobre capacidades multimodales y de razonamiento.

## Benchmarks y rendimiento

Datos de rendimiento en vivo reportados por el autor (RTX PRO 6000 Blackwell 96 GB, vLLM):

| Metrica | Standard (1M ctx) | + BF16 MTP (2 tokens) |
|---|---|---|
| TTFT | 43 ms | 25 ms |
| Throughput single | 224,2 tok/s | 277,6 tok/s (pico 303,3) |
| Throughput 8-conc | 1.151,4 tok/s | 1.541,7 tok/s (+33,9%) |
| Aceptacion Pos-0 | no disponible | 80,5% |
| NIAH 33K / 100K | 100% PASS | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~20,09 GiB de pesos en GPU; con 96 GB totales quedan 71,34 GiB para cache KV (3,28M tokens de capacidad).
- RAM de CPU: se recomienda >= 48 GB libres para el offload del PLE (~20 GB en pinned RAM).
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (verificado); GPUs SM89+ (Ada Lovelace, Hopper, Blackwell) con vLLM/SGLang oficiales.
- GPUs antiguas (SM89, Ampere/Turing): SGLang upstream tiene problemas de compatibilidad; el autor ofrece un build de compatibilidad en `https://tsukinokan-sglang.tsukinokan.com/`.
- Configuracion multi-GPU: `TP=4` puro produce salida corrupta; usar `TP=4 + EP=4` (recomendado) o `TP=1 + PP=4`.
- Despliegue: vLLM (principal), SGLang, transformers; no se menciona soporte de llama.cpp/Ollama.
- Latencia y throughput: 25-43 ms TTFT y 224-1.541 tok/s segun configuracion (ver tabla anterior).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-AutoRound-FP8PLE (este) | ~26,9 B totales | 1M | W4A16 INT4 + FP8 PLE | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~26,9 B totales | 1M (segun base) | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de otros MoE multimodales de ~30 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada; la comparacion con el modelo base se limita a la cuantizacion y al footprint.

## Limitaciones y advertencias

- Alucinacion: como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de vision o razonamiento con contexto muy largo.
- Sesgos: no se documentan sesgos especificos; el modelo base hereda los de sus datos de entrenamiento (no disponibles).
- Contexto: aunque soporta 1M tokens, el quickstart limita `--max-model-len` a 262144; ampliar requiere mas VRAM para KV cache.
- Compatibilidad: `TP=4` sin EP produce salida corrupta en vLLM y SGLang; requiere configuracion cuidadosa.
- GPUs antiguas: SGLang upstream no soporta bien GPUs por debajo de SM89; se necesita build de compatibilidad.
- Offload del PLE: requiere `--engram-config '{"cpu_offload": true}'` y suficiente RAM de host (>= 48 GB recomendado); sin ello el modelo no cabe en 96 GB.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base y de los datos de calibracion.
- Idiomas: solo en, zh, ja y multilingue; el rendimiento en castellano no esta verificado.
- Tool calling y soporte de agentes no confirmados explicitamente; verificar antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/TSUKINOKAN-STUDIO/Qwen4-35B-A3B-W4A16-AutoRound-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog tecnico (ingles): https://blog.tsukinokan.com/posts/019b1000-0000-7000-8000-7177656e3435/
- Blog tecnico (espanol): https://blog.tsukinokan.com/es/posts/019b1000-0000-7000-8000-7177656e3435/
- Blog tecnico (chino simplificado): https://blog.tsukinokan.com/zh-CN/posts/019b1000-0000-7000-8000-7177656e3435/
- Build de compatibilidad SGLang: https://tsukinokan-sglang.tsukinokan.com/
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
