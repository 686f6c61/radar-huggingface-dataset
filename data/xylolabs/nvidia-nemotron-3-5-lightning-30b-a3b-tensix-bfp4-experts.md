# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts

## Resumen

Esta ficha describe una cuantizacion del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B publicada por Xylolabs, orientada especificamente a aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un MoE de NVIDIA con 30B parametros totales y 3B activos, distribuido en BF16; esta version lo empaqueta en tiles Tensix con cuantizacion de bloque (BFP4 para los expertos enrutados y BFP8 para atencion, Mamba-2 y el experto compartido).

La propuesta de valor es el despliegue local sobre hardware Tenstorrent antes que en GPU convencional, con un tamaño empaquetado de 19,6 GB y una divergencia media de KL de 0,0377 frente a la referencia BF16 medida sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano. Es relevante ahora porque abre la inferencia de un MoE de 30B a tarjetas TT-QuietBox 2 y p300c que no utilizan CUDA, con soporte de seis idiomas (ingles, espanol, frances, aleman, italiano y japones).

La ficha cubre tanto los datos disponibles (tamaño, formatos, licencia, rendimiento en Tensix) como las carencias: la model card no detalla arquitectura de entrenamiento, benchmarks academicos ni requisitos de VRAM en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas Mamba-2 y atencion; el modelo base se denomina Nemotron 3.5 Lightning 30B-A3B. Detalle completo de arquitectura: no disponible en la informacion proporcionada |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo, "A3B") |
| Longitud de contexto | No disponible. La tabla de rendimiento incluye una metrica d4096, pero no se especifica como longitudmaxima de contexto |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en expertos enrutados; BFP8 (bfloat8_b) en atencion, Mamba-2 y experto compartido; el resto en bf16/fp32 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 (equivalente al modelo base); los scripts auxiliares estan bajo Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix dentro de `bfp4-packed/`; el repo incluye tambien el flujo de desempaquetado a BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) del que el nombre indica 30B parametros totales y 3B activos por token. La model card indica que las capas de atencion, el bloque Mamba-2 y el experto compartido se cuantizan a BFP8, mientras que los expertos enrutados se cuantizan a BFP4; el resto de tensores se conserva en bf16 o fp32. Esto confirma la presencia de bloques Mamba-2 junto con atencion, y de un experto compartido ademas de los expertos enrutados, aunque el numero de capas, dimensiones internas, cabezas y reparto exacto de expertos no se detalla.

No se dispone de informacion sobre datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni sobre innovaciones como decodificacion especulativa; de hecho, la medicion de rendimiento indica "plain traced decode (MTP off)", es decir, sin multi-token prediction activado. La tecnica destacable de esta publicacion no es el entrenamiento, sino el metodo de cuantizacion de bloque por tiles Tensix (repo `tensix-bfp-gptq`) y la integracion con `tensix-runner` y `tt-metal`/`ttnn`.

## Capacidades

- Generacion de texto en seis idiomas: ingles, espanol, frances, aleman, italiano y japones.
- Modelo de tipo MoE con 3B parametros activos por token, lo que reduce el coste de computo frente a un modelo denso del mismo tamaño total.
- Arquitectura con capas Mamba-2 y atencion, apta para secuencias largas; no se indica la longitud de contexto maxima soportada.
- Ejecucion nativa en NPU de Tenstorrent (Wormhole y Blackhole) mediante el runtime `tensix-runner`.
- Empaquetado en `bfp4-packed/` con tiles Tensix, y capacidad de desempaquetado a BF16 mediante `tensix_bfp.packed unpack` para usarlo en otros entornos.
- Compatibilidad verificada con transformers en modo greedy: la model card reporta coincidencia `31+1/32` en un chip, `30+2/32` en TP2 y TP4, con un PCC minimo por capa >= 0.999979.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes, razonamiento multi-paso, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local de un MoE de 30B sobre Tenstorrent: con una sola tarjeta Blackhole (TT-QuietBox 2, p300c de 180 W TDP) se obtienen 854,89 tokens/s de prompt processing (pp512) y 91,09 tokens/s de generacion (tg128) con el directorio `bfp4-packed/`, lo que hace viable ejecutar un modelo de este tamaño sin GPU CUDA.
- Servicio de generacion en castellano y otros cinco idiomas europeos en entornos con multiples tarjetas Tenstorrent: con 4 chips se alcanza un steady state de 144,01 tokens/s y 199,9 W, con un consumo de 1,388 J por token, util para clústeres con restricciones energéticas.
- Integracion dentro de pipelines de `tensix-runner`: el modelo se descarga por seleccion de fichero (`--include "bfp4-packed/*"`) y se ejecuta con un comando unico, lo que encaja en entornos automatizados de pruebas o de inferencia batch.
- Escenarios con presupuesto de memoria ajustado: al ocupar 19,554 GB empaquetados, el modelo cabe en un nodo con 2 o 4 chips sin replicar el modelo en BF16 completo.
- Comparacion de calidades de cuantizacion frente a la referencia BF16: la model card publica una divergencia KL media de 0,0377 sobre 8.188 posiciones (WikiText-2 test y Wikipedia en coreano), lo que permite usarlo en estudios de degradacion de cuantizacion BFP4.
- Uso experimental en investigacion de cuantizacion de expertos: al separar BFP4 para expertos enrutados y BFP8 para atencion, Mamba-2 y experto compartido, sirve como caso de estudio para evaluar politicas mixtas de precision por tipo de capa.
- Generacion de texto multilingue ligera (ingles, espanol, frances, aleman, italiano, japones) en entornos de desarrollo con aceleradores Tenstorrent, por ejemplo prototipos de chatbots o asistentes con inferencia local.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos tipo MMLU, HumanEval o GSM8K. Publica en su lugar una tabla de rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, 180 W TDP, batch 1, decodificacion trazada sin MTP):

