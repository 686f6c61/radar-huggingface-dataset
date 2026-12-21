# Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix

## Resumen

Cosmos3-Nano-Tenstorrent-Tensix es una cuantizacion del backbone de texto del modelo nvidia/Cosmos3-Nano, empaquetada en tiles Tensix por Xylolabs para su ejecucion en NPUs Tenstorrent (Wormhole y Blackhole). El modelo base, segun la model card, tiene como inicializacion Qwen3-VL-8B, lo que situa el backbone en torno a los 8.000 millones de parametros. Esta version no es un modelo nuevo, sino una adaptacion de pesos a formatos de bloque flotante (bfloat4_b y bfloat8_b) propietarios de la arquitectura Tensix, con el resto de capas en bf16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8.000 millones de parametros sobre hardware Tenstorrent en lugar de GPUs NVIDIA, con dos variantes de cuantizacion que equilibran tamano y fidelidad: una BFP4 de 6,409 GB con KL medio de 0,03028 y una BFP8 de 9,881 GB con KL medio de 0,00078, medidas sobre 16.272 posiciones de WikiText-2 y Wikipedia en coreano. La model card incluye datos de rendimiento reales en Blackhole p300c (180 W TDP), con throughput de hasta 126,35 tokens/s en configuracion TP2 con BFP4.

El proyecto es independiente y no esta afiliado a Tenstorrent Inc. La licencia es OpenMDW-1.1, heredada del modelo base, con terminos Apache 2.0 aplicables por la inicializacion Qwen3-VL-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto de nvidia/Cosmos3-Nano; inicializado desde Qwen3-VL-8B) |
| Parametros totales | No disponible de forma explicita; el modelo base se inicializa desde un modelo de ~8.000 millones de parametros |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto en bf16 |
| Idiomas soportados | No disponible (evaluado en ingles y coreano) |
| Licencia | OpenMDW-1.1 (con terminos Apache 2.0 heredados de Qwen3-VL-8B) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (packed); incluye utilidad de desempaquetado a bf16 |
| Tamano del repo | 13,8 GB |
| Variantes | text-bfp4-packed (6,409 GB, KL 0,03028); text-bfp8-packed (9,881 GB, KL 0,00078) |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Software requerido | TT-NN 0.83.0, tt-metal, ttnn, tt-forge, tensix-runner |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ con formatos de bloque flotante) del backbone de texto de nvidia/Cosmos3-Nano. Las capas de atencion y MLP se almacenan en bfloat4_b o bfloat8_b, formatos de bloque flotante nativos de Tensix, mientras que el resto de capas permanecen en bf16. Los pesos se empaquetan en tiles Tensix para su ejecucion directa sobre NPUs Wormhole y Blackhole mediante TT-NN y el runner tensix-runner.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card si documenta la metodologia de evaluacion de la cuantizacion: el KL medio se calcula sobre 16.272 posiciones que abarcan el conjunto de test de WikiText-2 y Wikipedia en coreano, tanto en formato plano como con plantilla de chat. La fidelidad de la variante BFP8 es muy alta (KL 0,00078), mientras que BFP4 introduce una degradacion mayor pero controlada (KL 0,03028) a cambio de reducir el tamano a 6,409 GB. La decodificacion codiciosa de 32 tokens coincide con transformers en 32/32 casos para BFP4 y BFP8 en TP4, y en 31+1/32 para BFP8 en 1 chip y TP2, con PCC minimo >= 0,999987.

## Capacidades

