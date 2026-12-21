# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4 es una cuantización empaquetada en formatos de bloque flotante (`bfloat4_b` y `bfloat8_b`) del modelo base multimodal Qwen/Qwen3.5-9B-Base, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack `tt-metal`/`ttnn`. El paquete no contiene pesos nuevos: redistribuye el mismo modelo base en dos variantes (`bfp4-packed/` y `bfp8-packed/`) optimizadas para el formato nativo de bloque flotante de Tensix, con una degradación medida en KL de 0,02453 y 0,00064 respectivamente sobre 8.188 posiciones de texto en inglés y coreano.

El modelo subyacente, Qwen3.5-9B-Base, es un modelo causal con codificador de visión de aproximadamente 9.000 millones de parámetros, con arquitectura híbrida de Gated Delta Networks (atención lineal) combinada con mezcla dispersa de expertos (MoE), entrenado con fusión temprana de tokens multimodales y cobertura de 201 idiomas y dialectos. Su relevancia actual radica en que permite desplegar un modelo multimodal en hardware no GPU (Tenstorrent Blackhole) con velocidades de decodificación de entre 56 y 131 tokens por segundo según el número de chips, lo que abre una alternativa de inferencia de bajo consumo (70-251 W) frente a GPUs convencionales.

La ficha describe la variante cuantizada para Tensix, pero incluye las especificaciones del modelo base cuando son necesarias para entender capacidades y casos de uso. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Gated Delta Networks (atención lineal) y mezcla dispersa de expertos (MoE), más codificador de visión |
| Parametros totales | 9B (según model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en formato de bloque flotante Tensix, empaquetados; resto de capas en BF16/FP32 |
| Idiomas soportados | 201 idiomas y dialectos (según model card del modelo base); idiomas concretos del paquete no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`, `bfp8-packed/`), desempaquetables a BF16 con `tensix_bfp.packed unpack` |
| Tamano del repo | 16.7 GB |
| Tamano empaquetado | 9.377 GB (`bfp4-packed/`), 12.833 GB (`bfp8-packed/`) |
| Pipeline | image-text-to-text |
| Biblioteca | transformers (metadatos); ejecución real vía `tensix-runner` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura híbrida que combina Gated Delta Networks (una forma de atención lineal con estado recurrente) con capas de mezcla dispersa de expertos, lo que reduce el coste computacional por token frente a un transformer denso equivalente. Incorpora además un codificador de visión y fue entrenado con fusión temprana de tokens multimodales, lo que permite paridad con la generación Qwen3 anterior en tareas de razonamiento, código y agentes, y supera a los modelos Qwen3-VL en comprensión visual. El entrenamiento incluyó preentrenamiento y postentrenamiento con escalado de aprendizaje por refuerzo en entornos multiagente; no se detallan el número de tokens de entrenamiento ni la composición exacta del dataset.

La variante publicada por Xylolabs no reentrena el modelo: aplica una cuantización de bloque flotante específica de Tensix. En `bfp4-packed/` se cuantizan a `bfloat4_b` las capas de atención, MLP y DeltaNet (excepto los parámetros `a`/`b` de DeltaNet, que van en `bfloat8_b`), dejando el resto en BF16/FP32; en `bfp8-packed/` se cuantizan a `bfloat8_b` atención, DeltaNet y MLP. La pérdida de fidelidad medida es de 0,02453 KL para BFP4 y 0,00064 KL para BFP8 sobre 8.188 posiciones de texto en inglés y coreano, con coincidencia de decodificación greedy con Transformers en 32 de 32 tokens y PCC ≥ 0,999993 en las capas 0, 16 y 31.

## Capacidades

- Generación de texto causal y razonamiento multietapa, heredados de Qwen3.5-9B-Base.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text); la ejecución con `--image` está soportada en Blackhole con `tensix-runner` `75a66da` o superior.
- Generación de código, matemáticas y tareas de agentes según las capacidades declaradas del modelo base.
- Cobertura lingüística amplia: 201 idiomas y dialectos según la model card del modelo base.
- Soporte de LoRA/PEFT sobre el modelo base gracias a los tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados con la plantilla de chat oficial; no se indica soporte de tool calling específico en esta ficha.
- Decodificación especulativa: no disponible (MTP desactivado en los benchmarks publicados).
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: despliegue de un modelo de 9B con entrada de imagen y texto sobre Blackhole p300c (TT-QuietBox 2), aprovechando el formato nativo `bfloat4_b`/`bfloat8_b` y el stack `tt-metal`/`ttnn` para evitar GPU convencionales.
- Servicio de generación de texto de bajo consumo: con 1 chip Blackhole y `bfp4-packed/` se obtienen 56,03 tokens/s en decodificación (tg128) con 70,6 W, adecuado para entornos con restricciones térmicas o de energía.
- Escalado horizontal en clúster Tensix: con 4 chips se alcanza 5.064,60 tokens/s de prefill (pp512) y 120,18 tokens/s de decodificación, útil para servir lotes pequeños en producción con latencia controlada.
- Investigación en cuantización de bloque flotante: el paquete sirve como referencia reproducible para comparar BFP4 frente a BFP8 en términos de KL (0,02453 vs 0,00064) y de rendimiento (J/token de 1,108 a 2,326).
- Fine-tuning y experimentos de aprendizaje en contexto: el modelo base está pensado para fine-tuning y LoRA/PEFT, de modo que el paquete cuantizado puede usarse para validar la calidad tras cuantización antes de desplegar adaptadores.
- Evaluación de pipelines multimodales en entornos de desarrollo: integración con `tensix-runner` para probar entradas de imagen y texto en local sin depender de GPUs NVIDIA.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación de texto trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.772,18 | 56,03 | 56,25 | 63,78 | 70,6 | 1,108 |
| `bfp4-packed/` | 2 | 4.510,68 | 87,98 | 86,00 | 94,57 | 134,4 | 1,421 |
| `bfp4-packed/` | 4 | 5.064,60 | 120,18 | 117,64 | 131,32 | 234,9 | 1,789 |
| `bfp8-packed/` | 1 | 1.602,25 | 40,95 | 42,34 | 45,62 | 74,0 | 1,622 |
| `bfp8-packed/` | 2 | 3.036,41 | 66,31 | 61,09 | 72,48 | 142,7 | 1,969 |
| `bfp8-packed/` | 4 | 4.458,74 | 95,14 | 99,72 | 107,84 | 250,8 | 2,326 |

Fidelidad de la cuantización:

| Carpeta | Tamano empaquetado (GB) | KL medio | Posiciones evaluadas |
|---|---:|---:|---:|
| `bfp4-packed/` | 9,377 | 0,02453 | 8.188 (inglés y coreano) |
| `bfp8-packed/` | 12,833 | 0,00064 | 8.188 (inglés y coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2). No está pensado para GPU convencionales en su formato empaquetado.
- VRAM o memoria de dispositivo: no disponible; el despliegue se realiza sobre memoria de chip Tensix. El tamaño empaquetado es de 9,377 GB (BFP4) y 12,833 GB (BFP8), y el repo completo ocupa 16,7 GB.
- Configuraciones validadas: 1, 2 y 4 chips Blackhole; con 1 chip se alcanzan 56,03 tok/s (BFP4) y 40,95 tok/s (BFP8) en tg128.
- Consumo: 70,6 W (1 chip, BFP4) hasta 250,8 W (4 chips, BFP8).
- Despliegue: `tensix-runner` (versión ≥ `ce67aea`), con `ttnn 0.83.0`; desempaquetado a BF16 mediante `tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para esta variante empaquetada; el modelo base sí es compatible con Transformers, vLLM y SGLang en su formato original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4 (este) | 9B | no disponible | BFP4/BFP8 empaquetado, Tensix Blackhole | Apache 2.0 | 56,03 tok/s tg128 con 1 chip; KL 0,02453 |
| Qwen/Qwen3.5-9B-Base (original) | 9B | no disponible | BF16, Transformers/vLLM/SGLang | Apache 2.0 | Referencia de fidelidad; sin datos de tok/s en la información disponible |
| Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP8 (misma familia) | 9B | no disponible | BFP8 empaquetado, Tensix Blackhole | Apache 2.0 | 40,95 tok/s tg128 con 1 chip; KL 0,00064 |

No se dispone de datos de otros modelos comparables de 9B en hardware Tensix en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización: la variante BFP4 introduce una pérdida de fidelidad medible (KL 0,02453 frente a 0,00064 en BFP8); para tareas sensibles a la precisión conviene usar `bfp8-packed/`.
- Dependencia de hardware específico: requiere aceleradores Tenstorrent Tensix y el stack `tensix-runner`/`ttnn`; no es ejecutable directamente en GPU con el formato empaquetado.
- El modelo base es de preentrenamiento, no ajustado para interacción directa; su uso previsto es fine-tuning, aprendizaje en contexto e investigación, por lo que puede requerir ajuste antes de producción.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; deben evaluarse antes de desplegar en aplicaciones críticas.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones o documentos largos sin consultar la model card del modelo base.
- Idiomas: se declaran 201 idiomas y dialectos en el modelo base, pero la evaluación de fidelidad de la cuantización solo cubre inglés y coreano (8.188 posiciones).
- Licencia Apache 2.0: permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- MTP desactivado en los benchmarks publicados; el rendimiento con decodificación especulativa no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