| Configuracion | pp512 (tok/s) | tg128 (tok/s) | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| 1 chip | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| 2 chips | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |
| 4 chips | 1.071,31 | 130,11 | 128,05 | 144,01 | 199,9 | 1,388 |

Metricas de calidad de la cuantizacion publicadas en la model card:

| Metrica | Valor |
|---|---:|
| Tamaño empaquetado `bfp4-packed/` | 19,554 GB |
| KL media frente a BF16 (8.188 posiciones, WikiText-2 test + Wikipedia coreano) | 0,0377 |
| Coincidencia greedy (1 chip) | 31+1 / 32 |
| Coincidencia greedy (TP2 y TP4) | 30+2 / 32 |
| PCC minimo por capa | >= 0,999979 |

Advertencia de la model card: el valor de KL publicado anteriormente (0,0328) se midio contra una referencia BF16 con un paso temporal minimo de Mamba de 0,001, que el modelo oficial no utiliza, por lo que fue reemplazado. Los resultados academicos de calidad (MMLU y similares) no se han publicado en la informacion disponible.

## Requisitos de hardware

- VRAM en GPU: no aplicable de forma directa; la informacion proporcionada se refiere a NPU Tenstorrent (Wormhole y Blackhole) en lugar de GPU convencionales. No se indica el equivalente en VRAM.
- Requisitos en NPU: las mediciones se realizaron en Blackhole p300c (180 W TDP) sobre TT-QuietBox 2, con configuraciones de 1, 2 y 4 chips.
- Cabe en hardware de consumidor: no disponible en la informacion proporcionada; no se menciona ningun hardware Tenstorrent de consumo.
- Despliegue: `tensix-runner` (runtime de Xylolabs) sobre `tt-metal`/`ttnn` version 0.83.0 y con `tensix-kernels`; compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Rendimiento: pp512 entre 854,89 y 1.071,31 tok/s, tg128 entre 91,09 y 130,11 tok/s y steady state entre 97,74 y 144,01 tok/s, segun el numero de chips. Consumo de 67,4 a 199,9 W y entre 0,690 y 1,388 J por token.
- Verificacion numerica con transformers en modo greedy-32, con PCC minimo por capa >= 0,999979.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts | 30B totales / 3B activos | No disponible | OpenMDW-1.1 | NPU Tenstorrent (Wormhole, Blackhole) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (modelo base) | 30B totales / 3B activos | No disponible | OpenMDW-1.1 | GPU CUDA en BF16 |
| Otras cuantizaciones BFP4 (rivales citados en BENCHMARKS.md del repo) | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no detalla otras cuantizaciones rivales ni sus cifras; la model card las remite al fichero `BENCHMARKS.md` del repositorio de `tensix-bfp-gptq`.

## Limitaciones y advertencias

- Es una cuantizacion agresiva: los expertos enrutados usan BFP4, con una divergencia media de KL de 0,0377 respecto a BF16 medido sobre 8.188 posiciones. La calidad puede degradarse mas que en otros esquemas de cuantizacion, y la coincidencia greedy es de 31/32 en un chip (30/32 en TP2 y TP4), no identica al modelo base.
- El entorno de ejecucion es restrictivo: los pesos estan empaquetados en tiles Tensix y requieren `tensix-runner`, `tensix-kernels` y `tt-metal`/`ttnn` (version 0.83.0 en las mediciones). No se indica soporte para vLLM, llama.cpp u Ollama; el paso a BF16 se ofrece como alternativa via `tensix_bfp.packed unpack`.
- Requiere la ruta local `/path/to/tensix-kernels`, segun el ejemplo de arranque de la model card, es decir, un paso previo de configuracion.
- Las cifras de rendimiento se midieron con decodificacion trazada simple (MTP desactivado) y batch 1; no hay datos de otras configuraciones de cuantizacion ni de mayor batch.
- Riesgo de alucinacion: no disponible en la informacion proporcionada (la model card no detalla evaluaciones de fiabilidad ni de sesgos).
- Idiomas: la ficha oficial lista en, es, fr, de, it, ja; no se indica cobertura de otros idiomas.
- Licencia OpenMDW-1.1, heredada del modelo base; los scripts auxiliares estan bajo Apache 2.0. Las modificaciones se anotan en el fichero `NOTICE`. Revisar los terminos de OpenMDW-1.1 antes de uso comercial en produccion; el texto no se reproduce en la informacion disponible.
- Proyecto comunitario independiente de Tenstorrent: no esta afiliado, avalado ni patrocinado por Tenstorrent Inc., que mantiene las marcas Tenstorrent, Tensix, Blackhole y Wormhole.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts
- Modelo base en BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de kernels `tensix-kernels` (referenciado en la model card): https://github.com/XylolabsInc/tensix-kernels
- Fichero de benchmarks del repo de cuantizacion: `BENCHMARKS.md` en https://github.com/XylolabsInc/tensix-bfp-gptq
