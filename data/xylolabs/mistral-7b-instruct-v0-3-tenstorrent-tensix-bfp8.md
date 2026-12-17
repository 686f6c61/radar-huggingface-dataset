# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 es una cuantizacion comunitaria de mistralai/Mistral-7B-Instruct-v0.3 empaquetada en tiles Tensix con precision block floating point, orientada a aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El repositorio distribuye dos variantes: BFP4 (atencion y MLP en `bfloat4_b`, resto en `bf16`, 4,466 GB empaquetados) y BFP8 (atencion y MLP en `bfloat8_b`, resto en `bf16`, 7,956 GB empaquetados). La ficha de Hugging Face corresponde a la variante BFP8.

El modelo resuelve un problema de despliegue: ejecutar un LLM de 7B parametros en hardware NPU de Tenstorrent con pesos ya empaquetados en el formato nativo de Tensix, evitando conversion en tiempo de ejecucion. Incluye datos de rendimiento medidos en Blackhole p300c (TT-QuietBox 2) con `tensix-runner` y `tensix-kernels`, ademas de una metrica de fidelidad KL frente a BF16 (0,00070 para BFP8; 0,03221 para BFP4) sobre 16.288 posiciones en ingles y coreano.

Es relevante para desarrolladores que evaluan alternativas a GPU CUDA en inferencia de bajo consumo: el modelo reporta 82 W y 0,995 J/token en BFP4 con un chip, y 2.160 tok/s de prefill en BFP8 con un chip. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral-7B-Instruct-v0.3); pesos empaquetados en tiles Tensix con block floating point |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en atencion y MLP, `bf16` en el resto) y BFP4 (`bfloat4_b` en atencion y MLP, `bf16` en el resto) |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp8-packed/`, `bfp4-packed/`); safetensors como tag del repo; desempaquetado a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del modelo base Mistral-7B-Instruct-v0.3, que conserva la arquitectura transformer decoder-only original. Xylolabs aplica cuantizacion block floating point (BFP) con el formato `bfloat8_b` (o `bfloat4_b` en la variante BFP4) exclusivamente a las capas de atencion y MLP, manteniendo el resto de pesos en `bf16`. Los pesos resultantes se empaquetan como tiles Tensix con una precision por carpeta, de modo que el runtime los carga directamente sin transformacion.

No se proporcionan datos sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre el procedimiento de cuantizacion mas alla del formato y la metrica de fidelidad. La fidelidad se mide como divergencia KL media frente a BF16 sobre 16.288 posiciones de WikiText-2 y Wikipedia en coreano, con texto plano y con plantilla de chat: 0,00070 para BFP8 y 0,03221 para BFP4. En Blackhole, la coincidencia greedy-32 con `transformers` es de 31/32 tokens en 1 chip BFP4 y 32/32 en 2 chips BFP4 y 1 chip BFP8, con PCC por capa >= 0,999987.

## Capacidades

- Generacion de texto en ingles y coreano (idiomas evaluados en la metrica KL); el resto de idiomas heredados del modelo base no se documenta.
- Razonamiento, codigo y matematicas heredados de Mistral-7B-Instruct-v0.3, sin evaluacion especifica en la informacion disponible.
- Ejecucion en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0.
- Soporte de decodificacion trazada (traced decode) con MTP desactivado en las mediciones reportadas.
- Paralelismo tensorial en 1, 2 y 4 chips (TP1, TP2, TP4) con coincidencia greedy verificada en 1 y 2 chips.
- Desempaquetado a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia de bajo consumo en borde: desplegar Mistral-7B-Instruct en un TT-QuietBox 2 con Blackhole p300c (limite de placa de 180 W), donde la variante BFP4 consume 82 W y 0,995 J/token con un chip, adecuado para entornos con restricciones termicas o electricas.
- Servicio de chat con prefill rapido: la variante BFP8 alcanza 2.160 tok/s en pp512 con un chip y 5.706 tok/s en BFP4 con dos chips, lo que reduce la latencia de primer token en prompts largos.
- Evaluacion de alternativas a GPU: comparar throughput y energia por token frente a despliegues CUDA en el mismo modelo base, usando las cifras de tg128, d4096 y potencia sostenida publicadas.
- Prototipado en investigacion de cuantizacion: la metrica KL frente a BF16 (0,00070 en BFP8, 0,03221 en BFP4) permite medir el coste de precision de BFP en un modelo instruct conocido.
- Despliegue multi-chip escalado: con TP2 en BFP4 se obtienen 125,54 tok/s en tg128 y 133,62 tok/s sostenidos, util para servir varias sesiones concurrentes en un nodo de dos chips.
- Validacion de kernels Tensix: el repositorio sirve como caso de prueba reproducible para `tensix-runner` y `tensix-kernels`, con coincidencia greedy-32 frente a `transformers` documentada.
- Flujo de conversion y auditoria: desempaquetar a BF16 con `tensix-bfp-gptq` para inspeccionar los pesos cuantizados o reempaquetar con otra precision.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.276,13 | 72,07 | 69,33 | 82,47 | 82,0 | 0,995 |
| `bfp8-packed/` | 1 | 2.160,43 | 43,47 | 38,73 | 53,81 | 86,3 | 1,605 |
| `bfp4-packed/` | 2 | 5.706,69 | 125,54 | 108,36 | 133,62 | 149,3 | 1,118 |
| `bfp4-packed/` | 4 | 8.029,99 | 124,11 | 119,51 | 126,84 | 208,0 | 1,640 |

Fidelidad frente a BF16:

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 4,466 | 0,03221 |
| `bfp8-packed/` | 7,956 | 0,00070 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole. Las mediciones se han realizado en Blackhole p300c (TT-QuietBox 2) con 1, 2 y 4 chips.
- VRAM: no aplica; el modelo se ejecuta en memoria de los chips Tensix, no en GPU. El tamano empaquetado es de 4,466 GB (BFP4) y 7,956 GB (BFP8).
- GPU: no disponible. No se documenta ejecucion en GPU CUDA; el repositorio esta orientado a `tensix-runner`.
- Consumo: 82,0 W (BFP4, 1 chip), 86,3 W (BFP8, 1 chip), 149,3 W (BFP4, 2 chips) y 208,0 W (BFP4, 4 chips), con limite de placa de 180 W por p300c.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput: prefill pp512 de 2.276,13 tok/s en 1 chip BFP4 y 8.029,99 tok/s en 4 chips BFP4; decode tg128 de 43,47 tok/s (BFP8, 1 chip) a 133,62 tok/s sostenidos (BFP4, 2 chips).
- Eficiencia: 0,995 J/token en BFP4 con 1 chip frente a 1,605 J/token en BFP8 con 1 chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3 Tensix BFP8 | No disponible | No disponible | BFP8 en atencion y MLP, BF16 en el resto | Tenstorrent Tensix (Wormhole, Blackhole) | Apache 2.0 | Hugging Face, 103 descargas |
| Xylolabs Mistral-7B-Instruct-v0.3 Tensix BFP4 | No disponible | No disponible | BFP4 en atencion y MLP, BF16 en el resto | Tenstorrent Tensix | Apache 2.0 | Mismo repo, carpeta `bfp4-packed/` |
| mistralai/Mistral-7B-Instruct-v0.3 (base) | 7B (segun nombre del modelo) | No disponible en la informacion | BF16 | GPU o CPU | Apache 2.0 | Hugging Face oficial |

No se dispone de datos de benchmarks comparativos frente al modelo base ni frente a cuantizaciones GGUF o AWQ en GPU en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio solo contiene pesos empaquetados para Tensix; no es directamente cargable en `transformers` ni en runtimes GPU sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- La variante BFP4 introduce una divergencia KL media de 0,03221 frente a BF16, muy superior a la de BFP8 (0,00070); puede degradar tareas sensibles a la precision.
- Las mediciones se han hecho con batch 1 y decodificacion trazada sin MTP; el rendimiento con lotes mayores o con MTP activado no se documenta.
- La coincidencia greedy-32 con `transformers` es de 31/32 en 1 chip BFP4, por lo que no hay equivalencia exacta en esa configuracion.
- La evaluacion de fidelidad cubre solo ingles y coreano; no hay datos para otros idiomas.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo cuantizado.
- El proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos ni el requisito de memoria a partir de el.
- La licencia Apache 2.0 se hereda del modelo base; las modificaciones estan anotadas en `NOTICE`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md dentro del repositorio de Hugging Face
- LICENSE y NOTICE: incluidos en el repositorio de Hugging Face
