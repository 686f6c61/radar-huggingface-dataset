# Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8 es una cuantizacion de los pesos de Qwen/Qwen2.5-14B-Instruct empaquetados como tiles de Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y el repositorio se distribuye con licencia Apache 2.0, la misma del modelo base.

El repositorio contiene dos variantes de precision en carpetas separadas: BFP8 (`bfp8-packed/`), donde las capas de atencion y MLP usan `bfloat8_b` y el resto queda en `bf16`, y BFP4 (`bfp4-packed/`), con `bfloat4_b` en gate/up del MLP y `bfloat8_b` en atencion y down del MLP. El objetivo es ejecutar el modelo de 14B en hardware Tenstorrent con bajo consumo energetico: la variante BFP8 ocupa 17,161 GB empaquetados y la BFP4 13,764 GB, con una divergencia media de KL frente a BF16 de 0,00248 y 0,10044 respectivamente.

Es relevante porque demuestra un flujo de cuantizacion block-floating-point orientado a NPUs de Tenstorrent, con herramientas propias de empaquetado (`tensix-bfp-gptq`) y de ejecucion (`tensix-runner`), y porque publica metricas de rendimiento y energia sobre Blackhole p300c (TT-QuietBox 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen2.5-14B-Instruct), pesos empaquetados como tiles Tensix |
| Parametros totales | 14B (heredados del modelo base; recuento del repo sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block-floating-point: `bfloat8_b` (BFP8) y `bfloat4_b`/`bfloat8_b` (BFP4), con capas residuales en `bf16` |
| Idiomas soportados | en (segun la model card; el calculo de KL incluye texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix por carpeta (`bfp8-packed/`, `bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen2.5-14B-Instruct, un transformer denso de 14B parametros. No se ha reentrenado: los pesos originales se transforman mediante un esquema de block-floating-point (BFP) que agrupa valores en bloques con exponente compartido, lo que permite representar `bfloat8_b` y `bfloat4_b` de forma compatible con las unidades de calculo Tensix.

La cuantizacion se aplica de forma selectiva: en BFP8, atencion y MLP pasan a `bfloat8_b` y el resto se mantiene en `bf16`; en BFP4, gate y up del MLP usan `bfloat4_b`, mientras atencion y down del MLP usan `bfloat8_b`. Los pesos se empaquetan en tiles Tensix mediante el repositorio `tensix-bfp-gptq`, que tambien permite desempaquetar a BF16. La divergencia frente al modelo en BF16 se mide con KL sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,00248 para BFP8 y 0,10044 para BFP4.

## Capacidades

- Generacion de texto en ingles, heredada de Qwen2.5-14B-Instruct.
- Razonamiento, codigo y matematicas propias del modelo base (no se documentan evaluaciones especificas en la model card).
- Soporte de tool calling y function calling del modelo base (no verificado en esta cuantizacion).
- Capacidades de agente y razonamiento multi-paso del modelo base (no verificado en esta cuantizacion).
- Multilingue limitado: la model card declara solo `en`, aunque el calculo de KL incluye coreano.
- Ejecucion en NPUs Tenstorrent (Wormhole, Blackhole) mediante `tensix-runner` y kernels `tensix-kernels`; tambien es posible desempaquetar a BF16 para uso en transformers.

## Casos de uso

- Inferencia en NPU Tenstorrent en produccion: el modelo esta empaquetado para ejecutarse directamente en Wormhole y Blackhole con `tensix-runner`, lo que permite desplegar un 14B en hardware de bajo consumo (78,3 W en BFP4 y 70,3 W en BFP8 en Blackhole p300c).
- Servicio de generacion de texto con restriccion energetica: con 2,809 J/tok en BFP4 y 2,996 J/tok en BFP8, es adecuado para entornos donde la eficiencia energetica es un requisito, como edge o centros de datos con presupuesto de potencia ajustado.
- Evaluacion de cuantizacion BFP: util para investigadores que comparan precisiones block-floating-point frente a BF16 usando la metrica de KL publicada sobre WikiText-2 y Wikipedia en coreano.
- Prototipado en TT-QuietBox 2: el modelo encaja en un despliegue de un solo chip Blackhole p300c con prefill de 1.881,53 tok/s (BFP8) y decode de 22,55 tok/s (tg128), suficiente para aplicaciones interactivas de un solo usuario.
- Generacion de codigo y asistencia tecnica: al estar basado en Qwen2.5-14B-Instruct, conserva las capacidades de codigo y razonamiento del modelo original, aprovechables tras desempaquetar a BF16 o ejecutar en Tensix.
- Pipeline de cuantizacion reproducible: el flujo `tensix-bfp-gptq` (empaquetar y desempaquetar) sirve como referencia para cuantizar otros modelos de la familia Qwen2.5 a formato Tensix.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decode trazado simple (MTP desactivado), `tensix-runner` `ce67aea`, `tensix-kernels` `02d7470`, TT-NN 0.83.0:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.176,35 | 28,08 | 25,81 | 27,89 | 78,3 | 2,809 |
| `bfp8-packed/` | 1 | 1.881,53 | 22,55 | 21,73 | 23,46 | 70,3 | 2,996 |

Calidad de cuantizacion (KL medio frente a BF16 sobre 16.104 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP gate/up `bfloat4_b`; atencion y MLP down `bfloat8_b`; resto `bf16` | 13,764 | 0,10044 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 17,161 | 0,00248 |

La coincidencia greedy-32 con transformers es de 32/32 y el PCC por capa es >= 0,999974. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta destinado a NPUs Tenstorrent, no a GPU. El tamano del repositorio es de 27,8 GB y las variantes empaquetadas ocupan 17,161 GB (BFP8) y 13,764 GB (BFP4).
- GPU recomendadas: no aplica para la ejecucion nativa en Tensix. Tras desempaquetar a BF16, el modelo base de 14B requiere aproximadamente 28 GB de VRAM en BF16 (estimacion estandar para 14B, no confirmada en la informacion proporcionada).
- Consumer GPU: no hay datos especificos; tras desempaquetar a BF16 no cabe en GPUs de consumo de 24 GB sin cuantizacion adicional.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0 (Wormhole, Blackhole); desempaquetado a BF16 con `tensix-bfp-gptq` para uso con transformers.
- Latencia y throughput: prefill 2.176,35 tok/s (BFP4) y 1.881,53 tok/s (BFP8); decode 28,08 tok/s (BFP4) y 22,55 tok/s (BFP8) en tg128 sobre un chip Blackhole p300c.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8 | 14B | no disponible | KL 0,00248 a BF16; 22,55 tok/s decode en Blackhole | Apache 2.0 | Hugging Face, 93 descargas |
| Qwen/Qwen2.5-14B-Instruct (modelo base) | 14B | no disponible en la informacion proporcionada | referencia BF16 | Apache 2.0 | Hugging Face |
| Xylolabs Qwen2.5-14B-Instruct-Tenstorrent-Tensix (variante BFP4) | 14B | no disponible | KL 0,10044 a BF16; 28,08 tok/s decode en Blackhole | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos cuantizados para Tenstorrent en la informacion proporcionada.

## Limitaciones y advertencias

- La divergencia de KL de la variante BFP4 (0,10044) es dos ordenes de magnitud mayor que la de BFP8 (0,00248), lo que indica una perdida de calidad notable; BFP8 es la opcion recomendada si la fidelidad al modelo base es prioritaria.
- La model card declara solo ingles como idioma soportado, aunque el calculo de KL incluye coreano; no hay evaluacion de calidad en otros idiomas.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion, por lo que el impacto en capacidades concretas no esta cuantificado.
- El modelo esta empaquetado para hardware Tenstorrent; no es ejecutable directamente en GPU sin desempaquetar a BF16, y el desempaquetado requiere herramientas externas (`tensix-bfp-gptq`).
- El proyecto es comunitario e independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las metricas de rendimiento se han medido con configuracion concreta (batch 1, MTP desactivado, versiones fijadas de `tensix-runner`, `tensix-kernels` y TT-NN); otros entornos pueden variar.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-14B-Instruct; no se documenta mitigacion adicional.
- Licencia Apache 2.0 con modificaciones anotadas en `NOTICE`; se debe citar Qwen2.5 conforme a la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de ejecucion: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
