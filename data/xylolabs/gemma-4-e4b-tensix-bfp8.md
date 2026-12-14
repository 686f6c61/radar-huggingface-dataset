# Xylolabs/gemma-4-E4B-Tensix-BFP8

## Resumen

Gemma 4 E4B Tensix BFP8 es una cuantizacion del modelo google/gemma-4-E4B realizada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion de pesos optimizada para hardware NPU: las capas de atencion y MLP se almacenan en formato block-floating-point bfloat8_b, mientras que el resto de pesos permanece en bf16. El paquete resultante ocupa 13,72 GB y se distribuye como tiles Tensix empaquetados, cargables mediante la herramienta tensix-runner.

El modelo base es Gemma 4 E4B, de la familia Gemma 4 del equipo de Google DeepMind (paper arXiv:2607.02770). La ficha del repositorio no detalla arquitectura, numero de parametros ni longitud de contexto del modelo original, por lo que esos datos no se pueden confirmar aqui. La relevancia de esta publicacion es doble: por un lado, demuestra un flujo de cuantizacion block-floating-point (BFP) aplicado a un modelo multimodal any-to-any; por otro, ofrece pesos listos para desplegar en hardware Tenstorrent, con metricas de rendimiento y calidad (KL respecto a BF16) publicadas.

La cuantizacion BFP8 mantiene una divergencia media de KL de 0,00186 frente al modelo en BF16 sobre 8.176 posiciones de texto en ingles y coreano, un valor muy bajo que sugiere una perdida de calidad minima. El modelo se distribuye bajo licencia Apache 2.0, la misma del modelo base, y esta pensado para inferencia en NPUs Tenstorrent, no para GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E4B; pesos empaquetados como tiles Tensix) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8) en atencion y MLP; bf16 en el resto; tambien disponible bfloat4_b (BFP4) en la carpeta bfp4-packed |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y tiles Tensix empaquetados (tensix_pack.json, quant4.json); descomprimibles a bf16 para Transformers |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Gemma 4 E4B (tipo de transformer, atencion, numero de capas o regimen de entrenamiento). Lo que si documenta esta ficha es el proceso de cuantizacion: las capas de atencion y MLP se convierten a formato block-floating-point bfloat8_b, mientras que el resto de pesos se mantiene en bf16. Los pesos cuantizados se almacenan como tiles Tensix (formato nativo de las NPUs de Tenstorrent) y se empaquetan en las carpetas `bfp8-packed/` y `bfp4-packed/`.

La tecnica BFP agrupa valores en bloques con un exponente compartido, lo que reduce el almacenamiento manteniendo una precision razonable. Segun la model card, la cuantizacion BFP8 alcanza una KL media de 0,00186 frente a BF16, mientras que BFP4 sube a 0,05101, ambas dentro del limite de 1,5 veces la referencia Q4_K_M. No se detallan datos de entrenamiento, tokens vistos ni si hubo RLHF o DPO, ya que el modelo base no se reentrena en este repositorio.

## Capacidades

- Generacion de texto y conversacion multimodal: el pipeline declarado es any-to-any, heredado del modelo base Gemma 4 E4B.
- Procesamiento de imagenes: el modelo base incluye torre de vision, aunque la model card indica que dicha torre aun no se ejecuta en el dispositivo Tenstorrent (solo se soportan prompts de texto en NPU).
- Razonamiento y generacion de codigo: capacidades propias del modelo base, no verificadas en esta ficha.
- Soporte multilingue: la evaluacion de KL incluye texto en ingles y coreano; el resto de idiomas no esta documentado.
- Inferencia en hardware Tenstorrent: ejecucion nativa en Wormhole y Blackhole mediante tensix-runner.
- Descompresion a bf16 para uso en Transformers: permite emplear el modelo en entornos GPU convencionales tras descomprimir los tiles.

## Casos de uso

- Despliegue en NPUs Tenstorrent: el caso principal; permite ejecutar Gemma 4 E4B en placas Wormhole o Blackhole con los pesos ya empaquetados, sin conversion adicional.
- Inferencia de bajo consumo: con un consumo medido de 54,5 W en decodificacion sobre un chip Blackhole, es adecuado para entornos con restricciones energeticas.
- Servicio de chat de texto en produccion: con 4.865 tok/s de prefill y 26 tok/s de decodificacion en Blackhole, sirve para asistentes conversacionales de baja concurrencia.
- Evaluacion comparativa de cuantizaciones: las carpetas BFP4 y BFP8 permiten medir el compromiso entre tamano (11,78 GB frente a 13,72 GB) y calidad (KL 0,051 frente a 0,00186).
- Investigacion en cuantizacion block-floating-point: util para estudiar el impacto de BFP en modelos multimodales y validar la fidelidad numerica frente a BF16.
- Prototipado en Transformers: tras descomprimir a bf16 con tensix_bfp.packed, se puede integrar en pipelines existentes de Hugging Face para pruebas o fine-tuning ligero.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones):

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 4.776 | 4.865 |
| Primer token, prompt de 512 tokens (ms) | 107,2 | 105,2 |
| Decodificacion tg128 (tok/s) | 26,8 | 26,0 |
| Decodificacion a profundidad 4096 (tok/s) | 26,4 | 25,4 |
| Consumo en decodificacion (W) | 55,4 | 54,5 |
| KL media frente a BF16 | 0,05101 | 0,00186 |
| Tamano empaquetado (GB) | 11,775 | 13,720 |

La model card indica que en el dispositivo 32 tokens greedy coinciden con transformers sobre los mismos pesos, y que las capas 0, 21 y 41 alcanzan una PCC de al menos 0,99994. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las metricas publicadas corresponden a un chip Blackhole de una placa p300c (TT-QuietBox 2).
- VRAM: no aplica en el sentido convencional; el modelo se ejecuta en memoria de la NPU. El tamano empaquetado es de 13,72 GB (BFP8) y 11,78 GB (BFP4).
- GPU convencionales: no es el destino previsto; para usar en GPU hay que descomprimir a bf16 con tensix_bfp.packed, lo que aumenta el requisito de memoria.
- Software: tensix-runner e4361257 o posterior, sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0).
- Despliegue: tensix-runner para NPU; Transformers tras descompresion a bf16.
- Latencia y throughput: primer token en 105,2 ms (BFP8) con prompt de 512 tokens; decodificacion de 26 tok/s a batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E4B-Tensix BFP8 | no disponible | no disponible | bfloat8_b + bf16 | Apache 2.0 | Tenstorrent Tensix |
| Xylolabs gemma-4-E4B-Tensix BFP4 | no disponible | no disponible | bfloat4_b + bf16 | Apache 2.0 | Tenstorrent Tensix |
| google/gemma-4-E4B (base) | no disponible | no disponible | bf16 | Apache 2.0 | GPU/CPU convencional |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La torre de vision no se ejecuta en el dispositivo Tenstorrent; solo se admiten prompts de texto en NPU.
- El modelo esta disenado para hardware Tenstorrent; no es directamente utilizable en GPU sin descomprimir a bf16.
- Requiere tensix-runner e4361257 o posterior y TT-NN 0.83.0; versiones anteriores pueden no cargar los tiles.
- La cuantizacion BFP4 introduce una divergencia de KL notablemente mayor (0,05101) que BFP8 (0,00186); para tareas sensibles a la precision conviene BFP8.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma del modelo base en esta ficha.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar el NOTICE para los cambios introducidos por Xylolabs.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Paper Gemma 4: https://arxiv.org/abs/2607.02770
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-E4B-Tensix-BFP8/blob/main/BENCHMARKS.md
