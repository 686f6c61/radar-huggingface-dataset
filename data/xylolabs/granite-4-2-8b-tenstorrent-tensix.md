# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-4.2-8b-Tenstorrent-Tensix` es una cuantizacion del modelo `ibm-granite/granite-4.2-8b` de IBM, realizada por Xylolabs para aceleradores Tenstorrent Tensix (arquitectura Blackhole). El modelo base es un transformer de 8.000 millones de parametros orientado a generacion de texto, con soporte para doce idiomas y licencia Apache 2.0. Esta version redistribuye los pesos en dos formatos de punto flotante por bloques (BFP4 y BFP8) empaquetados como tiles Tensix, listos para cargarse con el runtime `tensix-runner`.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion especifico para hardware NPU no-GPU (Tenstorrent Blackhole), con metricas de calidad (KL frente a BF16) y de rendimiento (prefill, decode, potencia) publicadas por el autor. El repositorio ocupa 14,6 GB en total e incluye dos carpetas: `bfp4-packed/` (6,135 GB) y `bfp8-packed/` (10,119 GB). No hay datos en la informacion disponible sobre el numero de tokens de entrenamiento, contexto nativo o detalles del dataset del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `ibm-granite/granite-4.2-8b`); pesos cuantizados en formato BFP (block floating point) para Tensix |
| Parametros totales | 8.000 millones (segun el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atencion y MLP, resto bf16) y BFP8 (`bfloat8_b` en atencion y MLP, resto bf16); empaquetado en tiles Tensix |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); convertible a bf16 para Transformers mediante `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-4.2-8b`, un transformer de 8.000 millones de parametros. Esta version no reentrena el modelo: aplica cuantizacion GPTQ con formatos de punto flotante por bloques (BFP4 y BFP8) sobre las capas de atencion y MLP, manteniendo el resto en bf16. Los pesos resultantes se almacenan como tiles Tensix (formato nativo de TT-NN) en carpetas `bfp4-packed/` y `bfp8-packed/`.

La cuantizacion se evalua con la divergencia KL frente al checkpoint BF16 sobre 16.216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat. Los valores reportados son 0,13995 para BFP4 y 0,00487 para BFP8. El autor indica que en dispositivo (Blackhole) 32 tokens greedy coinciden con `transformers` sobre los mismos pesos, y que las capas 0, 20 y 39 alcanzan un PCC de al menos 0,99986. No se dispone de informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en doce idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Inferencia en aceleradores Tenstorrent Blackhole mediante `tensix-runner` (version `e4361257` o posterior).
- Conversion a bf16 para su uso con Transformers mediante `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`.
- Decodificacion trazada (traced decode) en dispositivo; el autor indica que la decodificacion es "plain decode (no MTP)".
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia en hardware Tenstorrent Blackhole: el modelo esta empaquetado en tiles Tensix y se ejecuta con `tensix-runner`, lo que permite desplegar generacion de texto en NPUs Tenstorrent sin GPU.
- Evaluacion de cuantizacion BFP: util para investigadores que comparan BFP4 y BFP8 frente a BF16 usando las metricas KL publicadas (0,13995 y 0,00487) sobre WikiText-2 y Wikipedia en coreano.
- Generacion de texto multilingue en entornos con doce idiomas soportados, aprovechando la cobertura declarada (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Prototipado en TT-QuietBox 2: el autor publica throughput de prefill (4.176 tok/s en BFP4, 4.080 tok/s en BFP8) y decode (31,8 y 25,8 tok/s respectivamente), lo que permite planificar cargas de trabajo interactivas.
- Conversion a bf16 para pipelines de Transformers: mediante `tensix_bfp.packed unpack` se obtiene un checkpoint bf16 que puede cargarse en `transformers` para tareas de evaluacion o fine-tuning.
- Despliegue con restricciones de potencia: el consumo medido en decode es de 67,1 W (BFP4) y 70,1 W (BFP8) en una chip Blackhole, adecuado para entornos con limites termicos o electricos.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, una chip de placa p300c, batch 1, decodificacion trazada, relojes de stock, media de 3 ejecuciones con `tensix-runner` `f46e7e1` sobre TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP4 `bfp4-packed/` | 4.176 | 122,6 | 31,8 | 29,2 | 67,1 |
| BFP8 `bfp8-packed/` | 4.080 | 125,5 | 25,8 | 26,1 | 70,1 |

Calidad de cuantizacion (KL medio frente a BF16 sobre 16.216 posiciones de ingles y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---:|---:|
| BFP4 `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto bf16; tiles Tensix | 6,135 | 0,13995 |
| BFP8 `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto bf16; tiles Tensix | 10,119 | 0,00487 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix, en concreto Blackhole (probado en TT-QuietBox 2, una chip de placa p300c).
- Tamano en disco: 6,135 GB para `bfp4-packed/` y 10,119 GB para `bfp8-packed/`; el repositorio completo ocupa 14,6 GB.
- VRAM: no aplica en el sentido de GPU; el modelo se ejecuta en memoria del NPU Tensix. No se dispone de cifras de memoria del dispositivo en la informacion proporcionada.
- GPU consumer: no se documenta soporte para GPU NVIDIA/AMD en esta ficha; el flujo es `tensix-runner` sobre Tensix o, tras desempaquetar a bf16, `transformers` en el hardware que el usuario elija.
- Opciones de despliegue: `tensix-runner` (`e4361257` o posterior) para ejecucion nativa en Tensix; `tensix_bfp.packed` de `tensix-bfp-gptq` para desempaquetar a bf16 y cargar en Transformers.
- Latencia y throughput: prefill pp512 de 4.176 tok/s (BFP4) y 4.080 tok/s (BFP8); primer token en 122,6 ms y 125,5 ms respectivamente; decode de 31,8 y 25,8 tok/s a batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-4.2-8b-Tenstorrent-Tensix` (BFP4/BFP8) | 8.000 M | No disponible | Tiles Tensix empaquetados | Apache 2.0 | Hugging Face (125 descargas) |
| `ibm-granite/granite-4.2-8b` (modelo base) | 8.000 M | No disponible | Safetensors bf16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 8.000 M | No disponible | GGUF / safetensors | Apache 2.0 | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la propia cuantizacion; no se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere hardware Tenstorrent Tensix (Blackhole) para ejecucion nativa; no es un checkpoint directamente cargable en Transformers sin desempaquetar a bf16.
- Requiere `tensix-runner` `e4361257` o posterior; versiones anteriores no son compatibles.
- Los pesos empaquetados almacenan -0.0 como +0.0; el autor indica que los valores son identicos al grid desempaquetado salvo por el signo del cero.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,13995 frente a BF16, notablemente mayor que BFP8 (0,00487); para tareas sensibles a precision conviene evaluar BFP8 o bf16.
- Las metricas de calidad KL se evaluaron sobre 16.216 posiciones de ingles y coreano; no hay evaluacion publicada en el resto de idiomas declarados.
- El modelo no documenta soporte de tool calling, agentes ni modo de razonamiento; no asumir estas capacidades en produccion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; deben evaluarse por el usuario antes de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero los cambios de la cuantizacion se listan en `NOTICE` y se recomienda citar el modelo base `ibm-granite/granite-4.2-8b`.
- El repositorio tiene 0 likes y 125 descargas en el momento de la consulta; el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
