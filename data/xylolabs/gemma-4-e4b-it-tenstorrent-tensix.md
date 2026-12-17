# Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix es una exportacion cuantizada en formato block-floating-point (BFP) del modelo google/gemma-4-E4B-it, empaquetada en tiles nativos de Tensix para su ejecucion en NPUs de Tenstorrent (Blackhole y Wormhole) mediante el runtime tensix-runner. El modelo base es un modelo multimodal any-to-any de Google con arquitectura transformer, del que esta ficha solo documenta la variante cuantizada.

La relevancia de esta publicacion radica en que ofrece dos niveles de cuantizacion optimizados para el formato de datos nativo de Tensix: bfloat4_b (atencion y MLP en 4 bits, resto en bf16, 11,775 GB) y bfloat8_b (atencion y MLP en 8 bits, resto en bf16, 13,720 GB). Segun la model card, la variante bfp8 conserva un top-1 del 98,12 % y una KL media de 0,00169 frente al modelo original, mientras que bfp4 baja a un top-1 del 86,56 % y una KL de 0,09700, medido sobre 7.968 posiciones de chat en ingles y coreano.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., publicada bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-E4B-it); exportacion en tiles Tensix con cuantizacion block-floating-point |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (bfp4-packed), bfloat8_b (bfp8-packed); head, embeddings, audio, vision y resto en bf16 |
| Idiomas soportados | no disponible en la model card (evaluacion en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (bfp4-packed/ y bfp8-packed/); desempaquetables a bf16 con tensix_bfp.packed unpack |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni sus datos de entrenamiento; se limita a indicar que deriva de google/gemma-4-E4B-it con relacion `quantized`. La contribucion tecnica de esta publicacion es el proceso de cuantizacion y empaquetado: atencion y capas MLP se convierten a formatos block-floating-point bfloat4_b o bfloat8_b, mientras que la cabeza de salida, los embeddings, los modulos de audio y vision y el resto de pesos permanecen en bf16. Los pesos se almacenan en tiles compatibles con el formato de datos nativo de Tensix, lo que permite ejecutarlos directamente sobre tt-metal/ttnn sin conversion en tiempo de carga.

El repositorio incluye utilidades de desempaquetado a bf16 (tensix-bfp-gptq) y un runner de inferencia (tensix-runner) con soporte de decodificacion trazada (traced) y kernels optimizados. Segun la model card, todas las filas de benchmark coinciden con `transformers` en 32/32 casos, con un PCC minimo por capa de 0,999980 en configuraciones TP2 (2 chips) y TP4 (4 chips).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline any-to-any).
- Procesamiento multimodal de imagen y audio, segun los modulos vision y audio presentes en los pesos y las banderas `--image` y `--audio` de tensix-runner.
- Razonamiento y respuesta a instrucciones (variante `-it` del modelo base).
- Ejecucion en NPUs Tenstorrent Blackhole y Wormhole mediante tt-metal, ttnn y tt-forge.
- Inferencia con paralelismo tensorial (TP2 y TP4) sobre multiples chips.
- Modo de decodificacion trazada con kernels optimizados para mayor throughput.
- Soporte de cuantizacion seleccionable por carpeta: bfp4-packed (menor huella, mayor perdida de calidad) o bfp8-packed (mayor fidelidad).
- Capacidades de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware Tenstorrent: despliegue del modelo en Blackhole p300c o TT-QuietBox 2 usando tensix-runner, aprovechando el formato de tiles nativo para evitar conversiones en tiempo de ejecucion.
- Asistentes conversacionales multimodales en el borde: el pipeline any-to-any permite procesar texto, imagen y audio en un unico modelo sobre una NPU de bajo consumo (65,8 W en 1 chip con bfp4).
- Prototipado de aplicaciones de vision y audio en NPU: uso de las banderas `--image` y `--audio` de tensix-runner para tareas de descripcion de imagenes o transcripcion y dialogo sobre audio.
- Evaluacion de cuantizacion block-floating-point: comparacion directa entre bfp4 y bfp8 con metricas de KL y top-1 publicadas, util para decidir el compromiso calidad/huella en produccion.
- Servicio de chat de baja latencia en configuracion multi-chip: con TP4 en bfp4 se alcanzan 76,58 tok/s de generacion (tg128) y 3.869 tok/s de prefill (pp512), adecuado para cargas interactivas.
- Despliegue con restricciones energeticas: en 1 chip bfp4 el consumo es de 65,8 W con 0,907 J/tok, apto para entornos con presupuesto termico limitado.
- Investigacion en compilacion y kernels para NPUs: el repositorio sirve como referencia de empaquetado de pesos en tiles Tensix y de integracion con tt-metal/ttnn.

