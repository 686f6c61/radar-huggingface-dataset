# Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4` es una cuantizacion del modelo base `ibm-granite/granite-4.2-30b` de IBM, publicada por Xylolabs y orientada a la ejecucion sobre aceleradores Tensix de Tenstorrent (Wormhole y Blackhole). El modelo conserva la funcionalidad de generacion de texto del original, pero sus pesos de atencion y MLP se almacenan en formato block floating point `bfloat4_b`, empaquetados en tiles especificos para el stack `tt-metal`/`ttnn`/`tt-forge`.

El interes de esta ficha radica en que permite desplegar un modelo de 30.000 millones de parametros en hardware NPU de Tenstorrent con un peso empaquetado de 17,658 GB, manteniendo una divergencia de distribucion medida de 0,09391 de KL media frente a BF16 sobre 16.216 posiciones de texto en ingles y coreano. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., distribuido bajo licencia Apache 2.0.

La relevancia actual es acotada pero clara: es una de las pocas cuantizaciones publicas de `granite-4.2-30b` especificamente empaquetadas para Tensix, lo que abre la puerta a inferencia de un modelo de 30B en plataformas Wormhole/Blackhole fuera del ecosistema GPU tradicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `ibm-granite/granite-4.2-30b`; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (atencion y MLP); resto en `bf16` |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); conversion a grid BF16 via `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del base `ibm-granite/granite-4.2-30b`. No se ha entrenado desde cero: los pesos originales se han transformado a un esquema de block floating point de 4 bits (`bfloat4_b`) aplicado a las capas de atencion y MLP, mientras que el resto de tensores permanecen en `bf16`. El empaquetado se realiza en tiles alineados con la organizacion de memoria de los NPU Tensix, de modo que el kernel `ttnn`/`tt-metal` pueda consumirlos directamente sin reordenaciones en tiempo de ejecucion.

La validacion de la cuantizacion reportada por el autor es una KL media de 0,09391 frente al modelo en BF16, medida sobre 16.216 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat. El limite de aceptacion fijado es 1,5 veces la KL de referencia de Q4_K_M. No se dispone de informacion sobre datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Razonamiento y generacion de codigo heredados del modelo base `granite-4.2-30b` (no se detallan capacidades especificas en la model card).
- Soporte de plantilla de chat (la evaluacion KL incluye texto dentro de la plantilla de chat).
- Ejecucion en NPU Tensix (Wormhole y Blackhole) mediante `tt-metal`/`ttnn`/`tt-forge`.
- Servido como `granite4.2:30b` a traves de `oTensix` en Blackhole.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia de un modelo de 30B en hardware Tenstorrent: el empaquetado en tiles Tensix permite ejecutar el modelo en Wormhole y Blackhole sin reordenar pesos en tiempo de carga, aprovechando el formato `bfloat4_b` para reducir el peso a 17,658 GB.
- Servicio de chat multilingue en Blackhole: mediante `oTensix` el modelo se expone como `granite4.2:30b`, adecuado para atender peticiones en los 12 idiomas soportados con la plantilla de chat del base.
- Evaluacion de cuantizacion en produccion: la metrica KL frente a BF16 (0,09391 sobre 16.216 posiciones) permite comparar el impacto de BFP4 frente a otras cuantizaciones (Q4_K_M como referencia) antes de desplegar.
- Integracion en pipelines `tt-forge`: al estar empaquetado para el stack de Tenstorrent, el modelo se puede insertar en flujos de compilacion de grafos que ya usan `ttnn`.
- Conversión y verificacion de pesos: el script `tensix_bfp.packed unpack` permite reconstruir un grid BF16 en safetensors para inspeccion o uso con Transformers, util para depurar diferencias numericas.
- Prototipado en entornos con NPU dedicada: equipos con TT-QuietBox 2 u otras configuraciones Blackhole pueden servir el modelo sin depender de GPUs NVIDIA, con la advertencia de que no hay resultados headline publicados en Blackhole todavia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato cuantitativo reportado es la divergencia de cuantizacion:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,09391 |
| Posiciones evaluadas | 16.216 |
| Corpus de evaluacion | WikiText-2 test (en) y Wikipedia en coreano |
| Limite de aceptacion | 1,5x KL de referencia Q4_K_M |
| Tamano empaquetado | 17,658 GB |
| Resultados en Blackhole (TT-QuietBox 2) | no disponibles (sin resultado headline) |

## Requisitos de hardware

- VRAM/NPU: el peso empaquetado ocupa 17,658 GB en `bfp4-packed/`; el repo completo pesa 17,7 GB. No se dispone de cifra oficial de memoria de trabajo adicional para KV cache ni activaciones.
- Aceleradores objetivo: NPU Tensix de Tenstorrent, familias Wormhole y Blackhole (incluido TT-QuietBox 2).
- GPU consumer: no aplica; el formato de tiles Tensix no esta pensado para GPUs convencionales. Para ejecutar en Transformers hay que desempaquetar a grid BF16, lo que incrementa el peso por encima de los 17,658 GB.
- Opciones de despliegue: `oTensix` (servidor, expone `granite4.2:30b` en Blackhole), stack `tt-metal`/`ttnn`/`tt-forge`, y Transformers tras desempaquetado con `tensix_bfp.packed unpack`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4 | 30B (base) | no disponible | BFP4 (`bfloat4_b`) + BF16 | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| ibm-granite/granite-4.2-30b | 30B | no disponible | BF16 (original) | Apache 2.0 | GPU/CPU genericos |
| Q4_K_M de referencia (mencionado en la card) | 30B (base) | no disponible | Q4_K_M | no disponible | GPU/CPU genericos |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada por el autor; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible frente a BF16 (KL media 0,09391); puede degradar tareas sensibles a precision numerica.
- No hay resultados headline publicados en Blackhole (TT-QuietBox 2); el rendimiento real en ese hardware no esta verificado en la informacion disponible.
- El formato de pesos esta empaquetado en tiles Tensix; no es directamente consumible por Transformers sin desempaquetar a grid BF16, lo que aumenta el peso en disco y memoria.
- El modelo base `granite-4.2-30b` no documenta en esta ficha su longitud de contexto, datos de entrenamiento ni capacidades de tool calling/agentes; no deben asumirse.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 permite uso comercial, pero los cambios respecto al base se documentan en `NOTICE`; conviene revisar ese archivo antes de redistribuir.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas de sesgo o alucinacion en la informacion proporcionada.
- El recuento de parametros de 30B proviene del nombre del modelo base y no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (relativo al repo del modelo): ./BENCHMARKS.md
