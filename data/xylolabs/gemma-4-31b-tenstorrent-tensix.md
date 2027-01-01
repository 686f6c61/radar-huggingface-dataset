# Xylolabs/gemma-4-31B-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-31B-Tenstorrent-Tensix` es una conversión cuantizada en formato block-floating-point (BFP) y empaquetada en tiles de Tensix del modelo base `google/gemma-4-31B`, publicada por Xylolabs. Su propósito es ejecutar inferencia de un modelo multimodal de 31.000 millones de parámetros sobre aceleradores Tenstorrent Wormhole y Blackhole mediante el runtime `tensix-runner`, sin depender de CUDA ni de GPUs convencionales.

La relevancia reside en que demuestra una ruta de despliegue alternativa sobre NPUs de Tenstorrent: los pesos se almacenan como tiles Tensix en `bfloat8_b` y `bfloat4_b`, con dos variantes empaquetadas (`bfp8-packed/` de 37.941 GB y `bfp4-packed/` de 27.537 GB) y métricas explícitas de divergencia KL frente a BF16. El pipeline declarado es `image-text-to-text`, heredado del modelo base.

El repositorio ocupa 58,7 GB, se distribuye bajo licencia Apache 2.0 y no incluye plantilla de chat: es un modelo preentrenado cuantizado, no un checkpoint afinado para instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-31B`; pesos empaquetados en tiles Tensix) |
| Parámetros totales | 31B (según el identificador del modelo base; desglose no disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K mencionados en las notas de memoria (caché para 32K = 29,5 GB); longitud máxima oficial no disponible |
| Tipos de cuantización | block-floating-point: `bfloat8_b` y `bfloat4_b` (MLP en `bfloat4_b` en la variante BFP4; atención y MLP en `bfloat8_b` en BFP8; resto en `bf16`) |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetado a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni el proceso de entrenamiento del modelo base en la documentación proporcionada. El checkpoint distribuido es una conversión de pesos de `google/gemma-4-31B` a block-floating-point empaquetado para Tenstorrent Tensix, con relación `base_model_relation: quantized`.

La particularidad técnica de esta conversión es el empaquetado en tiles Tensix compatible con `tt-metal`, `ttnn` y la pila `tt-forge`, junto con niveles de precisión diferenciados por bloque: la variante BFP4 aplica `bfloat4_b` a las capas MLP, `bfloat8_b` a la atención y `bf16` al resto, mientras que BFP8 aplica `bfloat8_b` a atención y MLP. Las métricas de fidelidad publicadas son KL media frente a BF16 de 0,02813 (BFP4) y 0,00154 (BFP8), medidas sobre 8.184 posiciones en inglés y coreano (WikiText-2 test y Wikipedia en coreano). También se reporta paridad greedy: 32/32 con BFP8 y 31+1/32 con BFP4, con puntuaciones de coincidencia de 0,999991–0,999993.

## Capacidades

- Inferencia de texto y de imagen-texto a texto, según el pipeline declarado (`image-text-to-text`) del modelo base.
- Generación de texto autoregresiva en decodificación simple (batch 1) mediante `tensix-runner`.
- Ejecución multi-chip con paralelismo tensorial (TP2 y TP4) sobre chips Blackhole.
- Desempaquetado de pesos a BF16 para inspección o conversión mediante `python -m tensix_bfp.packed unpack`.
- Integración en el ecosistema oTensix con el nombre `gemma4:31b`.
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido (etiquetas think), audio ni agentes multi-paso en la información disponible.
- No se documenta comportamiento multilingüe más allá de las posiciones de evaluación en inglés y coreano.

## Casos de uso

- Investigación en inferencia sobre NPUs: medir latencia, throughput y consumo energético de un modelo de 31B en Wormhole y Blackhole sin GPU, usando las tablas de `pp512`, `tg128` y vatios publicadas como referencia reproducible.
- Despliegue en entornos con restricciones térmicas o de consumo: el modo BFP4 a 1 chip reporta 83,6 W y 4,585 J/token en decodificación, lo que encaja en nodos con presupuesto energético ajustado.
- Evaluación de cuantización block-floating-point: comparar la divergencia KL de BFP4 (0,02813) y BFP8 (0,00154) frente a BF16 para decidir el compromiso entre 27,537 GB y 37,941 GB de huella de pesos.
- Prototipado de pipelines multimodales imagen-texto sobre un único chip Blackhole con 4.096 tokens de contexto, escenario en el que la variante BFP4 cabe en un solo dispositivo.
- Integración en herramientas de desarrollo asistido por agentes: la model card propone un flujo de arranque guiado para agentes de programación, útil como caso de prueba de automatización de despliegues.
- Banco de pruebas de kernels Tensix: el uso de trazas (`--trace`) y del directorio `tensix-kernels` permite validar kernels propios frente a una implementación de referencia de 31B.
- Particionado multi-chip: escenarios que requieren 32K de contexto (67,5 GB en BFP8, mínimo cuatro chips; 57,1 GB en BFP4, mínimo dos chips) sirven para validar estrategias de paralelismo tensorial en NPUs.

## Benchmarks y rendimiento

Rendimiento medido en chips Blackhole `p300c` a 180 W TDP, decodificación con trazas y kernels activados (batch 1, decodificación simple, `max_seq=4224`, ruta de texto):

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Consumo (W) | Energía (J/tok) | Paridad greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 696,48 | 17,27 | 16,22 | 18,23 | 83,6 | 4,585 | 32/32 (0,999993) |
| `bfp4-packed/` | 2 (TP2) | 1.321,09 | 30,07 | 28,04 | 31,08 | 157,1 | 5,055 | 31+1/32 (0,999991) |
| `bfp4-packed/` | 4 (TP4) | 1.444,11 | 40,57 | 38,88 | 44,55 | 277,1 | 6,221 | 31+1/32 (0,999991) |
| `bfp8-packed/` | 2 (TP2) | 679,21 | 22,39 | 21,36 | 23,27 | 152,6 | 6,559 | 32/32 (0,999992) |
| `bfp8-packed/` | 4 (TP4) | 741,92 | 30,13 | 28,30 | 34,78 | 278,9 | 8,019 | 31+1/32 (0,999992) |

Fidelidad de cuantización: KL media frente a BF16 de 0,02813 (BFP4) y 0,00154 (BFP8), sobre 8.184 posiciones en inglés y coreano.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Aceleradores soportados: chips Tenstorrent Wormhole y Blackhole; las mediciones se realizaron sobre Blackhole `p300c`.
- Memoria por chip: 32 GB en Blackhole.
- Huella de memoria con contexto de 32K: 67,5 GB para `bfp8-packed/` (mínimo cuatro chips) y 57,1 GB para `bfp4-packed/` (mínimo dos chips).
- Huella con contexto de 4.096 tokens: `bfp8-packed/` ejecutó en dos chips y `bfp4-packed/` en uno.
- No es compatible con GPU NVIDIA o AMD: los pesos están empaquetados en tiles Tensix y requieren `tensix-runner`.
- Opciones de despliegue: `tensix-runner` (rama/versión v0.4.0 de `tensix-kernels`), oTensix con el nombre `gemma4:31b`, y desempaquetado previo a BF16 con `tensix_bfp.packed unpack`.
- Nota operativa: la primera ejecución compila los kernels y tarda más.
- No aplican estimaciones de VRAM ni despliegue con vLLM, llama.cpp, Ollama o TGI, al no estar soportados estos backends para este formato.

## Comparativa con modelos similares

No se dispone de información sobre checkpoints alternativos comparables (otras conversiones de `gemma-4-31B` para Tensix, otros runtimes para NPUs o versiones cuantizadas en GGUF/AWQ). La única comparación interna documentada es la de las dos variantes publicadas por el propio autor:

| Variante | Formato | Tamaño empaquetado (GB) | KL media vs BF16 | Chips mínimos (4K de contexto) | Chips mínimos (32K de contexto) | tg512 sostenido (tok/s, TP4) |
|---|---|---:|---:|---:|---:|---:|
| Xylolabs BFP4 | MLP `bfloat4_b`, atención `bfloat8_b`, resto `bf16` | 27,537 | 0,02813 | 1 | 2 | 44,55 |
| Xylolabs BFP8 | Atención y MLP `bfloat8_b`, resto `bf16` | 37,941 | 0,00154 | 2 | 4 | 34,78 |

## Limitaciones y advertencias

- Es un modelo preentrenado sin plantilla de chat: no está alineado para instrucciones ni para uso conversacional directo.
- No se documentan sesgos conocidos, pero el modelo base y la evaluación solo cubren inglés y coreano, por lo que el comportamiento en otros idiomas (incluido el castellano) no está validado.
- Riesgo de alucinación no cuantificado: no hay benchmarks de exactitud ni de tasas de alucinación publicados para esta conversión.
- La variante BFP4 introduce una divergencia KL media de 0,02813 frente a BF16, aproximadamente 18 veces mayor que la de BFP8; en tareas sensibles a la precisión debe preferirse BFP8.
- La paridad greedy de BFP4 en configuraciones multi-chip es de 31+1/32, es decir, no es idéntica al modelo de referencia en todos los casos.
- El repo ocupa 58,7 GB, pero solo se descargan las carpetas necesarias mediante `--include`; descargar todo el repositorio puede ser innecesario.
- La primera ejecución requiere compilación de kernels, con tiempos de arranque elevados.
- Dependencia de la pila de Tenstorrent (`tt-metal`, `ttnn`, `tt-forge`) y de versiones concretas de `tensix-kernels` (v0.4.0 en el ejemplo de arranque).
- La licencia Apache 2.0 cubre este repositorio, pero debe verificarse por separado la licencia y los términos de uso del modelo base `google/gemma-4-31B`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- El modelo tiene 12 descargas y 0 likes, por lo que el soporte de la comunidad y la validación externa son muy limitados.

## Enlaces

- [Hugging Face: Xylolabs/gemma-4-31B-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix)
- [Modelo base: google/gemma-4-31B](https://huggingface.co/google/gemma-4-31B)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/gemma-4-31b-tenstorrent-tensix/)
- [XylolabsInc/tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [XylolabsInc/tensix-kernels (rama v0.4.0)](https://github.com/XylolabsInc/tensix-kernels)
- [XylolabsInc/oTensix](https://github.com/XylolabsInc/oTensix)
- [XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
