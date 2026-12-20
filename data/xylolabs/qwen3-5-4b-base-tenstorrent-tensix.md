# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix

## Resumen

Qwen3.5-4B-Base-Tenstorrent-Tensix es una cuantización de los pesos base de Qwen/Qwen3.5-4B-Base preparada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole/Wormhole). El modelo original es un modelo causal de 4 000 millones de parámetros con arquitectura híbrida de Gated Delta Networks y Mixture-of-Experts disperso, desarrollado por Alibaba Qwen, que integra visión y lenguaje mediante fusión temprana de tokens multimodales.

El aporte de esta variante no es el modelo en sí, sino el formato de pesos: los tensores de atención, MLP y DeltaNet se empaquetan en bloques de punto flotante (`bfloat4_b` y `bfloat8_b`) propios de las unidades Tensix, con el resto de tensores en BF16/FP32. Se publican dos carpetas independientes (`bfp4-packed/` de 5,476 GB y `bfp8-packed/` de 7,258 GB) con métricas de divergencia KL frente a BF16 y tablas de rendimiento en TT-QuietBox 2.

Es relevante porque permite ejecutar un modelo multimodal de 4B en hardware no-GPU con cuantización de bloques de 4 y 8 bits, ofreciendo una alternativa de despliegue en placas Tenstorrent con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Gated Delta Networks y Mixture-of-Experts disperso; fusión temprana de visión y lenguaje |
| Parametros totales | 4B (según el nombre del modelo base; desglose exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (bloques de 4 bits) y `bfloat8_b` (bloques de 8 bits) en tiles Tensix; tensores restantes en BF16/FP32 |
| Idiomas soportados | 201 idiomas y dialectos según la model card del modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados por carpetas (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura híbrida que combina Gated Delta Networks (una forma de atención lineal con estado recurrente) con capas de Mixture-of-Experts disperso, pensada para reducir latencia y coste de inferencia manteniendo el rendimiento. Según la model card upstream, el entrenamiento incluyó fusión temprana de tokens multimodales (visión y texto) con una eficiencia cercana al 100 % respecto al entrenamiento solo de texto, además de escalado de aprendizaje por refuerzo en entornos con millones de agentes y distribuciones de tareas progresivamente más complejas.

Esta variante de Xylolabs no reentrena el modelo: cuantiza los pesos a bloques de punto flotante Tensix. La carpeta `bfp4-packed/` aplica `bfloat4_b` a atención, MLP y DeltaNet (salvo los tensores `a`/`b`, que van en `bfloat8_b`), con una KL media frente a BF16 de 0,03398 sobre 8 188 posiciones de texto plano en inglés y coreano. La carpeta `bfp8-packed/` aplica `bfloat8_b` a atención, DeltaNet y MLP, con una KL media de 0,00072. En decodificación greedy, la coincidencia con Transformers es de 32/32 en TP2/TP4 y en 1 chip con `bfp4-packed`, y de 31+1/32 en 1 chip con `bfp8-packed`, con un PCC mínimo por capa de al menos 0,999962.

## Capacidades

- Generación de texto y razonamiento en el modelo base, con paridad declarada frente a Qwen3 en benchmarks de razonamiento, código, agentes y comprensión visual.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), gracias a la fusión temprana multimodal del modelo base.
- Capacidades multilingües amplias: 201 idiomas y dialectos según la model card upstream.
- Soporte de agentes y razonamiento multi-paso mediante el escalado de RL del modelo base.
- Tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para permitir PEFT/LoRA eficiente con la plantilla de chat oficial.
- Ejecución optimizada en hardware Tenstorrent mediante `tensix-runner`, con decodificación de texto trazada y soporte de tensor paralelo TP2/TP4 sobre `FABRIC_1D_RING`.
- No se documenta en esta ficha soporte explícito de tool calling, modo thinking ni audio; no disponible.

## Casos de uso

- Despliegue en placas Tenstorrent Blackhole: usar `tensix-runner` para servir el modelo en TT-QuietBox 2 con 1, 2 o 4 chips, aprovechando el formato `bfp4-packed` para reducir huella a 5,476 GB y obtener hasta 159,89 tok/s en tg128 con 4 chips.
- Evaluación de cuantización de bloques: comparar `bfp4-packed` y `bfp8-packed` frente a BF16 usando las métricas KL publicadas (0,03398 y 0,00072) para decidir el compromiso precisión/rendimiento en una aplicación concreta.
- Investigación en hardware no-GPU: ejecutar un modelo multimodal de 4B en aceleradores Tensix para estudiar el rendimiento de la arquitectura híbrida DeltaNet + MoE fuera de GPUs convencionales.
- Fine-tuning posterior: partir de los pesos desempaquetados a BF16 con `tensix_bfp.packed unpack` y aplicar LoRA con la plantilla de chat oficial, aprovechando los tokens de control ya entrenados.
- Prototipado de asistentes multimodales: emplear el pipeline `image-text-to-text` para tareas de descripción de imágenes y preguntas visuales en entornos de desarrollo con hardware Tenstorrent.
- Benchmarking de infraestructura: usar las tablas de pp512, tg128, d4096 y J/tok publicadas para validar configuraciones de 1, 2 y 4 chips antes de escalar un despliegue.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación de texto trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1 666,29 | 70,47 | 87,13 | 95,10 | 72,5 | 0,764 |
| `bfp4-packed/` | 2 | 3 908,79 | 116,80 | 115,53 | 127,38 | 117,2 | 0,920 |
| `bfp4-packed/` | 4 | 5 439,18 | 159,89 | 155,81 | 177,85 | 212,4 | 1,194 |
| `bfp8-packed/` | 1 | 3 022,34 | 69,03 | 67,80 | 69,34 | 73,2 | 1,056 |
| `bfp8-packed/` | 2 | 4 787,49 | 100,29 | 98,40 | 109,26 | 128,1 | 1,173 |
| `bfp8-packed/` | 4 | 4 614,22 | 139,96 | 135,85 | 153,21 | 227,9 | 1,488 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole `p300c`, TT-QuietBox 2); no está pensado para GPU convencional en este formato.
- Tamaño en disco: 5,476 GB para `bfp4-packed/` y 7,258 GB para `bfp8-packed/` (empaquetados); el repositorio completo ocupa 9,3 GB.
- VRAM equivalente: no disponible; el modelo se ejecuta sobre memoria de los chips Tensix, no sobre VRAM de GPU.
- Configuraciones probadas: 1, 2 y 4 chips con tensor paralelo TP2/TP4 sobre `FABRIC_1D_RING`.
- Consumo: entre 72,5 W (1 chip, `bfp4-packed`) y 227,9 W (4 chips, `bfp8-packed`), con 0,764 a 1,488 J/tok.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; `tensix_bfp.packed unpack` para convertir a BF16 y usar con Hugging Face Transformers, vLLM o SGLang.
- Latencia y throughput: ver tabla de benchmarks; el mejor throughput de generación es 159,89 tok/s (tg128, 4 chips, `bfp4-packed`) y el mejor prefill es 5 439,18 tok/s (pp512, 4 chips, `bfp4-packed`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base-Tenstorrent-Tensix (`bfp4-packed`) | 4B | no disponible | safetensors empaquetados `bfloat4_b` | Apache 2.0 | Tenstorrent Tensix |
| Qwen3.5-4B-Base-Tenstorrent-Tensix (`bfp8-packed`) | 4B | no disponible | safetensors empaquetados `bfloat8_b` | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | safetensors BF16 | Apache 2.0 | GPU (Transformers, vLLM, SGLang) |
| Otras cuantizaciones de Qwen3.5-4B-Base | 4B | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento de calidad para comparar frente a alternativas de la misma categoría; la comparación se limita a formato, licencia y plataforma de ejecución.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no ajustado para interacción directa: la model card upstream indica que su uso previsto es fine-tuning, aprendizaje en contexto e investigación.
- La cuantización `bfloat4_b` introduce una divergencia KL media de 0,03398 frente a BF16, muy superior a la de `bfloat8_b` (0,00072); en 1 chip con `bfp8-packed` la coincidencia greedy es 31+1/32, no perfecta.
- Los pesos están empaquetados en tiles Tensix: no se pueden cargar directamente en Transformers, vLLM o SGLang sin desempaquetar a BF16 con `tensix_bfp.packed unpack`.
- Dependencia de versiones concretas: `tensix-runner` en commit `ce67aea` o posterior y `ttnn 0.83.0` para los resultados publicados.
- La lista concreta de idiomas soportados no está disponible en esta ficha, aunque el modelo base declara 201 idiomas y dialectos.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, por lo que no se puede verificar el rendimiento del modelo cuantizado en tareas downstream.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible; aplican los riesgos habituales de un modelo base de 4B.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