## Benchmarks y rendimiento

Calidad de cuantizacion (7.968 posiciones de chat en ingles y coreano; WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formato | Tamano (GB) | KL media | Top-1 (%) |
|---|---|---:|---:|---:|
| bfp4-packed/ | Atencion y MLP bfloat4_b; resto bf16 | 11,775 | 0,09700 | 86,56 |
| bfp8-packed/ | Atencion y MLP bfloat8_b; resto bf16 | 13,720 | 0,00169 | 98,12 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple, traced, ttnn 0.83.0):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1c traced (kernels) | 1.605 | 57,03 | 59,19 | 65,8 | 0,907 |
| bfp4-packed/ | 2c TP2 traced (kernels) | 2.527 | 66,64 | 65,79 | 104,6 | 1,240 |
| bfp4-packed/ | 4c TP4 traced (kernels) | 3.869 | 76,58 | 74,81 | 192,4 | 2,156 |
| bfp8-packed/ | 1c traced (kernels) | 3.089 | 54,67 | 54,12 | 61,6 | 1,006 |
| bfp4-packed/ | 1c traced (stock) | 4.875 | 27,0 | 26,4 | 49,7 | 1,84 |
| bfp8-packed/ | 1c traced (stock) | 4.852 | 25,5 | 26,0 | 59,2 | 2,32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU Tenstorrent Blackhole p300c (probado en TT-QuietBox 2, 180 W TDP); compatible tambien con Wormhole segun las etiquetas del repositorio.
- Huella de pesos: 11,775 GB (bfp4-packed) y 13,720 GB (bfp8-packed) en disco; requiere memoria de dispositivo suficiente para el modelo completo mas buffers de inferencia.
- Configuraciones validadas: 1 chip (1c), 2 chips con TP2 y 4 chips con TP4.
- Requiere tensix-runner `e4361257`+ para ejecucion basica; imagen y audio requieren `75a66da`+.
- No es un modelo para GPU consumer (RTX 4090, etc.): los pesos estan empaquetados en tiles Tensix y dependen de tt-metal/ttnn. No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Throughput medido en Blackhole p300c: hasta 3.869 tok/s de prefill (pp512) con TP4 en bfp4 y hasta 76,58 tok/s de generacion (tg128) con TP4 en bfp4.
- Consumo medido entre 49,7 W y 192,4 W segun configuracion y modo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada. Comparativa estructural:

| Modelo | Formato | Tamano | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix (bfp4/bfp8) | Tiles Tensix BFP | 11,775 / 13,720 GB | no disponible | Apache 2.0 | NPUs Tenstorrent |
| google/gemma-4-E4B-it (modelo base) | safetensors (bf16) | no disponible | no disponible | no disponible en esta ficha | GPU/CPU generica |
| Otras cuantizaciones del modelo base (GGUF, AWQ, GPTQ) | no disponible | no disponible | no disponible | no disponible | GPU/CPU generica |

## Limitaciones y advertencias

- La variante bfp4-packed pierde calidad de forma apreciable: top-1 del 86,56 % frente al 98,12 % de bfp8, con KL media 57 veces mayor. Para tareas sensibles a la fidelidad se recomienda bfp8.
- La evaluacion de calidad se limita a 7.968 posiciones de chat en ingles y coreano; no hay datos para otros idiomas ni para tareas de codigo, matematicas o vision.
- Dependencia estricta del ecosistema Tenstorrent (tensix-runner, tt-metal, ttnn, tt-forge); no es portable a GPU o CPU sin desempaquetar a bf16 con tensix-bfp-gptq.
- Los kernels optimizados (`--kernels`) y el soporte de imagen/audio requieren versiones concretas de tensix-runner; versiones anteriores funcionan en modo stock con menor throughput de generacion (27,0 frente a 57,03 tok/s en bfp4 1c).
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 para esta exportacion; los cambios respecto al modelo base se listan en el fichero NOTICE. Las condiciones de uso del modelo base google/gemma-4-E4B-it no se detallan en la informacion disponible.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos para esta variante cuantizada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Runtime de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
