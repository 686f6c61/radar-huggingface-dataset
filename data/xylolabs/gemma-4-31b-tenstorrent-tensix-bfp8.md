# Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8` es una cuantizacion especifica de `google/gemma-4-31B` publicada por Xylolabs, orientada a la ejecucion del modelo sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el stack `tt-metal`/`ttnn`/`tt-forge`. No es un modelo nuevo: es un empaquetado de pesos en formato de bloque de coma flotante (block floating point, BFP) con tiles nativos de Tensix, pensado para cargarse directamente con el runtime `tensix-runner`.

El repositorio ofrece dos variantes: `bfp8-packed/` (atencion y MLP en `bfloat8_b`, resto en `bf16`, 37,941 GB) y `bfp4-packed/` (MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en `bf16`, 27,537 GB). La ficha se centra en la variante BFP8, que segun el autor mantiene una divergencia de KL media de 0,00154 frente al modelo en BF16, medida sobre 8.184 posiciones en ingles y coreano.

Su relevancia es practica: permite desplegar un modelo de 31.000 millones de parametros con capacidad de vision y texto sobre hardware Tenstorrent de bajo consumo, con cifras medidas de throughput y energia por token, algo poco habitual en el ecosistema abierto de NPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), heredada de `google/gemma-4-31B`; detalles internos no disponibles |
| Parametros totales | 31B (segun el identificador del modelo base); recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (las pruebas de rendimiento usan `max_seq=4224`) |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` (atencion y MLP en BFP8), `bfloat4_b` (MLP en BFP4); resto en `bf16`; tiles Tensix empaquetados |
| Idiomas soportados | no disponible de forma oficial; la evaluacion de KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B`, un transformer multimodal de tipo image-text-to-text. La model card de esta cuantizacion no documenta la arquitectura interna del modelo base (numero de capas, dimension oculta, mecanismo de atencion ni detalles del codificador de vision), por lo que esos datos quedan como no disponibles.

