# Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix es una cuantización y empaquetado específico para aceleradores Tenstorrent Tensix del modelo google/gemma-4-E4B-it. Lo desarrolla Xylolabs como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc., y resuelve un problema concreto: ejecutar un modelo multimodal (pipeline any-to-any) de Google en NPUs Tensix mediante los formatos de bloque bfloat4_b y bfloat8_b que entiende el hardware.

El repositorio incluye dos carpetas de pesos empaquetados en tiles de Tensix: `bfp4-packed/` (11,775 GB) y `bfp8-packed/` (13,720 GB). Ambos usan bfloat4_b o bfloat8_b en atención y MLP, y mantienen en bf16 la cabeza de salida, embeddings y los módulos de audio y visión. El modelo base Gemma 4 E4B es una variante instruct de la familia Gemma 4 orientada a razonamiento multimodal; esta exportación no altera su arquitectura, solo el formato de los pesos.

Es relevante ahora porque permite desplegar inferencia multimodal sobre Blackhole p300c con `tensix-runner` v0.2.0 o superior, con un flujo completamente reproducible (descarga, ejecución y desempaquetado a bf16 documentados). La licencia Apache 2.0 facilita su uso comercial, aunque los detalles de parámetros, contexto e idiomas del modelo base no se explicitan en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base gemma-4-E4B-it; exportación en tiles Tensix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b (block floating point, atención y MLP) con bf16 en cabeza, embeddings, audio, visión y resto |
| Idiomas soportados | no disponible (las evaluaciones KL/top-1 cubren posiciones en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempacables a bf16 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base en los datos disponibles: no hay detalle de capas, tipo de atención, tamaño de ventana ni modalidad exacta de los codificadores de audio y visión. La exportación aporta información concreta sobre la cuantización: los módulos de atención y MLP se almacenan en bfloat4_b o bfloat8_b, es decir, formato de bloque con escala compartida por tiles (block floating point) nativo en Tensix, mientras que el resto de pesos permanece en bf16. El pipeline está declarado como any-to-any, lo que implica entrada y salida multimodales (texto, imagen y audio) en el modelo base.

El repositorio procede de la herramienta `tensix-bfp-gptq` de Xylolabs, orientada a cuantización GPTQ con formatos bfp y empaquetado en tiles Tensix. No se detallan los datos de entrenamiento del modelo base (número de tokens, composición del dataset), si hubo fases de RLHF o DPO, ni innovaciones de decodificación como decodificación especulativa. La evaluación publicada se limita a métricas de fidelidad de la cuantización frente al modelo original: KL medio y top-1 sobre 7.968 posiciones de chat en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con resultados de 0,09700/86,56% para bfp4 y 0,00169/98,12% para bfp8.

## Capacidades

- Generación de texto y razonamiento (capacidades heredadas de gemma-4-E4B-it; el pipeline declarado es any-to-any).
- Procesamiento multimodal: entrada de imagen y audio en ejecución sobre Blackhole con `tensix-runner` v0.2.0 o posterior (`--image`, `--audio`).
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible.
- Tool calling y function calling: no confirmado en la información disponible.
- Uso como agente y razonamiento multi-paso: no confirmado en la información disponible.
- Multilingüe: la evaluación cubre inglés y coreano; no hay lista oficial de idiomas.
- Salida reproducible: permite volcar el modelo a bf16 para inspección o validación con `transformers`.
- Compatible con endpoints (`endpoints_compatible`) según las etiquetas del repositorio.

## Casos de uso

- Inferencia multimodal en Blackhole p300c: ejecutar el modelo con `tensix-runner` en TT-QuietBox 2 o placas p300c, con un consumo medido de 61,6–65,8 W por chip para bfp8/bfp4 a batch 1, lo que encaja en despliegues de borde con límite térmico estricto.
- Servicio de chat con presupuesto de memoria reducido: usar `bfp4-packed/` (11,775 GB) en lugar de los pesos bf16 para ajustar a la memoria del dispositivo, aceptando una pérdida de fidelidad del 13,44% de top-1 frente al original.
- Servicio de alta fidelidad: usar `bfp8-packed/` cuando se requiere top-1 del 98,12% y KL de 0,00169, por ejemplo en respuestas sensibles a la exactitud.
- Validación de cuantización: comparar salidas de `bfp4`/`bfp8` frente al modelo en `transformers` (se reportan 32/32 coincidencias y PCC de capa mínimo ≥ 0,999973) antes de aprobar un despliegue.
- Escalado multi-chip: repartir el modelo en 2 o 4 Blackhole para aumentar el throughput de generación (de 57,03 a 76,58 tok/s en tg128 d0 con bfp4, y de 54,67 a 68,46 con bfp8 a 2 chips).
- Experimentación con formatos bfp: usar los pesos como referencia para la librería `tensix-bfp-gptq`, por ejemplo para extraer estadísticas de error por capa o desarrollar nuevas recetas de cuantización.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente al modelo base (7.968 posiciones de chat en inglés y coreano:

| Carpeta | Formato | Tamaño (GB) | KL medio | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | bfloat4_b en atención y MLP | 11,775 | 0,09700 | 86,56 |
| `bfp8-packed/` | bfloat8_b en atención y MLP | 13,720 | 0,00169 | 98,12 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación plana, `--kernels` trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.605 | 57,03 | 59,19 | 72,56 | 65,8 | 0,907 |
| `bfp4-packed/` | 2 | 2.527 | 66,64 | 65,79 | 84,38 | 104,6 | 1,240 |
| `bfp4-packed/` | 4 | 3.869 | 76,58 | 74,81 | 89,26 | 192,4 | 2,156 |
| `bfp8-packed/` | 1 | 3.089 | 54,67 | 54,12 | 61,17 | 61,6 | 1,006 |
| `bfp8-packed/` | 2 | 3.637 | 68,46 | 67,44 | 76,77 | 112,5 | 1,466 |
| `bfp8-packed/` | 4 | 2.976 | 68,21 | 67,97 | 83,13 | 196,6 | 2,364 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c verificado; TT-QuietBox 2 citado como plataforma de pruebas). Confirmar compatibilidad con Wormhole: no disponible.
- Memoria necesaria: aproximadamente 11,8 GB de pesos para `bfp4-packed/` y 13,7 GB para `bfp8-packed/`, más memoria de activaciones no cuantificada.
- Consumo medido: 65,8 W (bfp4, 1 chip) a 192,4 W (bfp4, 4 chips); 61,6 W (bfp8, 1 chip) a 196,6 W (bfp8, 4 chips).
- Eficiencia energética: 0,907 J/tok en el mejor caso (bfp4, 1 chip) y hasta 2,364 J/tok en el peor (bfp8, 4 chips).
- GPU consumer: no aplica; el paquete está empaquetado en tiles Tensix y no se indica soporte en CUDA, ROCm ni Apple Silicon.
- Opciones de despliegue: `tensix-runner` v0.2.0 o posterior (descarga con `hf download`, ejecución con subcomandos `run`) y desempacado a bf16 mediante `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq` para su uso con `transformers`.
- Throughput de referencia: 1.605 tok/s de prefilling (pp512) y 57,03 tok/s de generación (tg128 d0) con un solo chip y bfp4; 3.869 tok/s y 76,58 tok/s con cuatro chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad frente al base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix (bfp4/bfp8) | no disponible | no disponible | top-1 86,56% / 98,12% | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| google/gemma-4-E4B-it | no disponible | no disponible | referencia | no disponible en los datos | Hugging Face (base) |
| Otras cuantizaciones del mismo modelo (GGUF, AWQ, GPTQ) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No hay datos suficientes para comparar con alternativas de la misma categoría (por ejemplo, otros modelos E4B para NPUs).

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos del modelo base en la documentación disponible.
- Riesgo de alucinación: no evaluado; las métricas publicadas son de fidelidad de cuantización (KL y top-1), no de corrección factual.
- La cuantización bfp4 degrada notablemente la salida: top-1 del 86,56% y KL de 0,09700 frente al modelo original; para tareas sensibles conviene bfp8.
- Contexto e idiomas: la longitud de contexto no se declara; las pruebas cubren inglés y coreano únicamente.
- Acoplamiento al hardware: los pesos están en formato de tiles Tensix y no se pueden cargar directamente con `transformers` sin desempacarlos a bf16.
- Versión mínima de software: `tensix-runner` v0.2.0 para texto, imagen y audio; `ttnn 0.83.0` usado en las mediciones.
- Escalado no lineal: con bfp8 a 4 chips el throughput de prefill (2.976 tok/s) es inferior al de 1 chip (3.089 tok/s), y la eficiencia energética empeora al pasar de 1 a 4 chips.
- Licencia Apache 2.0 del repositorio, pero deben revisarse las condiciones del modelo base `google/gemma-4-E4B-it` antes de un uso comercial.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; los cambios respecto al modelo original figuran en `NOTICE`.
- Repositorio sin métricas sociales (0 descargas, 0 likes) y creado en noviembre de 2026; validar la estabilidad del software y del formato antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks (BENCHMARKS.md del repositorio): https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
