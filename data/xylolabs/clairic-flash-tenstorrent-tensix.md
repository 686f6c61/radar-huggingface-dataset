# Xylolabs/clairic-flash-Tenstorrent-Tensix

## Resumen

clairic-flash-Tenstorrent-Tensix es una conversión cuantizada del modelo Cloudflare/clairic-flash (revisión `36ad68b9`) preparada por Xylolabs para su ejecución directa sobre aceleradores Tenstorrent con arquitectura Tensix, en concreto las tarjetas Blackhole. El repositorio no contiene pesos en coma flotante estándar, sino pesos empaquetados en formato block-floating-point (`ttnn.bfloat4_b` y `ttnn.bfloat8_b`) organizados en tiles listos para carga en dispositivo mediante la pila `tt-metal`/`ttnn`.

Se publican dos variantes: BFP4 (capas MLP en `bfloat4_b`, atención en `bfloat8_b`, normas y embeddings en `bf16`, 9,029 GB) y BFP8 (capas lineales del decodificador en `bfloat8_b`, normas y embeddings en `bf16`, 11,445 GB). La ficha incluye métricas de fidelidad frente a BF16 (KL media y top-1) y benchmarks de decodificación trazada sobre Blackhole `p300c` a 180 W con 1, 2 y 4 chips.

