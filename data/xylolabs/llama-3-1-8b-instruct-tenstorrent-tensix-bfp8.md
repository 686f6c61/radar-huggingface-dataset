# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8 es una exportación cuantizada en bloque de punto flotante (block-floating-point, BFP) del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y empaquetada específicamente para las NPU Tensix de Tenstorrent (Blackhole y Wormhole). El objetivo es ejecutar un modelo de 8.000 millones de parámetros en hardware de inferencia de Tenstorrent con formatos propietarios de baja precisión (`bfloat8_b` y `bfloat4_b`) mediante el runtime `tensix-runner`.

El repositorio ofrece dos variantes empaquetadas en formato "tile-packed": una BFP8 (atención y MLP en `bfloat8_b`, resto en `bf16`, 9,535 GB) y una BFP4 (MLP gate/up en `bfloat4_b`, resto en `bfloat8_b`/`bf16`, 7,163 GB). La variante BFP8 presenta una divergencia media KL de 0,00085 frente al modelo original, mientras que la BFP4 sube a 0,02282, ambas medidas sobre 16.056 posiciones de inglés y coreano. Es relevante porque permite desplegar Llama 3.1 8B Instruct en aceleradores de Tenstorrent con hasta 4 chips en tensor-parallel, alcanzando 114,31 tokens/s en decodificación con BFP4 y TP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1 8B Instruct) |
| Parametros totales | 8.000 millones (modelo base; recuento no verificado en esta exportación) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B soporta 128K, pero no se declara en esta ficha) |
| Tipos de cuantizacion | Block-floating-point: `bfloat8_b`, `bfloat4_b`, `bf16`; empaquetado en tiles |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License + Acceptable Use Policy) |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; requieren `tensix-runner` v0.2.0 o superior |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct de Meta: un transformer decoder-only denso con atención por grupos (GQA) y normalización RMSNorm. Xylolabs no reentrena el modelo; aplica cuantización post-entrenamiento en formato block-floating-point y empaqueta los tensores en tiles compatibles con el stack `tt-metal`/`ttnn`/`tt-forge` de Tenstorrent. El proceso de cuantización está implementado en el repositorio `tensix-bfp-gptq`, que también incluye una utilidad para desempaquetar los pesos a `bf16` y cargarlos en Transformers.

Los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO) no se detallan en la información proporcionada; corresponden al modelo base de Meta. La innovación técnica destacable de esta exportación es el uso de block-floating-point con bloques de precisión mixta: la variante BFP4 reduce las capas MLP gate/up a `bfloat4_b` manteniendo atención, MLP down y LM head en `bfloat8_b`, lo que reduce el tamaño a 7,163 GB con una pérdida de calidad medida (KL media de 0,02282). La variante BFP8 mantiene atención y MLP en `bfloat8_b` con el resto en `bf16`, con KL media de 0,00085.

## Capacidades

- Generación de texto en ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Razonamiento, matemáticas y generación de código heredados del modelo base Llama 3.1 8B Instruct.
- Soporte de etiquetas think (modo de razonamiento) según el modelo base, no verificado en esta exportación.
- Capacidad de instrucciones conversacionales multi-turno.
- Soporte de tool calling / function calling del modelo base (no verificado específicamente en esta exportación).
- Ejecución en NPU Tensix de Tenstorrent mediante `tensix-runner`, con tensor-parallel hasta 4 chips.
- No incluye visión, audio ni capacidades multimodales.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un asistente de chat de 8B en Blackhole p300c o TT-QuietBox 2, aprovechando el formato BFP para reducir huella de memoria y consumo (91,2 W en 1 chip con BFP4).
- Servicio de generación de texto con baja latencia en el borde: con BFP4 y 1 chip se obtienen 60,67 tokens/s en decodificación, adecuado para asistentes interactivos en entornos con restricciones energéticas.
- Escalado horizontal con tensor-parallel: en configuraciones TP4 se alcanzan 114,31 tokens/s con BFP4, útil para servir múltiples usuarios concurrentes en un nodo de 4 chips.
- Evaluación de cuantización: comparar la degradación de calidad (KL media) entre BFP8 y BFP4 para decidir el equilibrio precisión/rendimiento en producción.
- Investigación en formatos block-floating-point: el repositorio `tensix-bfp-gptq` permite reproducir el pipeline de cuantización y empaquetado sobre otros modelos Llama.
- Prototipado de pipelines de Transformers: desempaquetando los pesos a `bf16` con `python -m tensix_bfp.packed unpack` se puede validar el comportamiento del modelo en GPU/CPU antes de portarlo a Tensix.
- Aplicaciones multilingües en los ocho idiomas soportados, como atención al cliente o resumen de documentos en español, alemán, francés, italiano, portugués, hindi y tailandés.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.689 | 60,67 | 57,86 | 91,2 | 1,325 |
| `bfp4-packed/` | 2 (TP2) | 3.630 | 83,80 | 80,26 | 148,3 | 1,420 |
| `bfp4-packed/` | 4 (TP4) | 8.335 | 114,31 | 102,41 | 245,8 | 2,019 |
| `bfp8-packed/` | 1 | 3.153 | 49,35 | 49,31 | 88,7 | 1,568 |
| `bfp8-packed/` | 2 (TP2) | 3.848 | 77,30 | 66,96 | 150,6 | 1,710 |
| `bfp8-packed/` | 4 (TP4) | 7.035 | 104,48 | 94,34 | 246,9 | 2,242 |

