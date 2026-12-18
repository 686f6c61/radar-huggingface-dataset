# Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4

## Resumen

Arete-27B-Tenstorrent-Tensix-BFP4 es una versión cuantizada en formato block floating point (BFP) del modelo NousResearch/Arete-27B, un ajuste supervisado (SFT) del modelo Qwen/Qwen3.8-27B. La cuantización la ha desarrollado Xylolabs y está empaquetada específicamente para NPUs Tenstorrent Tensix (Wormhole y Blackhole), con los pesos organizados en tiles Tensix y una precisión por carpeta.

El modelo resuelve un problema concreto de despliegue: llevar un modelo de 27B de parámetros a aceleradores Tenstorrent con pérdida de calidad controlada. Se distribuye en dos variantes: `bfp4-packed/` (atención, DeltaNet y MLP en `bfloat4_b`, LM head en `bfloat8_b`, resto en `bf16`) y `bfp8-packed/` (atención, DeltaNet y MLP en `bfloat8_b`, resto en `bf16`). La variante BFP4 ocupa 18,572 GB empaquetada y presenta una KL media de 0,02909 frente a BF16; la BFP8 ocupa 31,927 GB con una KL media de 0,00071, medida sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano.

Es relevante porque demuestra un pipeline de cuantización reproducible (herramientas `tensix-bfp-gptq` y `tensix-runner`, kernels `tensix-kernels` sobre TT-NN 0.83.0) con métricas de fidelidad y rendimiento medidas en hardware Blackhole real, incluyendo escalado de 1 a 4 chips.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (derivada de Qwen/Qwen3.8-27B, según la model card) |
| Parametros totales | 27B (según el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4), `bfloat8_b` (BFP8), `bf16`; block floating point empaquetado en tiles Tensix |
| Idiomas soportados | no disponible (la evaluación de KL incluye WikiText-2 y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetado a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo es una cuantización del base NousResearch/Arete-27B, que a su vez es un ajuste supervisado de Qwen/Qwen3.8-27B. La model card menciona explícitamente capas de atención, DeltaNet y MLP como los bloques que se cuantizan a `bfloat4_b` o `bfloat8_b`, mientras que el resto de pesos permanece en `bf16`. El LM head se mantiene en `bfloat8_b` incluso en la variante BFP4.

La cuantización emplea block floating point (BFP) con precisión por carpeta y empaquetado en tiles Tensix para su ejecución en NPUs Tenstorrent Wormhole y Blackhole. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponderían al modelo base y no se incluyen aquí.

## Capacidades

- Generación de texto en el pipeline `text-generation`.
- Razonamiento y conversación multi-turno (la evaluación de KL incluye plantilla de chat, "chat-templated").
- Ejecución en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante TT-NN y `tensix-runner`.
- Desempaquetado a BF16 para inspección o ejecución con `transformers` (la model card indica que la decodificación greedy-32 coincide con `transformers`, 32/32).
- Soporte de decodificación con MTP (multi-token prediction) desactivada por defecto en los benchmarks ("plain traced decode (MTP off)").
- Capacidades multilingües: no disponibles como lista explícita; la evaluación incluye coreano.
- Tool calling, function calling, agentes y visión: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia en NPUs Tenstorrent Blackhole: desplegar el modelo en un TT-QuietBox 2 con 1, 2 o 4 chips usando la carpeta `bfp4-packed/`, obteniendo 21,09 tok/s de decodificación con 1 chip y 49,41 tok/s con 4 chips (tg128).
- Servicio de chat con presupuesto energético ajustado: la variante BFP4 consume 84,9 W con 1 chip y 3,877 J/token, lo que la hace adecuada para despliegues donde la eficiencia energética es crítica frente a la fidelidad máxima.
- Aplicaciones que exigen máxima fidelidad al modelo base: usar `bfp8-packed/` con KL media de 0,00071 frente a BF16, por ejemplo en generación de contenido donde pequeñas derivas de distribución son inaceptables.
- Evaluación y desarrollo de kernels: servir como caso de prueba para `tensix-kernels` y `tensix-runner`, comparando la salida greedy-32 contra `transformers` (coincidencia 32/32, PCC por capa >= 0,999975).
- Prototipado de pipelines de cuantización: reproducir el flujo con `tensix-bfp-gptq` (empaquetado y desempaquetado a BF16) para validar precisiones BFP4/BFP8 sobre otros modelos.
- Investigación en cuantización de bajo bit: analizar el compromiso entre tamaño empaquetado (18,572 GB en BFP4 frente a 31,927 GB en BFP8) y degradación de distribución medida por KL.
- Despliegue escalado horizontal: pasar de 1 a 4 chips Blackhole incrementa el prefill pp512 de 1.019,00 a 2.176,26 tok/s y la decodificación tg128 de 21,09 a 49,41 tok/s.

## Benchmarks y rendimiento

Calidad de cuantización (KL media frente a BF16 sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, plantilla plana y de chat):

| Variante | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 18,572 | 0,02909 |
| `bfp8-packed/` | 31,927 | 0,00071 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.019,00 | 21,09 | 20,58 | 21,91 | 84,9 | 3,877 |
| `bfp4-packed/` | 2 | 1.601,08 | 31,90 | 31,38 | 33,60 | 143,4 | 4,267 |
| `bfp4-packed/` | 4 | 2.176,26 | 49,41 | 48,67 | 52,75 | 262,2 | 4,971 |
| `bfp8-packed/` | 2 | 1.345,92 | 22,67 | 22,31 | 23,96 | 147,1 | 6,139 |
| `bfp8-packed/` | 4 | 1.530,87 | 36,57 | 36,53 | 40,00 | 281,6 | 7,040 |

Versiones empleadas: `tensix-runner` commits `ce67aea` (1 chip), `cdf96e7` (bfp4 2/4 chips) y `2e9d5c7` (bfp8 2/4 chips), con `tensix-kernels` sobre TT-NN 0.83.0. La coincidencia greedy-32 con `transformers` es 32/32 y el PCC por capa es >= 0,999975 en todas las filas.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole); los benchmarks se han medido en Blackhole p300c dentro de un TT-QuietBox 2.
- Tamaño empaquetado: 18,572 GB (BFP4) y 31,927 GB (BFP8); el repositorio completo ocupa 47,0 GB.
- VRAM en GPU no disponible: el modelo está empaquetado para NPUs Tensix, no para GPU; no se han publicado requisitos de VRAM para ejecución en GPU.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download` filtrando por carpeta (`--include "bfp4-packed/*"`).
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack ...` mediante `tensix-bfp-gptq`.
- Escalado: 1, 2 y 4 chips Blackhole con los rendimientos de la tabla anterior.
- Latencia y throughput: ver la tabla de benchmarks (por ejemplo, 21,09 tok/s de decodificación con 1 chip en BFP4 y 49,41 tok/s con 4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4 | 27B | no disponible | BFP4/BFP8 empaquetado Tensix | Apache 2.0 | KL 0,02909 (BFP4) / 0,00071 (BFP8); 21,09–49,41 tok/s decode en Blackhole |
| NousResearch/Arete-27B (base) | 27B | no disponible | BF16 (safetensors) | no disponible en la información | no disponible |
| Qwen/Qwen3.8-27B (base del base) | 27B | no disponible | BF16 (safetensors) | no disponible en la información | no disponible |

No se dispone de datos de benchmarks de los modelos base en la información proporcionada, por lo que la comparativa se limita a la relación de cuantización y a las métricas de fidelidad frente a BF16 publicadas por Xylolabs.

## Limitaciones y advertencias

- El modelo está empaquetado para NPUs Tenstorrent Tensix; no es directamente ejecutable en GPU sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- La variante BFP4 introduce una KL media de 0,02909 frente a BF16, órdenes de magnitud superior a la de BFP8 (0,00071); para tareas sensibles a la fidelidad conviene BFP8.
- Los benchmarks se han medido con batch 1 y decodificación trazada sin MTP; el rendimiento con MTP activada o con lotes mayores no está documentado.
- No se especifican sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información disponible.
- La licencia es Apache 2.0, igual que el modelo base, con modificaciones anotadas en `NOTICE`; no se indican restricciones adicionales para uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parámetros no está verificado en la información disponible; el tamaño de 27B proviene del nombre del modelo y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo base del base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo en Hugging Face
