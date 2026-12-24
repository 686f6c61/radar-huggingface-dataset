# Xylolabs/granite-4.2-8b-Tensix-BFP8

## Resumen

Xylolabs/granite-4.2-8b-Tensix-BFP8 es una cuantizacion del modelo base ibm-granite/granite-4.2-8b de IBM, adaptada especificamente para su ejecucion en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y publica los pesos en dos variantes de precision empaquetada: `bfp8-packed` (bfloat8_b en atencion y MLP, resto en BF16) y `bfp4-packed` (bfloat4_b en atencion y MLP, resto en BF16).

La relevancia de esta publicacion radica en que permite desplegar un LLM de ~8.000 millones de parametros sobre hardware de inferencia no-GPU con un formato de coma flotante por bloques nativo de las unidades Tensix. El repositorio ocupa 14,6 GB e incluye los dos formatos empaquetados, junto con metricas de divergencia KL frente al modelo original y mediciones de rendimiento reales sobre chips Blackhole p300c (desde 1 hasta 4 chips, con paralelismo tensorial TP4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de ibm-granite/granite-4.2-8b; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el ID indica 8b, pero no se ha verificado el recuento) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la evaluacion KL menciona posiciones hasta 4.096 en tg128 d=4096) |
| Tipos de cuantizacion | bfloat8_b (BFP8) y bfloat4_b (BFP4) en atencion y MLP; resto en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` (6,135 GB) y `bfp8-packed/` (10,119 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es ibm-granite/granite-4.2-8b, un transformer denso de la familia Granite 4.x de IBM. Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento en formato de coma flotante por bloques (block floating point) mediante su herramienta tensix-bfp-gptq, orientada a las unidades Tensix. Las capas de atencion y MLP se convierten a `bfloat8_b` o `bfloat4_b`, mientras que el resto de tensores permanecen en BF16, lo que reduce el tamano empaquetado a 10,1 GB (BFP8) o 6,1 GB (BFP4) frente a los 14,6 GB del repositorio completo.

La calidad de la cuantizacion se mide con divergencia KL frente al modelo BF16 original sobre 16.216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat: 0,00487 de KL media para BFP8 y 0,13995 para BFP4. En pruebas de paridad greedy sobre Blackhole p300c se reporta `30+2/32` en BFP8 y `32/32` en BFP4, con un PCC minimo por capa de 0,999865. No se detallan en la informacion proporcionada los datos de preentrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva en 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Razonamiento y generacion de codigo heredados del modelo base Granite 4.2 (no se detallan capacidades especificas en la model card).
- Soporte de plantilla de chat (la evaluacion KL se realiza tambien con chat template).
- Ejecucion en NPU Tenstorrent mediante `tensix-runner` y `ttnn` (0.83.0 en las mediciones reportadas).
- Compatibilidad con paralelismo tensorial en 1, 2 o 4 chips (TP4 con `FABRIC_1D_RING`).
- Desempaquetado a BF16 mediante `python -m tensix_bfp.packed unpack` para inspeccion o reutilizacion.
- Deteccion especulativa (MTP) mencionada como desactivada en las mediciones, lo que sugiere soporte experimental no confirmado.

## Casos de uso

- Inferencia en servidores Tenstorrent Blackhole o Wormhole: el modelo esta empaquetado para ejecutarse directamente sobre NPU Tensix con `tensix-runner`, evitando GPUs y aprovechando el formato BFP nativo de las unidades Tensix.
- Despliegue en edge o entornos de bajo consumo: la variante `bfp4-packed` ocupa 6,1 GB y se ejecuta en 1 chip a 67 W con 30,27 tok/s sostenidos, adecuada para servidores de bajo presupuesto energetico.
- Atencion al cliente multilingue: con 12 idiomas soportados y plantilla de chat, puede gestionar conversaciones en espanol, ingles, aleman, frances, japones, arabe, chino, etc.
- Generacion de codigo asistida en entornos con hardware Tenstorrent: integrable en pipelines de desarrollo donde ya existan NPUs Tensix sin GPU disponible.
- Evaluacion comparativa de cuantizacion BFP8 frente a BFP4: el repositorio publica KL y paridad greedy, lo que permite medir el impacto de precision en tareas propias antes de elegir carpeta.
- Investigacion sobre formatos block-floating-point: el paquete `tensix-bfp-gptq` y las metricas permiten reproducir y extender el estudio a otros modelos Granite.
- Prototipado de paralelismo tensorial TP4: la configuracion de 4 chips reportada (5.357 tok/s de prefill, 34,31 tok/s de decode) sirve para validar despliegues multi-chip.

## Benchmarks y rendimiento

Paridad y divergencia frente a BF16 (16.216 posiciones, WikiText-2 e Wikipedia KO):

| Carpeta | Formato | Tamano (GB) | Mean KL | Paridad greedy | PCC min por capa |
|---|---|---:|---:|---|---:|
| `bfp4-packed/` | bfloat4_b atencion+MLP, resto BF16 | 6,135 | 0,13995 | 32/32 | no disponible |
| `bfp8-packed/` | bfloat8_b atencion+MLP, resto BF16 | 10,119 | 0,00487 | 30+2/32 | 0,999865 |

Rendimiento en Tenstorrent Blackhole p300c (batch 1, decode trazado plano, MTP off, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.176,00 | 31,80 | 29,20 | 30,27 | 67,1 | 2,220 |
| `bfp8-packed/` | 1 | 4.348,24 | 28,00 | 26,38 | 27,92 | 69,7 | 2,497 |
| `bfp8-packed/` | 2 | 5.411,88 | 30,92 | 28,82 | 30,63 | 101,4 | 3,309 |
| `bfp8-packed/` | 4 | 5.357,07 | 34,31 | 31,75 | 34,09 | 180,9 | 5,307 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Las mediciones indican que 2 chips maximizan el prefill (5.411,88 tok/s) mientras que 4 chips maximizan el decode (34,31 tok/s), con un coste energetico por token notablemente superior (5,307 J/tok frente a 2,220 J/tok de 1 chip en BFP4).

## Requisitos de hardware

- VRAM: no aplica inferencia en GPU; el modelo se ejecuta en NPU Tenstorrent Tensix (Wormhole/Blackhole).
- En NPU: `bfp4-packed` cabe en 1 chip Blackhole p300c; `bfp8-packed` funciona en 1, 2 o 4 chips con TP.
- GPU consumer: no es el objetivo de esta cuantizacion. Los formatos BFP8/BFP4 son especificos de Tensix; para GPU habria que usar el modelo base Granite 4.2 8b en BF16/GGUF/AWQ.
- Despliegue: `tensix-runner` v0.2.0 o superior y `ttnn` 0.83.0 (probado). Herramientas auxiliares: `tensix-bfp-gptq` para empaquetado/desempaquetado.
- Consumo y latencia: 1 chip BFP4 a 67 W (30,27 tok/s sostenidos), 1 chip BFP8 a 69,7 W (27,92 tok/s), 4 chips BFP8 a 180,9 W (34,09 tok/s). Prefill entre 4.176 y 5.411 tok/s segun configuracion.
- Almacenamiento: 6,135 GB (bfp4) o 10,119 GB (bfp8) empaquetados; 14,6 GB para el repo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs granite-4.2-8b-Tensix-BFP8 | no verificado (ID indica 8b) | no disponible | BFP8/BFP4 empaquetado | Apache 2.0 | Tenstorrent Tensix |
| ibm-granite/granite-4.2-8b (base) | ~8b (no verificado) | no disponible | BF16/FP16 safetensors | Apache 2.0 | GPU/CPU genericos |
| Xylolabs granite-4.2-8b-Tensix-BFP4 | no verificado | no disponible | BFP4 empaquetado | Apache 2.0 | Tenstorrent Tensix |

No se dispone en la informacion proporcionada de comparativas contra otras cuantizaciones del mismo modelo (GGUF, AWQ, GPTQ) ni frente a modelos de tamano similar en hardware Tenstorrent.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,13995, unas 28 veces mayor que BFP8 (0,00487); para tareas sensibles a la precision conviene usar `bfp8-packed` o el modelo base.
- Los formatos BFP8/BFP4 son dependientes de la pila Tenstorrent (`tensix-runner`, `ttnn`); no son directamente consumibles por vLLM, llama.cpp, Ollama o TGI sin conversiones adicionales.
- Repositorio con muy baja traccion (31 descargas, 0 likes) y publicado recientemente (noviembre de 2026); el soporte y mantenimiento no estan garantizados.
- La model card es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El README menciona el ID `granite-4.2-8b-Tenstorrent-Tensix` en comandos de descarga, distinto del ID real del repositorio (`Xylolabs/granite-4.2-8b-Tensix-BFP8`); hay que ajustar la ruta al descargar.
- El rendimiento se mide con MTP desactivado y batch 1; no hay datos para batch grande ni para decodificacion especulativa.
- Las metricas de paridad se han medido en texto ingles/coreano; el resto de idiomas declarados no tienen verificacion publicada.
- El modelo base Granite 4.2 8b puede alucinar y presenta los sesgos tipicos de LLMs entrenados con datos web; no se han publicado evaluaciones de sesgo especificas para esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero el NOTICE del repositorio documenta los cambios realizados; conviene revisarlo antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/granite-4.2-8b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (BENCHMARKS.md en el repo): https://huggingface.co/Xylolabs/granite-4.2-8b-Tensix-BFP8/blob/main/BENCHMARKS.md
