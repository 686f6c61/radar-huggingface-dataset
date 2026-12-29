# Xylolabs/granite-4.2-8b-Tensix-BFP8

## Resumen

`Xylolabs/granite-4.2-8b-Tensix-BFP8` es una cuantizacion del modelo base `ibm-granite/granite-4.2-8b` de IBM, realizada por Xylolabs y orientada a la ejecucion de inferencia sobre aceleradores Tenstorrent Tensix (familia Blackhole, con soporte de `tt-metal`, `ttnn` y `tt-forge`). El problema que resuelve es la falta de pesos preempaquetados en formatos de punto flotante por bloques (`bfloat8_b` y `bfloat4_b`) que las NPU Tensix consumen de forma nativa, evitando al desarrollador tener que cuantizar por su cuenta el modelo original.

El repositorio contiene dos variantes empaquetadas en carpetas separadas: `bfp8-packed/` (atencion y MLP en `bfloat8_b`, resto en BF16, 10,119 GB empaquetados) y `bfp4-packed/` (atencion y MLP en `bfloat4_b`, resto en BF16, 6,135 GB empaquetados). La variante BFP8 reporta una divergencia KL media de 0,00487 frente al modelo de referencia, mientras que BFP4 reporta 0,13995, ambas medidas sobre 16.216 posiciones de texto en ingles y coreano.

