# Xylolabs/Arete-27B-Tensix-BFP4

## Resumen

Arete-27B-Tensix-BFP4 es una cuantizacion del modelo NousResearch/Arete-27B (a su vez un ajuste fino supervisado de Qwen/Qwen3.8-27B) realizada por Xylolabs para ejecutarse sobre aceleradores NPU Tenstorrent Tensix (Wormhole y Blackhole). El modelo se distribuye como tiles Tensix empaquetados con una precision por carpeta: una variante BFP4 (atencion, DeltaNet y MLP en `bfloat4_b`, LM head en `bfloat8_b`, resto en `bf16`) y una variante BFP8 (atencion, DeltaNet y MLP en `bfloat8_b`).

La relevancia de esta ficha radica en que no es un checkpoint estandar de transformers: es un artefacto de despliegue especifico de hardware, con pesos en formato block-floating-point pensados para tt-metal/ttnn, y con datos de rendimiento medidos en placas Blackhole p300c (hasta 52,75 tok/s sostenidos con 4 chips en BFP4). El repo ocupa 47,0 GB, mientras que los pesos empaquetados son 18,572 GB (BFP4) y 31,927 GB (BFP8).

La arquitectura subyacente es la del modelo base (transformer con capas DeltaNet segun la model card), con licencia Apache 2.0 y pipeline de text-generation. No se publican datos sobre idiomas soportados ni sobre el entrenamiento del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (segun la model card del checkpoint cuantizado); detalles completos del modelo base no disponibles |
| Parametros totales | 27B (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` (BFP4 y BFP8), con pesos restantes en `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`), con opcion de desempaquetado a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo NousResearch/Arete-27B, que a su vez es un ajuste fino supervisado de Qwen/Qwen3.8-27B. La model card menciona explicitamente capas de atencion, DeltaNet y MLP como los bloques cuantizados a `bfloat4_b` o `bfloat8_b` en las variantes respectivas, dejando el resto de pesos en `bf16` y la LM head en `bfloat8_b` en la variante BFP4.

La tecnica de cuantizacion empleada es block floating point (BFP), implementada en el proyecto `tensix-bfp-gptq` de Xylolabs, que empaqueta los pesos en tiles Tensix con una precision por carpeta. La model card reporta la divergencia respecto a BF16 medida como KL media sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat: 0,02909 para BFP4 y 0,00071 para BFP8. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en modo texto plano y con plantilla de chat (la evaluacion KL incluye ambos formatos).
- Razonamiento y generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen3.8-27B, aunque no se detallan en la informacion disponible.
- Ejecucion sobre NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y kernels `tensix-kernels` sobre TT-NN 0.83.0.
- Decodificacion trazada (traced decode) con MTP desactivado en las mediciones publicadas.
- Desempaquetado a BF16 para inspeccion o reutilizacion mediante `tensix-bfp-gptq`.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (la evaluacion KL incluye Wikipedia en coreano, pero no se declara cobertura de idiomas).

## Casos de uso

- Inferencia de bajo consumo en Blackhole: con 1 chip y BFP4 se obtienen 21,09 tok/s de decode a 84,9 W (3,877 J/tok), lo que permite desplegar un modelo de 27B en un TT-QuietBox 2 con restriccion termica o de energia.
- Escalado horizontal en multi-chip: con 4 chips en BFP4 se alcanzan 52,75 tok/s sostenidos y 2.176,26 tok/s de prefill (pp512), adecuado para servir peticiones concurrentes de generacion de texto en un nodo Tensix.
- Evaluacion de cuantizacion BFP: la variante BFP8 (KL 0,00071) sirve como referencia casi sin perdida frente a BF16 para validar pipelines antes de pasar a BFP4 (KL 0,02909).
- Investigacion en hardware alternativo: el checkpoint permite reproducir resultados de `tensix-runner` y `tensix-kernels` con verificacion greedy-32 (32/32 coincidencias con transformers y PCC por capa >= 0,999975).
- Desempaquetado y reutilizacion: los pesos pueden desempaquetarse a BF16 con `tensix_bfp.packed unpack` para analisis, comparativas o conversiones a otros formatos.
- Prototipado de asistentes conversacionales: el modelo se evalua con plantilla de chat, por lo que es apto para dialogos multi-turno sobre la pila Tenstorrent, siempre que se respete el contexto maximo del modelo base (no disponible).

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, placa p300c con limite de 180 W, batch 1, decode trazado sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.019,00 | 21,09 | 20,58 | 21,91 | 84,9 | 3,877 |
| `bfp4-packed/` | 2 | 1.601,08 | 31,90 | 31,38 | 33,60 | 143,4 | 4,267 |
| `bfp4-packed/` | 4 | 2.176,26 | 49,41 | 48,67 | 52,75 | 262,2 | 4,971 |
| `bfp8-packed/` | 2 | 1.345,92 | 22,67 | 22,31 | 23,96 | 147,1 | 6,139 |
| `bfp8-packed/` | 4 | 1.530,87 | 36,57 | 36,53 | 40,00 | 281,6 | 7,040 |

Calidad de cuantizacion (KL media frente a BF16, 16.240 posiciones):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 18,572 | 0,02909 |
| `bfp8-packed/` | 31,927 | 0,00071 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole (mediciones en Blackhole p300c, TT-QuietBox 2).
- Tamano de pesos empaquetados: 18,572 GB (BFP4) y 31,927 GB (BFP8); el repo completo ocupa 47,0 GB.
- VRAM en GPU consumer: no aplica; este checkpoint no esta pensado para GPU y no se proporcionan datos de ejecucion en CUDA.
- Escalado: 1, 2 y 4 chips Blackhole con datos de throughput y potencia publicados.
- Despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con `tensix-kernels` sobre TT-NN 0.83.0; descarga via `hf download` con `--include "bfp4-packed/*"`.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks (decode de 20,58 a 52,75 tok/s segun chips y precision).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Arete-27B-Tensix-BFP4 | 27B (segun nombre) | BFP4 / BFP8 (block floating point) | No disponible | Apache 2.0 | Tenstorrent Tensix (Wormhole, Blackhole) |
| NousResearch/Arete-27B | No disponible | BF16 (modelo base) | No disponible | No disponible | GPU / CPU generica |
| Qwen/Qwen3.8-27B | 27B (segun nombre) | BF16 (modelo raiz) | No disponible | No disponible | GPU / CPU generica |

No se dispone de datos de rendimiento de tareas para comparar directamente con alternativas; la unica comparativa cuantitativa disponible es la KL frente a BF16 dentro del propio proyecto.

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent: los pesos estan empaquetados como tiles Tensix y no son cargables directamente en transformers sin desempaquetar a BF16.
- Perdida de calidad en BFP4: KL media de 0,02909 frente a BF16, aproximadamente 41 veces mayor que BFP8 (0,00071); para tareas sensibles a la precision conviene usar BFP8.
- El proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- No se indica la longitud de contexto maxima del modelo base; debe consultarse la model card de NousResearch/Arete-27B antes de usarlo en produccion.
- Las mediciones de rendimiento son de batch 1 y decode trazado sin MTP; el throughput con batching o con MTP activado no esta documentado.
- El recuento de parametros (27B) proviene del nombre del modelo y no ha sido verificado; no debe inferirse VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo raiz: https://huggingface.co/Qwen/Qwen3.8-27B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/arete-27b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md (referenciado en la model card del repositorio)
