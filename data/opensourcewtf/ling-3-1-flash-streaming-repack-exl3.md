# OpensourceWTF/Ling-3.1-flash-streaming-repack-exl3

## Resumen

Ling-3.1-flash es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por inclusionAI, con 560.000 millones de parámetros totales y 25.000 millones activos por token. Esta ficha concreta, publicada por OpensourceWTF (David Tai), no es una cuantización nueva: es un reempaquetado de las cuantizaciones EXL3 que turboderp generó con exllamav3, reorganizadas para que el servidor mlx-serve pueda leer los expertos enrutados directamente desde el SSD en equipos con Apple Silicon. Los pesos cuantizados son byte a byte los de turboderp.

El repositorio contiene dos ramas de bitrate: 2.60bpw (188,3 GB) y 2.10bpw (153,5 GB). Cada rama separa los expertos enrutados de las capas 4-71 en un fichero binario (`experts.bin`) con 34.816 registros, deja el resto de pesos (atención, expertos compartidos, capas densas y cabeza de salida) en safetensors y conserva la capa MTP (multi-token prediction) completa. El objetivo es permitir la inferencia de un MoE de 560B en Macs de 128 GB mediante streaming de expertos desde disco.

La relevancia de este paquete es práctica: demuestra que un modelo de esta escala puede servirse en hardware de consumo Apple si se acepta una latencia elevada en prompts largos y un throughput de decodificación bajo. No es un modelo para producción de alta concurrencia, sino una vía para experimentación local con un MoE de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido (bailing_hybrid), 72 capas principales (0-71) más 1 capa MTP (72); capas 0-3 densas |
| Parametros totales | 560.000 millones |
| Parametros activos | 25.000 millones por token |
| Longitud de contexto | no disponible (el barrido de contexto llega hasta ~143.000 tokens de prompt) |
| Tipos de cuantizacion | EXL3: rama 2.60bpw (expertos K2.5, trunk K6/K4) y rama 2.10bpw (expertos K2, trunk K6/K4) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (trunk y capa MTP) + `experts.bin` (expertos enrutados) + manifiestos de expertos |

## Arquitectura y entrenamiento

Ling-3.1-flash es un transformer MoE con 72 capas principales y una capa adicional de predicción multi-token (MTP). Las capas 0-3 son densas; cada una de las capas 4-71 contiene 512 expertos enrutados (pequeñas redes feed-forward) y un router que selecciona 8 por token. Los expertos enrutados concentran la mayor parte del peso del modelo, lo que hace que cada pack supere la memoria de un Mac de 128 GB.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La innovación técnica de este repositorio no está en el entrenamiento sino en el empaquetado: los expertos de las capas 4-71 se extraen de los shards safetensors a `experts.bin`, con un registro por experto (68 capas × 512 expertos = 34.816 registros) que contiene las proyecciones gate, up y down en los bytes de turboderp, rellenados con ceros hasta múltiplos de 4.096 B. Los manifiestos dan offset, tamaño y sha256 de cada registro. El trunk (atención, expertos compartidos, capas densas y cabeza de salida) permanece en memoria, mientras que el servidor lee del SSD los expertos que cada token necesita. La capa MTP se conserva completa en `mtp-nonbank.safetensors` y actúa como borrador de tokens que el modelo principal verifica.

## Capacidades

- Generación de texto con un MoE de 560B de parámetros totales y 25B activos.
- Razonamiento multi-paso y decodificación especulativa mediante la capa MTP integrada.
- Streaming de expertos desde SSD: el servidor mantiene el trunk y parte de los expertos en memoria GPU y lee el resto bajo demanda.
- Soporte de dos bitrates según el equilibrio velocidad/calidad deseado (2.10bpw para velocidad, 2.60bpw para mayor bitrate).
- Ejecución en Apple Silicon a través de mlx-serve con el modelo integrado `bailing_hybrid`.
- Soporte de tool calling, function calling, agentes o capacidades multimodales: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Experimentación local con un MoE de 560B en un Mac de 128 GB: el streaming de expertos permite cargar y ejecutar el modelo sin disponer de la memoria necesaria para todos los pesos, a costa de latencia de disco.
- Evaluación de cuantizaciones EXL3: comparar las ramas 2.10bpw y 2.60bpw en tareas concretas para medir la pérdida de calidad frente a velocidad, usando la tabla de divergencia KL de turboderp como referencia.
- Investigación sobre decodificación especulativa: la capa MTP incluida en el pack permite estudiar el borrador y verificación de tokens en un MoE grande.
- Pruebas de pipelines de streaming desde SSD: validar el rendimiento de `experts.bin` y los manifiestos en escenarios de lectura aleatoria de registros de ~4 MB.
- Desarrollo y depuración de mlx-serve: el pack sirve como caso de prueba real para el modelo `bailing_hybrid` y el plugin turboexl3_ling.
- Generación de texto por lotes con prompts cortos: con prompts pequeños la decodificación es más viable que en contextos largos, donde el prefill se vuelve prohibitivo.
- Reproducción de resultados de cuantización: al conservar los bytes de turboderp, permite verificar que el reempaquetado no altera los pesos.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad del autor, no benchmarks de calidad. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Rama | Tokens de prompt | Prefill (tok/s) | Decode (tok/s) | TTFT |
|---|---:|---:|---:|---:|
| 2.60bpw | 139.264 | 49,7 | 3,40 | 2.801 s (47 min) |
| 2.10bpw | 143.360 | 58,0 | 3,70 | 2.471 s (41 min) |