- Generacion de texto en el backbone de Cosmos3-Nano.
- Ejecucion sobre NPUs Tenstorrent Wormhole y Blackhole mediante TT-NN y tensix-runner.
- Dos niveles de cuantizacion seleccionables segun el compromiso entre memoria y fidelidad.
- Desempaquetado a bf16 mediante la utilidad `tensix_bfp.packed unpack` para inspeccion o conversion.
- Evaluacion multilingue documentada en ingles y coreano.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del backbone de texto en NPUs Wormhole o Blackhole usando tensix-runner, evitando dependencia de GPUs NVIDIA y aprovechando el formato nativo de tiles Tensix.
- Servicio de generacion de texto en produccion con BFP8: la variante de 9,881 GB con KL 0,00078 es adecuada cuando la fidelidad respecto al modelo base es prioritaria y hay memoria suficiente en el acelerador.
- Despliegue con restricciones de memoria con BFP4: la variante de 6,409 GB permite ejecutar el modelo en configuraciones de un solo chip Blackhole p300c con throughput de 80,96 tokens/s en tg128 y 84,71 tokens/s en regimen estable.
- Escalado multi-chip con tensor parallelism: la model card documenta configuraciones TP2 y TP4 con FABRIC_1D_RING, alcanzando 126,35 tokens/s estables en TP2 con BFP4, util para servir cargas concurrentes.
- Evaluacion comparativa de cuantizacion: el par BFP4/BFP8 con metricas KL sobre WikiText-2 y Wikipedia coreana sirve como referencia para validar tecnicas de cuantizacion en arquitecturas Tensix.
- Investigacion en eficiencia energetica: los datos de vatios y julios por token (0,981 J/tok en BFP4 1 chip; 1,483 J/tok en BFP8 1 chip) permiten analizar el coste energetico de la inferencia en NPUs de bajo TDP.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c (180 W TDP), batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0:

| Variante | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp4-packed | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| text-bfp4-packed | 2 | 5.872,43 | 118,33 | 100,89 | 126,35 | 149,7 | 1,185 |
| text-bfp4-packed | 4 | 7.570,38 | 114,91 | 101,43 | 123,76 | 228,8 | 1,848 |
| text-bfp8-packed | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |
| text-bfp8-packed | 2 | 4.918,79 | 83,99 | 74,93 | 89,48 | 154,5 | 1,727 |
| text-bfp8-packed | 4 | 7.020,36 | 97,80 | 87,86 | 102,54 | 249,6 | 2,435 |

Metricas de fidelidad de la cuantizacion:

| Variante | Tamano empaquetado | KL medio |
|---|---:|---:|
| text-bfp4-packed | 6,409 GB | 0,03028 |
| text-bfp8-packed | 9,881 GB | 0,00078 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (no GPUs NVIDIA).
- Memoria: 6,409 GB empaquetados para BFP4 y 9,881 GB para BFP8; el modelo base en bf16 ocupa el espacio correspondiente a ~8.000 millones de parametros, no disponible de forma explicita.
- Configuracion de referencia: Blackhole p300c con 180 W TDP, 1 chip para BFP4 y BFP8, escalable a TP2 y TP4 con FABRIC_1D_RING.
- Software: TT-NN 0.83.0, tt-metal, ttnn, tt-forge, tensix-runner y las librerias de kernels tensix-kernels.
- Despliegue: `hf download` del directorio packed y ejecucion con `tensix-runner run`; desempaquetado opcional a bf16 con `tensix_bfp.packed unpack`.
- Latencia y throughput: documentados en la tabla de benchmarks (ver seccion anterior); no hay datos de latencia en milisegundos.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Tenstorrent-Tensix (BFP4/BFP8) | ~8.000 M (base Qwen3-VL-8B) | No disponible | Tenstorrent Wormhole/Blackhole | OpenMDW-1.1 + Apache 2.0 | Hugging Face, 57 descargas |
| nvidia/Cosmos3-Nano | No disponible | No disponible | GPU convencional | OpenMDW-1.1 | Hugging Face (modelo base) |
| Qwen3-VL-8B-Instruct | ~8.000 M | No disponible | GPU convencional | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de rendimiento de los modelos base ni de Qwen3-VL-8B en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una degradacion medible (KL 0,03028 frente a 0,00078 de BFP8); no es adecuada cuando se requiere maxima fidelidad al modelo base.
- El modelo esta empaquetado para Tensix; no es ejecutable directamente en GPUs convencionales sin desempaquetar a bf16 y perder la ventaja de formato.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma mas alla de la evaluacion en ingles y coreano.
- La licencia OpenMDW-1.1 se combina con terminos Apache 2.0 heredados de Qwen3-VL-8B; es necesario revisar ambas para uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los datos de rendimiento corresponden a una configuracion concreta (TT-NN 0.83.0, batch 1, decodificacion trazada sin MTP) y pueden variar con otras versiones de software o configuraciones.
- No hay informacion sobre soporte de tool calling, agentes, vision ni modo de razonamiento extendido; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/cosmos3-nano-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia Qwen heredada: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
- Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper Cosmos 3: https://arxiv.org/html/2606.02800v2#S2.T2