Su relevancia es práctica: permite desplegar un modelo de generación de texto de la familia clairic-flash sobre hardware Tenstorrent sin pasar por CUDA, con cuantización de bloque específica para los núcleos Tensix y datos medidos de rendimiento y consumo energético. El proyecto es una iniciativa comunitaria independiente y no está afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Cloudflare/clairic-flash); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens en las pruebas publicadas (`max_seq=4224`); contexto máximo del modelo base no disponible |
| Tipos de cuantizacion | Block-floating-point: `ttnn.bfloat4_b` y `ttnn.bfloat8_b`; normas y embeddings en `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles empaquetados `ttnn` (block-floating-point) en safetensors; no se distribuyen GGUF ni safetensors BF16 estándar |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clairic-flash, un transformer de generación de texto. Esta publicación es una cuantización post-entrenamiento (relación `quantized` respecto al base) orientada a la arquitectura Tensix de Tenstorrent: los pesos se almacenan como tiles en formato block-floating-point, donde cada bloque comparte un exponente y los elementos mantienen mantisa de 4 u 8 bits. En la variante BFP4 las capas MLP usan `bfloat4_b` y la atención `bfloat8_b`; en BFP8 todas las capas lineales del decodificador usan `bfloat8_b`. Normas y embeddings permanecen en `bf16` en ambas variantes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La cuantización se evalúa con métricas de fidelidad frente a BF16: BFP4 alcanza una KL media de 0,032305 y un top-1 del 91,99 %, mientras que BFP8 obtiene KL media de 0,001155 y top-1 del 98,64 %. En ambos casos se reporta paridad 32/32 en decodificación greedy frente a la referencia en CPU, con PCC mínimo por capa de 0,999994 (BFP4) y 0,999993 (BFP8).

## Capacidades

- Generación de texto autoregresiva en modo decodificación simple (`plain decode`), con un único usuario en las pruebas publicadas.
- Ejecución nativa sobre Tenstorrent Blackhole mediante `tt-metal`/`ttnn` y los repositorios `tensix-runner` y `tensix-kernels`.
- Soporte de paralelismo tensorial: TP2 (2 chips) y TP4 (4 chips) en la variante BFP4.
- Prefill y decodificación trazada con `--kernels` (pp512 y tg128/tg512).
- Capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes o modo thinking: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inferencia de texto sobre hardware Tenstorrent: cargar `bfp4-packed/` o `bfp8-packed/` directamente en Blackhole con `tensix-runner run <carpeta> --kernels --prompt "..."` para servir generación de texto sin GPU NVIDIA. Es adecuado porque los pesos ya están en formato de tile `ttnn` y no requieren conversión en tiempo de ejecución.
- Evaluación de precisión de cuantización: usar las métricas KL y top-1 publicadas (BFP4: 0,032305 / 91,99 %; BFP8: 0,001155 / 98,64 %) para decidir entre la variante de 9,029 GB y la de 11,445 GB según la tolerancia de calidad exigida.
- Despliegue con presupuesto energético ajustado: con 1 chip Blackhole a 180 W TDP, BFP4 consume 76,9 W y 1,359 J/token en tg128, lo que permite planificar instalaciones con límite de potencia por nodo.
- Escalado multi-chip: usar TP2 o TP4 en BFP4 para aumentar el throughput de decodificación (de 55,49 tok/s con 1 chip a 81,02 tok/s con 2 y 93,21 tok/s con 4 en tg128 d0), útil cuando la latencia por token es el cuello de botella.
- Procesamiento de prompts largos: el prefill pp512 alcanza 2.929,27 tok/s en 1 chip y 4.267,75 tok/s en 2 chips con BFP4, adecuado para cargar contexto de hasta 4.224 tokens antes de generar.
- Integración en pipelines de I+D con hardware alternativo: servir como referencia reproducible para comparar el rendimiento de Tenstorrent frente a GPUs en tareas de generación de texto, dado que el repositorio publica potencia, energía por token y paridad greedy.
- Prototipado de aplicaciones de texto con licencia permisiva: al ser Apache 2.0, puede incorporarse a productos internos o comerciales siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

Los datos publicados corresponden a Blackhole `p300c` a 180 W TDP, decodificación trazada con `--kernels`, `max_seq=4224`, decodificación simple y un solo usuario.

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energía (J/tok) | Paridad vs CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 2.929,27 | 55,49 | 54,59 | 56,56 | 76,9 | 1,359 | 32/32 greedy (PCC mín. 0,999994) |
| `bfp4-packed/` | 2 | 4.267,75 | 81,02 | 79,52 | 86,69 | 136,5 | 1,575 | 32/32 greedy (PCC mín. 0,999994) |
| `bfp4-packed/` | 4 | 1.789,47 | 93,21 | 93,78 | 115,77 | 237,6 | 2,052 | 32/32 greedy (PCC mín. 0,999994) |
| `bfp8-packed/` | 1 | 2.786,32 | 45,31 | 44,41 | 45,61 | 74,6 | 1,637 | 32/32 greedy (PCC mín. 0,999993) |

| Carpeta | Formato | Tamaño (GB) | KL media vs BF16 | Top-1 |
|---|---|---:|---:|---:|
| Xylolabs BFP4 `bfp4-packed/` | MLP `bfloat4_b`, atención `bfloat8_b`, normas/embeddings `bf16` | 9,029 | 0,032305 | 91,99 % |
| Xylolabs BFP8 `bfp8-packed/` | Lineales del decodificador `bfloat8_b`, normas/embeddings `bf16` | 11,445 | 0,001155 | 98,64 % |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole, en concreto chips `p300c` a 180 W TDP; el repositorio cita TT-QuietBox 2 como plataforma de prueba.
- Huella de pesos: 9,029 GB para `bfp4-packed/` y 11,445 GB para `bfp8-packed/`; el repositorio completo ocupa 20,4 GB.
- Configuraciones validadas: 1 chip (BFP4 y BFP8), 2 chips TP2 y 4 chips TP4 (solo BFP4).
- No compatible con CUDA: los pesos están en formato de tile `ttnn`, por lo que no se pueden cargar directamente en GPUs NVIDIA ni en `llama.cpp`, Ollama, vLLM o TGI.
- Despliegue: `tensix-runner` (commit `ce67aea` para 1 chip, `f80b900` para 2 y 4 chips) junto con `tensix-kernels`, sobre `tt-metal`/`ttnn`.
- Throughput de referencia: 55,49 tok/s (1 chip BFP4), 81,02 tok/s (2 chips), 93,21 tok/s (4 chips) en tg128 d0; 45,31 tok/s con 1 chip en BFP8.
- Eficiencia energética: 1,359 J/token con 1 chip BFP4, 1,575 J/token con 2 chips y 2,052 J/token con 4 chips; 1,637 J/token con 1 chip BFP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clairic-flash-Tenstorrent-Tensix BFP4 | no disponible | 4.224 en pruebas | KL 0,032305; top-1 91,99 %; 55,49 tok/s (1 chip) | Apache 2.0 | Hugging Face, formato `ttnn` |
| clairic-flash-Tenstorrent-Tensix BFP8 | no disponible | 4.224 en pruebas | KL 0,001155; top-1 98,64 %; 45,31 tok/s (1 chip) | Apache 2.0 | Hugging Face, formato `ttnn` |
| Cloudflare/clairic-flash (base) | no disponible | no disponible | Referencia BF16 frente a la que se mide la cuantización | no disponible | Hugging Face |
| Alternativas de otros autores para el mismo modelo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoría en parámetros o benchmarks estándar.

## Limitaciones y advertencias

- Los pesos están en formato block-floating-point empaquetado para Tensix; no son utilizables en GPUs NVIDIA, AMD ni en runtimes de propósito general como `llama.cpp`, vLLM, TGI u Ollama.
- El contexto máximo validado en los benchmarks es de 4.224 tokens; no se documenta el comportamiento por encima de esa longitud.
- La variante BFP4 reduce la fidelidad de forma apreciable: top-1 del 91,99 % y KL de 0,032305 frente a BF16, lo que puede degradar tareas sensibles a la precisión.
- Los benchmarks se han medido con decodificación simple, un único usuario y decodificación trazada con `--kernels`; no hay datos de concurrencia, batching ni cargas multiusuario.
- En 4 chips el prefill pp512 cae a 1.789,47 tok/s frente a 2.929,27 tok/s con 1 chip, y la energía por token sube a 2,052 J/token; el escalado no es lineal.
- No hay información sobre idiomas soportados, sesgos, tasas de alucinación ni evaluaciones de seguridad.
- El proyecto es comunitario e independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc. y no hay afiliación ni respaldo.
- Aunque la licencia publicada es Apache 2.0, no se detallan las condiciones del modelo base Cloudflare/clairic-flash; conviene verificar la licencia del base antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
