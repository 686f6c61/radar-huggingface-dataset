# Xylolabs/Kolibri-1.1-Tenstorrent-Tensix

## Resumen

Kolibri-1.1-Tenstorrent-Tensix es una exportación cuantizada y empaquetada en teselas del modelo Aleph-Alpha/Bienenelfe-1.1 (anteriormente conocido como Kolibri-1.1), un modelo de mezcla de expertos (MoE) de Aleph Alpha orientado a alemán e inglés. La publicación corre a cargo de Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y está pensada para ejecutarse sobre aceleradores Tensix de Tenstorrent mediante el runtime `tensix-runner` (v0.5.2 o superior).

El formato emplea block floating point: los expertos de 24 capas y todo lo que queda fuera de los expertos se almacenan en `bfloat8_b`, mientras que los expertos de las otras 23 capas usan `bfloat4_b`; el router se mantiene en `bf16`. El paquete `mixed-packed/` ocupa 62,400 GB y está diseñado para dos chips Blackhole, llenando unos 59 de sus 64 GiB de memoria con una longitud máxima de 2.176 tokens (prompt y respuesta combinados).

Su relevancia radica en que demuestra la viabilidad de servir un MoE grande con cuantización de precisión mixta sobre hardware no-GPU, con métricas de degradación publicadas (KL medio de 0,0397 y top-1 del 92,12 % frente al modelo base en 16.212 posiciones) y datos de rendimiento reales en dos Blackhole p300c (502 tok/s en prefill de 512 tokens y 57,89 tok/s en decodificación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según el modelo base Aleph-Alpha/Bienenelfe-1.1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2.176 tokens (prompt y respuesta combinados) en el paquete `mixed-packed/` |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` (expertos de 24 capas y todo lo no-experto), `bfloat4_b` (expertos de 23 capas), router en `bf16` |
| Idiomas soportados | Alemán e inglés (según la model card del modelo base) |
| Licencia | Apache 2.0 (con `NOTICE` de cambios) |
| Formato de pesos | Safetensors empaquetados en teselas (`mixed-packed/`), con utilidad de desempaquetado a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Aleph-Alpha/Bienenelfe-1.1, una mezcla de expertos (MoE) para alemán e inglés. Sobre esa base, Xylolabs aplica una transformación de cuantización en block floating point orientada a las unidades Tensix de Tenstorrent, con empaquetado en teselas y precisión diferenciada por componente: `bfloat8_b` para la parte no-experta y para los expertos de 24 capas, `bfloat4_b` para los expertos de las otras 23 capas, y `bf16` para el router. El resultado se carga en dos chips Blackhole y utiliza el stack `tt-metal`/`ttnn` a través de `tensix-runner` y `tensix-kernels`.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo fases de RLHF o DPO. La cuantización se evaluó midiendo la divergencia KL y el top-1 respecto al modelo base en 16.212 posiciones en inglés y coreano (la mitad en formato de chat): KL medio de 0,0397 y top-1 del 92,12 % en CPU de referencia, y KL medio de 0,0427 con top-1 del 91,69 % ejecutando directamente en los chips.

## Capacidades

- Generación de texto en alemán e inglés, heredada del modelo base Bienenelfe-1.1.
- Modelo de mezcla de expertos con enrutado en `bf16` y cómputo mayoritario en `bfloat8_b`/`bfloat4_b`.
- Cuantización block floating point nativa para Tensix (`bfloat8_b` y `bfloat4_b`) compatible con `tensix-runner` v0.5.2 o superior.
- Desempaquetado a `bf16` mediante `python -m tensix_bfp.packed unpack` (repositorio `tensix-bfp-gptq`) para su uso con Transformers.
- Ejecución multi-chip: el paquete `mixed-packed/` está pensado para dos chips Blackhole.
- Soporte de trazas de ejecución (`--trace`) en `tensix-runner`.
- Tool calling, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia local sobre aceleradores Tenstorrent: el paquete `mixed-packed/` permite servir el MoE en dos chips Blackhole p300c ocupando unos 59 de 64 GiB, con 57,89 tok/s en decodificación y 89,8 W de consumo, útil en entornos con limitaciones energéticas frente a GPUs.
- Evaluación de cuantización block floating point: las métricas KL (0,0397) y top-1 (92,12 %) permiten comparar la degradación del export frente al modelo base y validar recetas de cuantización en hardware Tensix.
- Despliegue en clústeres con QuietBox 2: la configuración documentada (dos p300c en QuietBox 2) sirve como referencia reproducible para montar un nodo de inferencia de texto en alemán e inglés.
- Procesamiento de prompts cortos en producción: la ventana de 2.176 tokens combinados encaja en tareas de QA, resumen breve y clasificación donde no se requiere contexto largo.
- Pipelines de generación de texto en alemán: con 502 tok/s en prefill de 512 tokens, resulta adecuado para cargas por lotes moderadas en un entorno europeo.
- Desarrollo e investigación sobre el stack Tenstorrent: el flujo con `tensix-runner`, `tensix-kernels` y `tt-forge`/`ttnn` sirve para experimentar con kernels personalizados y comparar rendimiento con/sin trazas.
- Conversión a `bf16` para validación cruzada: gracias a la utilidad de desempaquetado, se pueden ejecutar las mismas ponderaciones en Transformers y contrastar salidas frente a la ejecución en chip.

## Benchmarks y rendimiento

Métricas de calidad de la cuantización (`mixed-packed/`, 16.212 posiciones en inglés y coreano, mitad en formato chat):

| Metrica | Referencia | En chip |
|---|---:|---:|
| KL media | 0,0397 | 0,0427 |
| Top-1 | 92,12 % | 91,69 % |

Rendimiento en dos Blackhole p300c (QuietBox 2, 30 de diciembre de 2026; decodificación con traza, un usuario, mediana de tres ejecuciones; `tensix-runner` y `tensix-kernels` v0.5.2):

| Paquete | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|
| `mixed-packed/` | 2 | 502 | 57,89 | 89,8 | 1,41 |

La potencia y la energía se midieron sobre 512 tokens nuevos a 63,83 tok/s. No se publicaron resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Tablas completas en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM/memoria: el paquete `mixed-packed/` pesa 62,400 GB y ocupa aproximadamente 59 de los 64 GiB de memoria de dos chips Blackhole, con contexto máximo de 2.176 tokens.
- Aceleradores recomendados: dos chips Tenstorrent Blackhole p300c (probado en QuietBox 2); el repositorio completo mide 120,7 GB.
- GPU de consumo: no aplica en la configuración documentada; esta exportación está orientada a Tensix. Para Transformers es necesario desempaquetar a `bf16` (requiere notablemente más memoria que el formato cuantizado).
- Opciones de despliegue: `tensix-runner` v0.5.2 o superior con `tensix-kernels` v0.5.2; `tensix_bfp.packed unpack` para generar pesos `bf16` compatibles con Transformers.
- Latencia y throughput: 502 tok/s en prefill de 512 tokens; 57,89 tok/s en decodificación con traza y un usuario; 63,83 tok/s en la medición de energía. La primera ejecución compila kernels y tarda más; las siguientes cargan los pesos en unos dos minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Hardware | Licencia |
|---|---|---|---|---|---|
| Kolibri-1.1-Tenstorrent-Tensix | MoE (total no disponible) | 2.176 tokens | BFP8/BFP4 mixto | 2x Blackhole p300c | Apache 2.0 |
| Aleph-Alpha/Bienenelfe-1.1 (base) | MoE (total no disponible) | no disponible en esta ficha | Original del autor | GPU | Apache 2.0 |
| Otros exportes cuantizados de Bienenelfe-1.1 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría con métricas verificables; la única comparación documentada es frente al modelo base, cuantificada mediante KL medio (0,0397) y top-1 (92,12 %).

## Limitaciones y advertencias

- Ventana de contexto limitada a 2.176 tokens (prompt y respuesta combinados): no es adecuado para tareas que exijan contexto largo.
- Idiomas: hereda el soporte de alemán e inglés del modelo base; la evaluación de cuantización incluyó posiciones en coreano, pero no se documenta el resto de idiomas.
- Sesgos y alucinación: no se han publicado análisis de sesgos ni tasas de alucinación en la información disponible.
- La cuantización `bfloat4_b` en los expertos de 23 capas introduce degradación medible respecto al base (KL media 0,0397; top-1 92,12 %), que puede afectar a tareas sensibles a la precisión numérica.
- Dependencia de hardware concreto: el paquete está pensado para dos chips Blackhole y el stack `tensix-runner`/`tensix-kernels` v0.5.2; fuera de ese entorno requiere desempaquetado a `bf16`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0: uso comercial permitido con atribución; revisar `NOTICE` y `LICENSE` para los cambios aplicados sobre el modelo base.
- Repositorio con 0 descargas y 1 like en el momento de la ficha: conviene validar en producción el rendimiento en el hardware propio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Kernels `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Herramientas de cuantización y desempaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks: https://huggingface.co/Xylolabs/Kolibri-1.1-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Kolibri-1.1-Tenstorrent-Tensix/blob/main/LICENSE
- Avisos y cambios: https://huggingface.co/Xylolabs/Kolibri-1.1-Tenstorrent-Tensix/blob/main/NOTICE
