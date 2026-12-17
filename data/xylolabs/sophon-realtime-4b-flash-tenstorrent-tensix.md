# Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix

## Resumen

Sophon-Realtime-4B-Flash-Tenstorrent-Tensix es una cuantización de los pesos del modelo base adventists-ai/Sophon-Realtime-4B-Flash, publicada por Xylolabs y orientada específicamente al hardware Tensix de Tenstorrent. El repositorio distribuye safetensors en BF16 cuyas matrices lineales del decodificador están cuantizadas de forma bit-exacta a la rejilla `ttnn.bfloat8_b` (block-floating-point de 8 bits), mientras que las normas y los embeddings permanecen en BF16. El resultado es un paquete de 4,639 GB empaquetados que puede ejecutarse directamente sobre un chip Tenstorrent Blackhole `p300c` mediante las herramientas `tensix-runner` y `tensix-kernels` del propio autor.

El modelo base es un modelo de generación de texto de 4B parámetros (según se deduce de su nombre), pero la model card no documenta arquitectura, contexto ni datos de entrenamiento del original. La relevancia de esta ficha está en que demuestra un flujo de cuantización reproducible para aceleradores no-GPU con métricas de fidelidad verificables: una divergencia KL media de 0,001309 respecto a BF16 y un top-1 del 98,31 %. La licencia es Apache 2.0 y el repositorio se actualizó por última vez el 16 de diciembre de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de generación de texto; cuantización block-floating-point sobre capas lineales del decodificador) |
| Parametros totales | 4B (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; los benchmarks usan `max_seq=4224` y decodificación hasta 4096 tokens |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) en matrices lineales del decodificador; BF16 en normas y embeddings |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 bit-exacto sobre la rejilla `ttnn.bfloat8_b`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Sophon-Realtime-4B-Flash (tipo de transformer, número de capas, atención, etc.), ni datos de entrenamiento, tokens, composición del dataset o si hubo RLHF/DPO. Lo que sí documenta es el proceso de cuantización: las matrices lineales del decodificador se llevan a la rejilla `ttnn.bfloat8_b` de Tenstorrent, un formato block-floating-point de 8 bits, mientras que las capas de normalización y los embeddings se mantienen en BF16. Los pesos se almacenan como safetensors en BF16 cuyos valores cuantizados caen exactamente en la rejilla, de modo que el runtime de Tenstorrent puede cargarlos sin recuantizar.

El repositorio indica que el checkpoint base utilizado es `052cb793` de adventists-ai/Sophon-Realtime-4B-Flash. La cuantización se valida con dos métricas de fidelidad frente a BF16: KL media de 0,001309 y top-1 del 98,31 %. En la prueba de paridad en hardware se reporta coincidencia greedy 32/32 con la referencia en CPU y una PCC mínima por capa de 0,999992.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Inferencia en aceleradores Tenstorrent Tensix (Blackhole) mediante `tensix-runner` y `tensix-kernels`.
- Decodificación trazada con kernels optimizados (`--kernels`) y decodificación plana.
- Soporte de secuencias largas en las pruebas publicadas (hasta 4096 tokens de contexto en decodificación).
- Capacidades de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Blackhole: el paquete está pensado para ejecutarse directamente sobre un chip `p300c` con `tensix-runner run bfp8 --kernels`, lo que permite servir generación de texto en hardware no-GPU con un consumo medido de 72,5 W y 0,822 J/token.
- Inferencia de bajo consumo en edge o entornos con restricciones térmicas: con 72,5 W sostenidos y 88,12 tok/s en `tg512`, el modelo encaja en despliegues donde una GPU dedicada no es viable.
- Evaluación de fidelidad de cuantización: el repositorio sirve como referencia reproducible para comparar BFP8 frente a BF16 (KL 0,001309, top-1 98,31 %, paridad greedy 32/32).
- Prototipado de pipelines de generación de texto en entornos de investigación con hardware Tenstorrent, usando las herramientas open source del autor.
- Benchmarking de kernels Tensix: los datos de `pp512` (4.914,52 tok/s), `tg128` (84,97 tok/s a d0 y 71,73 tok/s a d4096) permiten validar implementaciones de kernels.
- Integración en flujos de cuantización automatizados: el formato safetensors bit-exacto sobre la rejilla `bfloat8_b` facilita pipelines de conversión y verificación sin recuantización en el runtime.

## Benchmarks y rendimiento

Rendimiento en un chip Tenstorrent Blackhole `p300c` a 180 W TDP (72,5 W medidos), decodificación trazada con `--kernels`, `max_seq=4224`, un solo usuario:

| Metrica | Valor |
|---|---|
| pp512 (tok/s) | 4.914,52 |
| tg128 d0 (tok/s) | 84,97 |
| tg128 d4096 (tok/s) | 71,73 |
| tg512 sostenido (tok/s) | 88,12 |
| Potencia (W) | 72,5 |
| Energía (J/tok) | 0,822 |
| Paridad vs referencia CPU | 32/32 greedy, PCC mínima por capa 0,999992 |

Fidelidad de la cuantización frente a BF16:

| Metrica | Valor |
|---|---|
| KL media | 0,001309 |
| Top-1 | 98,31 % |
| Tamaño empaquetado | 4,639 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chip Tenstorrent Blackhole `p300c` (TT-QuietBox 2), un solo chip.
- Tamaño empaquetado: 4,639 GB para la carpeta `bfp8/`; repositorio completo de 8,1 GB.
- Consumo medido: 72,5 W en la prueba de decodificación, con TDP de 180 W.
- No se documenta soporte para GPU convencionales (A100, H100, RTX 4090) ni para CUDA; el paquete está orientado a `ttnn`/`tt-metal`.
- Despliegue: `tensix-runner` (commit `ce67aea`) y `tensix-kernels`, ambos repositorios de Xylolabs.
- No se dispone de datos de latencia ni throughput en otras plataformas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (cuantizaciones para Tenstorrent Tensix o variantes del modelo base Sophon-Realtime-4B-Flash).

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni comportamiento fuera del inglés; no hay información sobre riesgos de alucinación del modelo base.
- Los pesos están cuantizados a BFP8 en las capas lineales del decodificador; aunque la fidelidad medida es alta (KL 0,001309, top-1 98,31 %), existe una pérdida no nula frente a BF16.
- El paquete está atado al runtime de Tenstorrent (`ttnn`/`tt-metal`) y a las herramientas de Xylolabs; no es un checkpoint portable a llama.cpp, vLLM u Ollama sin conversión adicional.
- La paridad reportada (32/32 greedy) corresponde a una única prueba con decodificación greedy y un solo usuario; no cubre cargas concurrentes ni longitudes superiores a `max_seq=4224`.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base adventists-ai/Sophon-Realtime-4B-Flash.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
