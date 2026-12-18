# Xylolabs/gemma-4-12B-Tensix-BFP4

## Resumen

Xylolabs/gemma-4-12B-Tensix-BFP4 es una cuantizacion empaquetada de google/gemma-4-12B realizada por Xylolabs para aceleradores Tenstorrent Tensix (arquitectura Blackhole). El repositorio publica pesos en formato block-floating-point `bfloat4_b` y `bfloat8_b` para las capas de atencion y MLP, manteniendo el resto en BF16, con el objetivo de ejecutar el modelo en hardware Tenstorrent mediante el stack `tt-metal`/`ttnn` y el runner `tensix-runner`.

El modelo base es un any-to-any de 12B de parametros (segun el identificador) con soporte de texto e imagen, y esta cuantizacion reduce el tamano empaquetado a 10,297 GB (bfp4) y 15,746 GB (bfp8) frente a los 21,9 GB del repositorio completo. Es relevante porque demuestra inferencia de un modelo multimodal de 12B en chips Blackhole p300c de 180 W TDP con decodificacion greedy identica a Transformers en 32/32 tokens, lo que interesa a quienes despliegan LLM en hardware alternativo a GPU.

La licencia declarada es Apache 2.0, heredada del modelo base, y el proyecto se presenta como iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-12B); cuantizacion block-floating-point Tensix |
| Parametros totales | 12B (segun identificador del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (bfp4-packed), `bfloat8_b` (bfp8-packed), BF16 para capas no cuantizadas |
| Idiomas soportados | no disponible (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; desempaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado desde cero, sino de una cuantizacion post-entrenamiento (GPTQ, segun el repositorio `tensix-bfp-gptq`) del modelo google/gemma-4-12B. Las capas de atencion y MLP se almacenan en formato block-floating-point especifico de Tensix (`bfloat4_b` o `bfloat8_b`), mientras que el resto de pesos permanece en BF16. Los pesos se empaquetan en un layout consumible directamente por `ttnn` sobre chips Tenstorrent.

La model card no detalla la arquitectura interna del modelo base ni sus datos de entrenamiento, numero de tokens o procesos de alineacion (RLHF/DPO). La innovacion tecnica destacable es el formato de cuantizacion block-floating-point nativo de Tensix y el pipeline de empaquetado/desempaquetado (`tensix-bfp-gptq`), que permite ejecutar el modelo en Blackhole con `tensix-runner` y verificar fidelidad numerica mediante PCC y coincidencia de decodificacion greedy.

## Capacidades

- Generacion de texto y decodificacion autoregresiva (text decode trazado en Blackhole, batch 1).
- Entrada multimodal imagen + texto: la model card indica que `--image` funciona en Blackhole con `tensix-runner` `75a66da` o superior.
- Pipeline declarado `any-to-any`, coherente con el modelo base multimodal.
- Evaluacion de fidelidad en texto plano en ingles y coreano (8.184 posiciones en el calculo de KL).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking, audio ni razonamiento multi-paso.

## Casos de uso

- Inferencia en hardware Tenstorrent Blackhole: despliegue del modelo en TT-QuietBox 2 con 1, 2 o 4 chips p300c, usando `tensix-runner` para generacion de texto y para entrada imagen + texto.
- Evaluacion de cuantizacion en produccion: comparar `bfp4-packed` frente a `bfp8-packed` segun el compromiso entre tamano (10,297 GB vs 15,746 GB) y fidelidad (KL media 0,07334 vs 0,00201) antes de fijar una variante.
- Prototipado de asistentes multimodales en entornos con restricciones de consumo: el modelo cabe en chips de 180 W TDP, adecuado para laboratorios o nodos edge con aceleradores Tenstorrent.
- Validacion numerica de kernels: usar los puntos de control de PCC (>= 0,999984 en capas 0, 24 y 47) y la coincidencia greedy 32/32 para verificar integraciones de `ttnn` o cambios de version.
- Investigacion en formatos block-floating-point: el repositorio sirve como referencia reproducible para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en un modelo de 12B.
- Despliegue interno de un modelo any-to-any bajo licencia Apache 2.0, sin dependencias de GPU NVIDIA, en pipelines de inferencia batch 1 con decodificacion trazada.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion de texto trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner ce67aea`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.475,90 | 46,30 | 42,04 | 48,56 | 81,9 | 1,687 |
| `bfp4-packed/` | 2 | 3.402,06 | 69,77 | 65,35 | 75,61 | 145,0 | 1,917 |
| `bfp4-packed/` | 4 | 4.836,00 | 72,02 | 58,81 | 79,56 | 235,2 | 2,957 |
| `bfp8-packed/` | 1 | 1.764,55 | 31,26 | 30,39 | 32,80 | 82,1 | 2,504 |

Fidelidad de la cuantizacion (KL media sobre 8.184 posiciones de texto plano en ingles y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | Mean KL |
|---|---|---:|---:|
| `bfp4-packed/` | Attn y MLP `bfloat4_b`; resto BF16 | 10,297 | 0,07334 |
| `bfp8-packed/` | Attn y MLP `bfloat8_b`; resto BF16 | 15,746 | 0,00201 |

Verificacion: las capas 0, 24 y 47 alcanzan PCC >= 0,999984 y la decodificacion greedy coincide con Transformers en 32/32 tokens en todas las filas. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo esta disenado para chips Tenstorrent Tensix. El tamano empaquetado es de 10,297 GB (bfp4) y 15,746 GB (bfp8), y el repositorio completo ocupa 21,9 GB.
- GPU recomendadas: no se documentan GPU NVIDIA/AMD; el hardware objetivo son chips Tenstorrent Blackhole p300c (180 W TDP), configurados en 1, 2 o 4 chips (TT-QuietBox 2).
- Consumo y eficiencia: 81,9 W y 1,687 J/tok con 1 chip en bfp4; 145,0 W y 1,917 J/tok con 2 chips; 235,2 W y 2,957 J/tok con 4 chips.
- Despliegue: `tensix-runner` (>= ce67aea) sobre `tt-metal`/`ttnn` 0.83.0; descarga con `hf download` y ejecucion con `tensix-runner run <ruta>/bfp4-packed "<prompt>"`. Para imagen + texto se requiere `tensix-runner` 75a66da o superior.
- Desempaquetado: `tensix_bfp.packed unpack` (repositorio `tensix-bfp-gptq`) para recuperar pesos BF16.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-Tensix-BFP4 | 12B (segun identificador) | no disponible | bfp4/bfp8 empaquetado Tensix | Apache 2.0 | Tenstorrent Blackhole |
| google/gemma-4-12B | 12B (segun identificador) | no disponible | no disponible | Apache 2.0 (declarada por la cuantizacion) | GPU/CPU genericos |
| Xylolabs/gemma-4-12B-Tenstorrent-Tensix | 12B (segun identificador) | no disponible | Tensix empaquetado | Apache 2.0 | Tenstorrent |

La comparativa se limita a las variantes del mismo modelo base citadas en la model card; no se dispone de datos de rendimiento de terceros para comparar en igualdad de condiciones.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: KL media de 0,07334 en bfp4 frente a 0,00201 en bfp8; bfp4 es mas compacto pero menos preciso.
- Los datos de rendimiento son de batch 1 con decodificacion trazada y MTP desactivado; no representan throughput en serving concurrente.
- La evaluacion de fidelidad cubre solo texto plano en ingles y coreano (8.184 posiciones); no hay datos para otros idiomas ni para entradas de imagen.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto del modelo base en la informacion disponible.
- El proyecto es comunitario e independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Requiere el stack especifico `tensix-runner`/`ttnn` y versiones concretas; no es portable a GPU sin desempaquetar a BF16.
- La licencia Apache 2.0 se declara heredada del modelo base; conviene revisar `LICENSE` y `NOTICE` del repositorio antes de uso comercial.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/gemma-4-12B-Tensix-BFP4/blob/main/BENCHMARKS.md
