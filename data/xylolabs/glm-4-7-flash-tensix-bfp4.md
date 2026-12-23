# Xylolabs/GLM-4.7-Flash-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tensix-BFP4 es una cuantizacion de GLM-4.7-Flash (modelo base de zai-org) realizada por Xylolabs para aceleradores Tenstorrent Tensix. El repositorio publica pesos empaquetados en tiles con formato block floating point `bfloat4_b` (bfp4) para los modulos MLA, MLP densos y MLP enrutados/compartidos, dejando el resto en `bf16`/`float32`. La cuantizacion cubre 16.288 posiciones de validacion en ingles y coreano con una divergencia media KL de 0,093059 respecto a BF16.

El modelo base pertenece a la familia GLM-4.7-Flash con arquitectura `glm4_moe_lite`, un transformer de mezcla de expertos (MoE) orientado a generacion de texto en ingles y chino. Esta variante no es un checkpoint para GPU convencional: esta pensada para ejecutarse con `tensix-runner` sobre chips Blackhole (p300c) en configuraciones de 1, 2 y 4 chips, con decodificacion trazada y kernels optimizados. Su relevancia radica en demostrar inferencia de un MoE cuantizado a 4 bits sobre hardware no-GPU con metricas de rendimiento y consumo energetico publicadas.

El repositorio ocupa 20,7 GB en pesos empaquetados. La licencia es MIT, heredada del modelo upstream, y el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`glm4_moe_lite`) con atencion MLA |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas usan `max_seq=4224`) |
| Tipos de cuantizacion | `bfloat4_b` (block floating point) en MLA, MLP densos y MLP enrutados/compartidos; resto en `bf16`/`float32` |
| Idiomas soportados | ingles, chino |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles (`bfp4-packed/`); desempaquetables a BF16 para Transformers >= 5.22.2 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia GLM-4.7-Flash, identificado en los tags como `glm4_moe_lite`, con atencion multi-cabeza latente (MLA) y capas MLP densas, enrutadas y compartidas. Xylolabs no entrena el modelo: parte de `zai-org/GLM-4.7-Flash` y aplica una cuantizacion post-entrenamiento a block floating point de 4 bits (`bfloat4_b`) sobre los modulos MLA y MLP, manteniendo el resto en `bf16` o `float32`.

La cuantizacion se valida con una divergencia KL media de 0,093059 frente al modelo en BF16, medida sobre 16.288 posiciones de WikiText-2 (test) y Wikipedia en coreano. Los pesos se almacenan empaquetados en tiles especificos de la arquitectura Tensix y se desempaquetan a BF16 mediante `python -m tensix_bfp.packed unpack` para su uso en Transformers. No se documentan datos de entrenamiento, tokens vistos ni procesos de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento y generacion de codigo heredados del modelo base GLM-4.7-Flash (no se detallan capacidades especificas en la model card).
- Ejecucion sobre aceleradores Tenstorrent Blackhole (p300c) mediante `tensix-runner`, con modos eager y trazado (`--trace`) y kernels optimizados (`--kernels`).
- Paralelismo de tensor (TP2 y TP4) para repartir el modelo entre 2 y 4 chips.
- Desempaquetado a BF16 para inferencia estandar con Transformers >= 5.22.2.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent Blackhole: el modelo esta empaquetado para ejecutarse en TT-QuietBox 2 con 1, 2 o 4 chips p300c a 180 W TDP, alcanzando 44,23 tok/s en decodificacion trazada con 1 chip y 56,52 tok/s con TP4.
- Evaluacion de cuantizacion bfp4 en produccion: util para investigadores que quieran medir el impacto de block floating point de 4 bits frente a BF16 (KL media de 0,093) en un MoE real.
- Despliegue de bajo consumo: con 35,2 W y 3,403 J/token en modo eager de 1 chip, es adecuado para escenarios donde la eficiencia energetica prima sobre la latencia.
- Servicio de generacion de texto bilingue ingles/chino en entornos con aceleradores Tensix, aprovechando el soporte nativo de ambos idiomas.
- Prototipado de pipelines de decodificacion especulativa o trazada: el runner expone modos `--trace` y `--kernels` con verificacion de equivalencia eager/trazado (32/32 coincidencias, PCC minimo 0,999957 en 1 chip).
- Investigacion de portabilidad de MoE a hardware no-GPU: sirve como referencia para portar modelos GLM-4.7 a arquitecturas Tensix y comparar throughput (pp512 de 350,83 tok/s en 1 chip) con GPUs.