En decodificación greedy con 18.706 tokens de prompt: 16,30 tok/s para 2.10bpw y 12,90 tok/s para 2.60bpw. Los registros de experto de 2.10bpw ocupan 3.964.928 B frente a 4.947.968 B de 2.60bpw, lo que reduce los bytes leídos de SSD por experto y permite más filas de slot en la misma memoria.

## Requisitos de hardware

- Ambos packs superan la memoria de un Mac de 128 GB; el servidor mantiene el trunk y parte de los expertos en memoria GPU y lee el resto del SSD.
- Tamaño de rama: 188,3 GB (2.60bpw) y 153,5 GB (2.10bpw), en GB de 10^9 bytes.
- Hardware objetivo: Apple Silicon con mlx-serve `main` en `a5e30916` o posterior.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; este pack está pensado para Apple Silicon.
- Despliegue: mlx-serve con el modelo integrado `bailing_hybrid` y el plugin turboexl3_ling (PR CommunityServe/plugins#53, pendiente de una release de plugin-kit que incluya #1229). vLLM, llama.cpp, Ollama o TGI no están soportados por este formato.
- Latencia: TTFT de 41-47 minutos con prompts de ~140.000 tokens; decodificación de 3,4-3,7 tok/s en ese régimen y 12,9-16,3 tok/s con prompts de ~18.700 tokens.
- Almacenamiento: se requiere un SSD capaz de sostener lecturas aleatorias de registros de ~4-5 MB para el streaming de expertos.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.1-flash (este pack) | 560B | 25B | no disponible | MIT | EXL3 reempaquetado para mlx-serve, Apple Silicon |
| turboderp/Ling-3.1-flash-exl3 | 560B | 25B | no disponible | MIT (según modelo base) | EXL3 para exllamav3, una rama por bitrate |
| inclusionAI/Ling-3.1-flash | 560B | 25B | no disponible | no disponible | Pesos originales |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El prefill es muy lento en prompts largos: 41-47 minutos de TTFT con ~140.000 tokens, lo que descarta su uso interactivo en contextos extensos.
- La decodificación en streaming desde SSD es de un solo dígito en tok/s con prompts largos; no apta para producción de alta concurrencia.
- Requiere mlx-serve `main` en `a5e30916` o posterior y el plugin turboexl3_ling, que aún está en un pull request abierto y depende de una release de plugin-kit.
- El pack está diseñado exclusivamente para Apple Silicon; no es portable a vLLM, llama.cpp u otros motores sin conversión.
- El autor no ha medido la calidad de ninguna de las dos ramas a través de mlx-serve; la referencia de calidad es la tabla de divergencia KL de turboderp.
- Los sesgos conocidos del modelo base no están documentados en la información disponible.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponible; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Licencia MIT, lo que permite uso comercial, pero los créditos de la cuantización corresponden a turboderp y los del modelo base a inclusionAI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/Ling-3.1-flash-streaming-repack-exl3
- Modelo base cuantizado: https://huggingface.co/turboderp/Ling-3.1-flash-exl3
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.1-flash
- mlx-serve: https://github.com/ddalcu/mlx-serve
- PR de mlx-serve #1229: https://github.com/ddalcu/mlx-serve/pull/1229
- Plugin turboexl3_ling (PR #53): https://github.com/CommunityServe/plugins/pull/53
- exllamav3: https://github.com/turboderp-org/exllamav3
- Conversor de packs: https://github.com/OpenSourceWTF/mlx-serve-streaming-pack-converters/tree/main/ling31
