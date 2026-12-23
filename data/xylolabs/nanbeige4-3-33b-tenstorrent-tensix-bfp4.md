# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Nanbeige4.3-33B, desarrollada por Xylolabs, empaquetada especificamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base Nanbeige4.3-33B es un transformer de 33.000 millones de parametros orientado a generacion de texto en ingles y chino, y esta version aplica block floating point de 4 bits (bfloat4_b) en las capas de atencion y MLP, manteniendo el resto en bf16.

El objetivo de esta publicacion es ofrecer pesos listos para ejecutarse en hardware Tenstorrent mediante `tensix-runner`, con tiles Tensix empaquetados en el directorio `bfp4-packed/`. Es relevante porque permite desplegar un modelo de 33B en NPUs Tensix con una huella de memoria reducida (22,1 GB empaquetados) y una degradacion medida de KL de 0,0702 frente a BF16, lo que facilita la evaluacion de modelos grandes en hardware no-GPU.

La cuantizacion se ha calibrado sobre 16.220 posiciones de WikiText-2 y Wikipedia en coreano, y se distribuye bajo licencia Apache 2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LLaMA-like, segun tags del repo) |
| Parametros totales | 33B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (block floating point 4 bits) en atencion y MLP; bf16 en el resto |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix en `bfp4-packed/`; desempaquetables a bf16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de 33B parametros con arquitectura tipo LLaMA (el tag `llama` aparece en el repositorio). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta version es la cuantizacion block floating point a 4 bits (`bfloat4_b`) aplicada a las proyecciones de atencion y MLP, con el resto de pesos en bf16. Los pesos se empaquetan como tiles Tensix nativos para los NPUs Wormhole y Blackhole, y se ejecutan mediante `tensix-runner` sobre TT-NN. La fidelidad frente al modelo en BF16 se mide con divergencia KL media de 0,0702 sobre 16.220 posiciones (WikiText-2 test y Wikipedia en coreano). En decodificacion greedy-32, la coincidencia con transformers es de 30+2/32 en 1 chip y 4 chips, y 31+1/32 en 2 chips, con PCC por capa >= 0,999987.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y respuesta a preguntas de proposito general (heredadas del modelo base).
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner`.
- Desempaquetado a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue del modelo en TT-QuietBox 2 (Blackhole) usando `tensix-runner`, aprovechando el formato empaquetado para evitar conversion en tiempo de ejecucion.
- Evaluacion de cuantizacion BFP4: comparacion de la fidelidad (KL 0,0702) frente a BF16 y a otras tecnicas de cuantizacion en el mismo hardware.
- Servicio de generacion de texto en ingles y chino en entornos con NPUs Tensix como alternativa a GPUs.
- Escalado multi-chip: configuraciones TP2 y TP4 documentadas con throughput de decodificacion de 37,48 y 46,05 tok/s (tg128) respectivamente.
- Investigacion en eficiencia energetica: el modelo reporta 3,976 J/token en 1 chip y 4,350 J/token en 2 chips, util para estudios de coste energetico.
- Pipeline de conversion y validacion: uso de `tensix-bfp-gptq` para desempaquetar a BF16 y validar capa por capa (PCC >= 0,999987) antes de desplegar.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W por placa, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 711,76 | 22,62 | 21,18 | 22,92 | 91,1 | 3,976 |
| `bfp4-packed/` | 2 | 702,24 | 37,48 | 34,59 | 38,51 | 167,5 | 4,350 |
| `bfp4-packed/` | 4 | 627,00 | 46,05 | 42,48 | 48,29 | 285,8 | 5,918 |

Fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| KL media a BF16 | 0,0702 |
| Posiciones evaluadas | 16.220 (WikiText-2 test + Wikipedia en coreano) |
| Coincidencia greedy-32 (1c/4c) | 30+2/32 |
| Coincidencia greedy-32 (2c) | 31+1/32 |
| PCC minimo por capa | >= 0,999987 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: 22,1 GB empaquetados en `bfp4-packed/` (tamano del repo: 22,1 GB).
- Hardware objetivo: NPUs Tenstorrent Tensix, concretamente Wormhole y Blackhole; probado en TT-QuietBox 2 con 1, 2 y 4 chips Blackhole p300c.
- No esta pensado para GPU consumer; requiere el runtime `tensix-runner` y kernels `tensix-kernels`.
- Despliegue: `tensix-runner` sobre TT-NN 0.83.0; desempaquetado a BF16 con `tensix-bfp-gptq` para otros entornos.
- Latencia y throughput: prefill 711,76 tok/s (1 chip), decodificacion 22,62 tok/s (1 chip) a 46,05 tok/s (4 chips); sostenido hasta 48,29 tok/s con 4 chips.
- Consumo: 91,1 W (1 chip), 167,5 W (2 chips), 285,8 W (4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 | 33B | no disponible | Tensix BFP4 empaquetado | apache-2.0 | Tensix (Wormhole/Blackhole) |
| Nanbeige/Nanbeige4.3-33B (base) | 33B | no disponible | BF16 safetensors | apache-2.0 | GPU/CPU |
| Otras cuantizaciones del base | 33B | no disponible | no disponible | apache-2.0 | GPU/CPU |

La informacion disponible no incluye resultados comparativos frente a otros modelos de 33B ni frente a otras cuantizaciones del mismo base; el repositorio menciona "rivals" en `BENCHMARKS.md`, pero no se detallan en la model card.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0702 frente a BF16; no es una copia exacta del modelo base.
- El modelo solo soporta ingles y chino; no se documenta cobertura multilingue adicional.
- No se dispone de datos sobre sesgos, riesgo de alucinacion ni comportamiento en contextos largos.
- El formato empaquetado es especifico de Tenstorrent Tensix; fuera de ese hardware requiere desempaquetar a BF16.
- Requiere versiones concretas de `tensix-runner`, `tensix-kernels` y TT-NN (0.83.0) para reproducir los resultados publicados.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en un fichero `NOTICE`.
- El recuento de parametros de 33B no ha sido verificado por la plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