## Benchmarks y rendimiento

Rendimiento medido en Blackhole p300c a 180 W TDP, batch 1, decodificacion simple, `max_seq=4224`:

| Configuracion | Chips | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | traced, `--kernels` | 350,83 | 44,23 | 38,67 | - | - |
| `bfp4-packed/` | 2 | traced, `--kernels` | 470,90 | 49,89 | 44,38 | - | - |
| `bfp4-packed/` | 1 | eager, `--kernels` | 353,56 | 6,74 | 7,81 | 35,2 | 3,403 |
| `bfp4-packed/` | 2 | eager, `--kernels` | 474,48 | 8,71 | 8,59 | - | - |
| `bfp4-packed/` | 4 | eager, `--kernels` | 531,96 | 8,12 | 8,05 | 149,8 | 18,341 |
| `bfp4` (TP4) | 4 | traced, `--kernels` | 616,40 | 56,52 | 46,78 | 164,3 | 2,926 |

Calidad de cuantizacion: KL media de 0,093059 frente a BF16 sobre 16.288 posiciones (WikiText-2 test y Wikipedia en coreano).

## Requisitos de hardware

- VRAM/espacio: el repositorio ocupa 20,7 GB en pesos empaquetados; no se indica el consumo de memoria en ejecucion.
- Hardware objetivo: chips Tenstorrent Blackhole p300c (TT-QuietBox 2), en configuraciones de 1, 2 o 4 chips con TP2/TP4.
- GPU consumer: no aplica; los pesos estan empaquetados en tiles Tensix y no son directamente cargables en GPU sin desempaquetar a BF16.
- Despliegue: `tensix-runner` (v0.2.0 o superior para decodificacion trazada) sobre TT-Metal/TTNN; alternativa de desempaquetado a BF16 para Transformers >= 5.22.2.
- Latencia y throughput: ver tabla de benchmarks (44,23 tok/s en 1 chip trazado; 56,52 tok/s en TP4 trazado; 6,74 tok/s en eager de 1 chip).
- Consumo: 35,2 W en eager de 1 chip; 149,8 W en eager de 4 chips; 164,3 W en TP4 trazado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tensix-BFP4 | no disponible | no disponible | 44,23 tok/s (1 chip traced) | MIT | Hugging Face |
| zai-org/GLM-4.7-Flash (BF16) | no disponible | no disponible | referencia de calidad (KL 0) | MIT | Hugging Face |
| Otros MoE cuantizados a 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no incluye comparativas con modelos alternativos; solo se dispone del modelo base en BF16 como referencia de calidad.

## Limitaciones y advertencias

- Los pesos estan empaquetados para Tensix; no son utilizables directamente en GPU ni en llama.cpp sin desempaquetar a BF16.
- La cuantizacion introduce una divergencia KL media de 0,093059 frente a BF16, lo que puede degradar tareas sensibles a precision.
- Solo se soportan ingles y chino; no hay cobertura multilingue documentada.
- El modelo base es un MoE; no se publican parametros totales ni activos verificados, lo que dificulta estimar coste de inferencia fuera de Tensix.
- La validacion de cuantizacion se limita a 16.288 posiciones de WikiText-2 y Wikipedia en coreano; no cubre dominios como codigo o matematicas.
- Proyecto comunitario independiente; no afiliado ni respaldado por Tenstorrent Inc.
- Las metricas de rendimiento dependen de versiones concretas de `tensix-runner` (2026-12-13, 2026-12-19, 2026-12-21) y de los chips p300c a 180 W TDP.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.7-flash-tenstorrent-tensix/