Es relevante ahora porque permite ejecutar un modelo de 8.000 millones de parametros sobre hardware Tenstorrent con un consumo medido entre 67,1 W y 180,9 W segun el numero de chips, con velocidades de decodificacion de 27,9 a 34,1 tokens por segundo. La licencia Apache 2.0 se mantiene respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: `ibm-granite/granite-4.2-8b`) |
| Parametros totales | 8.000 millones (segun el identificador del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) en atencion y MLP; resto de capas en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp8-packed/` y `bfp4-packed/`; desempaquetables a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base `ibm-granite/granite-4.2-8b` en la documentacion disponible: no consta si es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica documentada corresponde a la cuantizacion para hardware Tensix: se aplica punto flotante por bloques (`bfloat8_b` y `bfloat4_b`) a las capas de atencion y MLP, manteniendo el resto de tensores en BF16. El proceso se apoya en la herramienta `tensix-bfp-gptq` y en el ejecutor `tensix-runner` (version `v0.4.0` o superior). En la medicion con BFP8 sobre cuatro chips Blackhole `p300c` se reporta una paridad de codicia de `30+2/32` y un PCC minimo por capa de 0,999865. El despliegue multi-chip usa paralelismo de tensor con topologia `FABRIC_1D_RING` en configuracion TP4.

## Capacidades

- Generacion de texto en 12 idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Inferencia de decodificacion autoregresiva con traza (`--trace`) sobre chips Tenstorrent Tensix.
- Ejecucion en configuraciones de 1, 2 y 4 chips con paralelismo de tensor.
- Compatibilidad con el pipeline `text-generation` de la libreria `transformers` para carga del modelo.
- Desempaquetado reversible a BF16 para inspeccion o reutilizacion fuera de Tensix.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Inferencia local sobre aceleradores Tenstorrent: el modelo se ejecuta mediante `tensix-runner` sobre chips Blackhole `p300c`, lo que permite desplegar un modelo de 8.000 millones de parametros en un entorno de bajo consumo (67,1 W en un solo chip con BFP4) sin depender de GPU convencionales.
- Servicio de generacion de texto multilingue: los 12 idiomas declarados cubren los principales mercados europeos, asiaticos y de Oriente Medio, lo que permite atender consultas en espanol, aleman, frances, japones, coreano, arabe o checo con un unico checkpoint.
- Evaluacion comparativa de cuantizacion: las dos variantes empaquetadas (BFP8 con KL 0,00487 y BFP4 con KL 0,13995) permiten medir el compromiso entre tamano de pesos (10,119 GB frente a 6,135 GB) y fidelidad respecto al modelo base en un mismo hardware.
- Prototipado en entornos de investigacion con NPU: el repositorio incluye un flujo de inicio rapido con agentes de codigo y un comando de descarga selectiva (`hf download ... --include "bfp8-packed/*"`), adecuado para laboratorios que quieran validar cargas de trabajo de LLM sobre silicio no-GPU.
- Despliegue en configuracion multi-chip para mayor rendimiento: con cuatro chips en TP4 se alcanzan 5.357,07 tokens por segundo en prefill (pp512) y 34,09 tokens por segundo sostenidos en decodificacion, util para servicios con varios usuarios concurrentes.
- Generacion de texto por lotes con restricciones energeticas: la metrica de energia por token (2,220 J/tok con BFP4 en un chip) permite planificar costes operativos en despliegues con presupuesto termico o electrico ajustado.
- Canalizacion de texto en pipelines de `transformers`: al estar etiquetado con `text-generation` y formato safetensors, el checkpoint puede integrarse en flujos existentes que carguen modelos de la familia Granite.

## Benchmarks y rendimiento

Rendimiento medido en chips Tenstorrent Blackhole `p300c`, batch 1, decodificacion con traza simple, MTP desactivado y `ttnn 0.83.0`:

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.176,00 | 31,80 | 29,20 | 30,27 | 67,1 | 2,220 |
| `bfp8-packed/` | 1 | 4.348,24 | 28,00 | 26,38 | 27,92 | 69,7 | 2,497 |
| `bfp8-packed/` | 2 | 5.411,88 | 30,92 | 28,82 | 30,63 | 101,4 | 3,309 |
| `bfp8-packed/` | 4 | 5.357,07 | 34,31 | 31,75 | 34,09 | 180,9 | 5,307 |

Fidelidad de cuantizacion frente al modelo base:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto BF16 | 6,135 | 0,13995 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto BF16 | 10,119 | 0,00487 |

La KL se calcula sobre 16.216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra de VRAM, ya que el modelo esta orientado a NPU Tensix. Como referencia de tamano de pesos empaquetados: 6,135 GB (BFP4) y 10,119 GB (BFP8); el repositorio completo ocupa 14,6 GB.
- GPU recomendadas: no aplica; el despliegue documentado es sobre Tenstorrent Blackhole `p300c` (TT-QuietBox 2).
- Cabe en consumer GPU: no disponible en la informacion proporcionada. El checkpoint esta empaquetado para Tensix y requiere desempaquetado a BF16 para su uso en otra plataforma.
- Opciones de despliegue: `tensix-runner` (`v0.4.0` o superior) sobre `tt-metal`/`ttnn`; descarga con `hf download`; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp512 entre 4.176,00 y 5.411,88 tok/s; decodificacion tg128 entre 26,38 y 34,31 tok/s segun chips y distancia de contexto; sostenido entre 27,92 y 34,09 tok/s.
- Consumo: 67,1 W (BFP4, 1 chip), 69,7 W (BFP8, 1 chip), 101,4 W (BFP8, 2 chips) y 180,9 W (BFP8, 4 chips).
- La primera ejecucion compila los kernels y tarda mas que las posteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-4.2-8b-Tensix-BFP8` | 8.000 millones (segun base, no verificado) | no disponible | safetensors empaquetado BFP8/BFP4 para Tensix | Apache 2.0 | Hugging Face, 22 descargas |
| `ibm-granite/granite-4.2-8b` (modelo base) | 8.000 millones | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `Xylolabs/granite-4.2-8b-Tensix-BFP4` (variante en el mismo repo) | 8.000 millones | no disponible | safetensors empaquetado BFP4 para Tensix | Apache 2.0 | Carpeta `bfp4-packed/` del mismo repo |

No se dispone de datos de rendimiento del modelo base ni de otros modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de calidad.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos estan empaquetados especificamente para NPU Tenstorrent Tensix; su uso en GPU o CPU requiere desempaquetado previo a BF16.
- La variante BFP4 presenta una divergencia KL de 0,13995 frente a 0,00487 de BFP8, lo que implica una perdida de fidelidad notablemente mayor; debe validarse por caso de uso antes de llevarla a produccion.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni comportamiento en contextos largos.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas con ventanas extensas.
- El soporte de idiomas se declara a nivel de etiquetas; no hay evaluaciones por idioma que confirmen la calidad relativa de cada uno.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las obligaciones de atribucion y el archivo `NOTICE` con los cambios realizados.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Requiere `tensix-runner` `v0.4.0` o superior; versiones anteriores no son compatibles.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no deben asumirse en disenos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-8b-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- `BENCHMARKS.md`: https://huggingface.co/Xylolabs/granite-4.2-8b-Tensix-BFP8/blob/main/BENCHMARKS.md
- `NOTICE`: https://huggingface.co/Xylolabs/granite-4.2-8b-Tensix-BFP8/blob/main/NOTICE
- Licencia: https://huggingface.co/Xylolabs/granite-4.2-8b-Tensix-BFP8/blob/main/LICENSE