Calidad de cuantización:

| Carpeta | Precisión | Tamaño (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | MLP gate/up `bfloat4_b`; atención, MLP down y LM head `bfloat8_b`; resto `bf16` | 7,163 | 0,02282 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,535 | 0,00085 |

La KL se mide sobre 16.056 posiciones de inglés y coreano (WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c y TT-QuietBox 2 citados en los benchmarks; Wormhole aparece en las etiquetas y avisos de marca).
- VRAM/tamaño en dispositivo: 7,163 GB para `bfp4-packed/` y 9,535 GB para `bfp8-packed/`; el repositorio completo ocupa 15,6 GB.
- No cabe en GPU consumer estándar en su formato empaquetado; requiere `tensix-runner` v0.2.0 o superior. Para ejecutarlo en GPU/CPU es necesario desempaquetar a `bf16`.
- Configuraciones validadas: 1, 2 (TP2) y 4 chips (TP4).
- Despliegue: `tensix-runner run <carpeta> "<prompt>"`; descarga con `hf download ... --include "bfp4-packed/*"`. Para Transformers, desempaquetar con `python -m tensix_bfp.packed unpack`.
- Consumo medido: 91,2 W (1 chip, BFP4) hasta 246,9 W (4 chips, BFP8); eficiencia de 1,325 a 2,242 J/tok.
- Throughput: 60,67–114,31 tokens/s en decodificación según variante y número de chips; prefill pp512 de 3.153 a 8.335 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8 | 8B (cuantizado BFP4/BFP8) | no disponible | llama3.1 | Hugging Face, requiere `tensix-runner` | Optimizado para NPU Tenstorrent |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (según model card original) | llama3.1 | Hugging Face, Transformers/vLLM | Modelo base en bf16/fp16 |
| Otras cuantizaciones de Llama 3.1 8B (p. ej. GGUF Q4/Q8) | 8B | 128K | llama3.1 | Hugging Face, llama.cpp/Ollama | Formatos enteros para CPU/GPU; no compatibles con Tensix |

No se dispone de comparativas de rendimiento con otras cuantizaciones en la información proporcionada.

## Limitaciones y advertencias

- Los pesos están empaquetados en tiles y solo son ejecutables con `tensix-runner` v0.2.0 o superior; no se cargan directamente en Transformers sin desempaquetar a `bf16`.
- La variante `bfp4-packed/` introduce una divergencia apreciable (KL media 0,02282 frente a 0,00085 de BFP8); puede degradar tareas sensibles a precisión como matemáticas o código.
- La evaluación de calidad KL se limita a inglés y coreano; no hay datos de degradación en los demás idiomas soportados.
- Riesgo de alucinación inherente al modelo base Llama 3.1 8B Instruct; no se ha realizado evaluación específica tras la cuantización.
- Licencia Llama 3.1 Community License: restricciones de uso comercial y política de uso aceptable (`USE_POLICY.md`); es necesario cumplir ambos documentos.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El recuento de parámetros no está verificado en esta exportación; no se debe inferir el tamaño desde el recuento.
- No se declara la longitud de contexto efectiva en esta ficha; debe consultarse la model card del modelo base antes de usarlo en producción con contextos largos.
- Los benchmarks se han medido con batch 1 y decodificación simple; el rendimiento con lotes mayores o cargas concurrentes no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: ./BENCHMARKS.md (en el repositorio de Hugging Face)