El trabajo de Xylolabs consiste en una cuantizacion post-entrenamiento a block floating point con empaquetado en tiles Tensix. La variante BFP8 cuantiza atencion y MLP a `bfloat8_b` manteniendo el resto de tensores en `bf16`, y la variante BFP4 baja el MLP a `bfloat4_b`. El autor reporta la fidelidad de la cuantizacion como divergencia KL media frente a BF16: 0,00154 para BFP8 y 0,02813 para BFP4, sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano. No se indica si hubo calibracion adicional, ni el metodo exacto de cuantizacion mas alla de la referencia al repositorio `tensix-bfp-gptq`.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo inherentes al modelo base Gemma 4; no se detallan capacidades especificas en la model card.
- Soporte multilingue parcial: la evaluacion cubre ingles y coreano; no hay lista oficial de idiomas.
- El modelo se distribuye sin plantilla de chat ("Pretrained model without a chat template"), por lo que la conversacion multi-turno requiere aplicar manualmente la plantilla del modelo base.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.
- Ejecucion nativa sobre NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner`, con soporte de paralelismo tensor (TP2 y TP4).

## Casos de uso

- Inferencia de bajo consumo en edge con NPU Tenstorrent: el modelo BFP8 cabe en 2 chips Blackhole `p300c` con 152,6 W medidos y 22,39 tok/s en decodificacion a batch 1, lo que permite desplegar un modelo de 31B en entornos con restricciones termicas y electricas.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede usarse para extraer informacion de capturas, formularios o paginas escaneadas combinando vision y generacion de texto.
- Generacion de texto en lote con prefill intensivo: el rendimiento de prefill medido (679,21 tok/s en pp512 con 2 chips) lo hace adecuado para tareas de resumen o clasificacion de documentos largos donde el coste dominante es el prefill.
- Evaluacion de hardware Tenstorrent en laboratorio: el repositorio incluye metricas de paridad greedy (32/32 con `0.999992` en BFP8 TP2) que permiten validar la correccion numerica de un stack `tt-metal` frente a BF16.
- Investigacion en cuantizacion de block floating point: las dos variantes (BFP4 y BFP8) con sus KL reportadas sirven como referencia reproducible para estudiar el compromiso entre tamano y fidelidad en NPUs.
- Despliegue en servidores con TP4: con 4 chips en BFP8 se alcanzan 30,13 tok/s en `tg128` y 34,78 tok/s sostenidos en `tg512`, util para servicios internos de generacion de texto con requisitos de latencia moderados.
- Prototipado multimodal sin GPU: permite a desarrolladores sin acceso a GPUs de datacenter experimentar con un modelo de 31B sobre hardware Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad de cuantizacion y de rendimiento en hardware Tenstorrent Blackhole (`p300c`, 180 W TDP, decodificacion trazada con `--kernels`, batch 1, `max_seq=4224`, ruta de texto):

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 696,48 | 17,27 | 16,22 | 18,23 | 83,6 | 4,585 | 32/32 greedy (0,999993) |
| `bfp4-packed/` | 2 (TP2) | 1.321,09 | 30,07 | 28,04 | 31,08 | 157,1 | 5,055 | 31+1/32 greedy (0,999991) |
| `bfp8-packed/` | 2 (TP2) | 679,21 | 22,39 | 21,36 | 23,27 | 152,6 | 6,559 | 32/32 greedy (0,999992) |
| `bfp4` (ring) | 4 (TP4) | 1.093,99 | 38,18 | 37,66 | 43,59 | 271,9 | 6,238 | layer PCC 0,999991 |
| `bfp8-packed/` | 4 (TP4) | 741,92 | 30,13 | 28,30 | 34,78 | 278,9 | 8,019 | 31+1/32 greedy (0,999992) |

Fidelidad de cuantizacion frente a BF16 (KL media sobre 8.184 posiciones en WikiText-2 y Wikipedia en coreano): BFP8 0,00154; BFP4 0,02813.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta empaquetado para memoria de NPU Tenstorrent, no para GPU. El tamano en disco es de 37,941 GB para `bfp8-packed/` y 27,537 GB para `bfp4-packed/`.
- GPU recomendadas: no disponible; el modelo no esta pensado para GPU NVIDIA/AMD en este formato. Para GPU habria que usar el modelo base `google/gemma-4-31B` en BF16 o una cuantizacion GGUF/AWQ independiente.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (chips `p300c` en las mediciones), con configuraciones de 1, 2 (TP2) y 4 chips (TP4).
- Cabe en consumer GPU: no en este formato; el empaquetado Tensix no es cargable por CUDA.
- Opciones de despliegue: `tensix-runner` (runtime del autor), con descarga via `hf download Xylolabs/gemma-4-31B-Tenstorrent-Tensix --include "bfp8-packed/*"` y ejecucion `tensix-runner run ... --chips 2`. Desempaquetado a BF16 con `python -m tensix_bfp.packed unpack`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks. En BFP8 con 2 chips, 22,39 tok/s en `tg128` a 152,6 W y 6,559 J/tok; con 4 chips, 30,13 tok/s y 8,019 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8` | 31B | no disponible | Tiles Tensix BFP8, NPU Tenstorrent | Apache 2.0 | Hugging Face, 92 descargas |
| `google/gemma-4-31B` (base) | 31B | no disponible | safetensors BF16, GPU/NPU generica | no disponible en esta ficha | Hugging Face |
| `Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP4` | 31B | no disponible | Tiles Tensix BFP4, NPU Tenstorrent | Apache 2.0 | misma familia, 27,537 GB |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a otras cuantizaciones del mismo modelo base (GGUF, AWQ, GPTQ para GPU), por lo que la comparativa se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- La model card indica explicitamente que es un modelo pretrained sin plantilla de chat; usarlo como asistente conversacional requiere aplicar la plantilla del modelo base.
- La cuantizacion BFP8 introduce una divergencia medible frente a BF16 (KL 0,00154); en BFP4 la divergencia sube a 0,02813, lo que puede degradar tareas sensibles.
- La paridad greedy reportada no es perfecta en todas las configuraciones: 31+1/32 en BFP8 TP2, BFP8 TP4 y BFP4 TP2, frente a 32/32 en BFP8 TP2 y BFP4 de 1 chip.
- El empaquetado es propietario del stack Tensix: no es portable a GPU ni a runtimes estandar de transformers sin desempaquetar a BF16, lo que multiplica el espacio en disco.
- No hay lista oficial de idiomas soportados; la evaluacion de KL solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta verificado en esta cuantizacion.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion disponible.
- Licencia Apache 2.0 declarada por el autor de la cuantizacion; conviene verificar los terminos del modelo base `google/gemma-4-31B`, ya que la model card no los detalla.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El recuento de parametros de 31B proviene del identificador y no ha sido verificado; no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks (referenciado en la model card): `BENCHMARKS.md` en el repositorio del modelo
