# Xylolabs/granite-4.2-8b-Tensix-BFP8

## Resumen

`Xylolabs/granite-4.2-8b-Tensix-BFP8` es una cuantización del modelo `ibm-granite/granite-4.2-8b` de IBM, adaptada específicamente para su ejecución sobre NPUs Tensix de Tenstorrent (arquitectura Blackhole). La desarrolla Xylolabs y emplea formatos de coma flotante por bloques (block floating point, BFP) propios de Tenstorrent: `bfloat8_b` para las capas de atención y MLP, manteniendo el resto en bf16. El resultado se almacena como tiles Tensix en formato empaquetado (`bfp8-packed/`), con un tamaño de 10,119 GB.

El problema que resuelve es la falta de pesos nativos optimizados para el hardware de Tenstorrent: los checkpoints estándar de Transformers no se ejecutan de forma eficiente en Tensix, y esta cuantización permite cargar el modelo directamente con `tensix-runner`. La calidad de la cuantización es alta: la divergencia KL media frente a BF16 es de 0,00487 sobre 16.216 posiciones de texto en inglés y coreano, lo que la sitúa como una opción prácticamente lossless para producción en este hardware.

Es relevante ahora porque el ecosistema Tenstorrent (TT-Metal, TT-NN, TT-Forge) está madurando y empieza a necesitar un catálogo de modelos cuantizados listos para usar. Este checkpoint, junto con su variante BFP4 en el mismo repositorio, ofrece un punto de partida validado para desplegar un modelo de 8B en NPUs Blackhole con un consumo de 70,1 W en decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base granite-4.2-8b de IBM) |
| Parametros totales | no disponible (el recuento no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) en atención y MLP; resto en bf16; empaquetado como tiles Tensix |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes (`tensix_pack.json`, `quant4.json`); convertible a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-4.2-8b`, un transformer de IBM del que esta ficha no dispone de detalles de entrenamiento en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO). Lo que sí documenta el autor es el proceso de cuantización: se aplica BFP (block floating point) con formato `bfloat8_b` a las capas de atención y MLP, dejando el resto de pesos en bf16, y se almacenan los tensores como tiles Tensix nativos mediante las herramientas `tensix-bfp-gptq` y `tensix-runner`.

La innovación técnica principal es el empaquetado en tiles Tensix, que elimina la necesidad de conversión en tiempo de carga en el dispositivo. Los pesos empaquetados son idénticos a la rejilla sin empaquetar salvo por el signo del cero (-0.0 se carga como +0.0). La validación en dispositivo muestra que 32 tokens greedy coinciden con `transformers` sobre los mismos pesos (cuando difieren, los dos logits superiores de `transformers` están dentro de un paso de bfloat16), y las capas 0, 20 y 39 presentan una PCC de al menos 0,99986.

## Capacidades

- Generación de texto multilingüe en 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Conversación multi-turno mediante plantilla de chat (la validación KL incluye texto plano y formato chat).
- Razonamiento y generación de código heredados del modelo base granite-4.2-8b (capacidades específicas del base no detalladas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue en NPUs Tenstorrent Blackhole: cargar el modelo con `tensix-runner` en una TT-QuietBox 2 para servir generación de texto con prefill de 4.080 tok/s (pp512) y decodificación de 25,8 tok/s (tg128), apropiado para entornos con restricciones de consumo (70,1 W en decodificación).
- Inferencia de bajo consumo energético: el consumo medido de 70,1 W en decodificación lo hace adecuado para despliegues en los que el presupuesto térmico y eléctrico es crítico, como estaciones de trabajo o edge servers con NPU dedicada.
- Servicio de chat multilingüe: el modelo cubre 12 idiomas y ha sido validado en calidad de cuantización sobre inglés y coreano, por lo que sirve para asistentes conversacionales en mercados europeos y asiáticos.
- Evaluación de cuantización en hardware Tenstorrent: la carpeta incluye datos de KL frente a BF16 (0,00487) que permiten usar el checkpoint como referencia para comparar otras cuantizaciones BFP4/BFP8 en la misma plataforma.
- Prototipado de pipelines de Transformers: la conversión a bf16 mediante `tensix_bfp.packed` permite validar el modelo en `transformers` antes de moverlo a la NPU, útil para desarrollo y depuración.
- Investigación en formatos BFP: el repositorio separa BFP4 (6,135 GB, KL 0,13995) y BFP8 (10,119 GB, KL 0,00487), lo que permite estudiar el compromiso entre tamaño, latencia y fidelidad en un mismo modelo.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificación trazada sin MTP, relojes de fábrica, media de 3 ejecuciones):

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 4.176 | 4.080 |
| Primer token, prompt de 512 tokens (ms) | 122,6 | 125,5 |
| Decodificación tg128 (tok/s) | 31,8 | 25,8 |
| Decodificación a profundidad 4096 (tok/s) | 29,2 | 26,1 |
| Consumo en decodificación (W) | 67,1 | 70,1 |
| Tamano empaquetado (GB) | 6,135 | 10,119 |
| KL media frente a BF16 | 0,13995 | 0,00487 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (arquitectura Blackhole); probado en una TT-QuietBox 2 con un chip de placa p300c.
- VRAM: no aplica en el sentido convencional; el modelo se ejecuta en memoria de la NPU. El tamaño empaquetado de BFP8 es de 10,119 GB y el de BFP4 de 6,135 GB.
- GPU: no está diseñado para GPU; requiere `tensix-runner` y TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0).
- Consumer GPU: no disponible para este formato empaquetado; para ejecución en GPU habría que descomprimir a bf16 con `tensix-bfp-gptq`.
- Opciones de despliegue: `tensix-runner` (versión e4361257 o posterior); conversión a bf16 para `transformers` mediante `python -m tensix_bfp.packed unpack`.
- Latencia: primer token de 125,5 ms con prompt de 512 tokens (BFP8); throughput de decodificación de 25,8 tok/s a batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| Xylolabs granite-4.2-8b-Tensix-BFP8 | no disponible | no disponible | Tensix tiles BFP8 | Tenstorrent Blackhole | Apache 2.0 |
| Xylolabs granite-4.2-8b-Tensix-BFP4 | no disponible | no disponible | Tensix tiles BFP4 | Tenstorrent Blackhole | Apache 2.0 |
| ibm-granite/granite-4.2-8b | no disponible | no disponible | safetensors bf16 | GPU/CPU (Transformers) | Apache 2.0 |

No se dispone de datos de benchmarks de calidad del modelo base en la información proporcionada, por lo que la comparación se limita a formato, hardware y licencia.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos empaquetados solo se cargan con `tensix-runner` e4361257 o posterior sobre NPUs Tensix; no son directamente utilizables en GPU o CPU sin descomprimir a bf16.
- Pérdida de fidelidad por cuantización: KL media de 0,00487 frente a BF16 en BFP8 (y 0,13995 en BFP4), medida sobre 16.216 posiciones de inglés y coreano; la calidad en otros idiomas no está cuantificada.
- Sesgos y alucinaciones: no se documentan en la información disponible; se heredan los del modelo base granite-4.2-8b, no evaluados aquí.
- Limitaciones de contexto: la longitud de contexto del modelo no se especifica en la información proporcionada.
- Licencia: Apache 2.0, igual que el modelo base; los cambios se listan en `NOTICE`. No se indican restricciones adicionales para uso comercial.
- Repositorio en evolución: la model card registra cambios recientes (eliminación de las carpetas sin empaquetar `bfp4/` y `bfp8/` el 2026-12-12), por lo que conviene fijar la versión de `tensix-runner` y del propio repo en producción.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo ni los requisitos de memoria a partir del tamaño de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/granite-4.2-8b-Tensix-BFP8/blob/main/BENCHMARKS.md
