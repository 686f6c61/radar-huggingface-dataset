# Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4` es una cuantización de `google/gemma-4-12B` publicada por Xylolabs, empaquetada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole) mediante el stack `tt-metal`/`ttnn`. El modelo aplica block floating point (BFP) a los bloques de atención y MLP, manteniendo el resto de capas en BF16, y almacena los pesos como *tiles* Tensix empaquetados (`tensix_pack.json`, `quant4.json`) en lugar de safetensors estándar.

El objetivo es ejecutar el modelo base de 12B parámetros en hardware Tenstorrent con un tamaño de pesos de 10,297 GB (frente a 15,746 GB de la variante BFP8), a cambio de una degradación moderada medida como KL media de 0,07334 frente a BF16. La relevancia actual radica en que es una de las pocas cuantizaciones de un modelo multimodal Gemma 4 disponibles para aceleradores no-GPU, con métricas de rendimiento publicadas sobre TT-QuietBox 2.

El modelo hereda la licencia Apache 2.0 del modelo base y se distribuye con dos carpetas (`bfp4-packed/` y `bfp8-packed/`). No se especifican en la información disponible los idiomas soportados ni el número exacto de parámetros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-12B`; cuantización block floating point sobre atención y MLP) |
| Parametros totales | no disponible (el recuento del repo no está verificado; no se debe inferir del nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona decodificación a profundidad 4096 en benchmarks, pero no se declara la ventana máxima) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) y BFP8 (`bfloat8_b`) en atención y MLP; resto en BF16; formato Tensix tile empaquetado |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tiles empaquetados (`tensix_pack.json`, `quant4.json`); no es safetensors estándar pese al tag del repo |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `google/gemma-4-12B` (si es transformer denso, MoE o híbrido), ni los datos de entrenamiento, número de tokens, composición del dataset o si hubo RLHF/DPO. Lo que sí se detalla es el proceso de cuantización: Xylolabs aplica *block floating point* (BFP) a las capas de atención y MLP, dejando el resto en BF16, y empaqueta los pesos en *tiles* Tensix para su carga directa en NPU. El pipeline de cuantización se publica en el repositorio `tensix-bfp-gptq`, que también permite desempaquetar los pesos a BF16.

La evaluación de la cuantización se realizó midiendo la divergencia KL frente a BF16 sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de KL media de 1,5 veces la referencia Q4_K_M. La variante BFP4 obtiene KL media 0,07334 y la BFP8 0,00201. No se reportan innovaciones de entrenamiento adicionales (decodificación especulativa, atención lineal, etc.) más allá del empaquetado Tensix y el soporte de MTP mencionado como "no usado" en los benchmarks.

## Capacidades

- Generación de texto en inglés y coreano (según el conjunto de evaluación KL); otros idiomas no verificados.
- El pipeline declarado es `any-to-any`, lo que sugiere capacidades multimodales heredadas del modelo base, pero la torre de visión no se ejecuta en dispositivo según la model card.
- Razonamiento y matemáticas: no se documentan evaluaciones específicas en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "thinking": no disponible.
- Ejecución en NPU Tenstorrent Tensix mediante `tensix-runner` (versión `e4361257` o superior).
- Desempaquetado a BF16 para inspección o uso fuera de dispositivo mediante `tensix-bfp-gptq`.

## Casos de uso

- Inferencia local en TT-QuietBox 2 (Blackhole): ejecutar Gemma 4 12B en una NPU Tenstorrent con 18,5 tok/s de decodificación y 2.675 tok/s de prefill (pp512), útil para prototipos de IA generativa en hardware no-GPU.
- Evaluación de cuantización BFP: usar las métricas KL publicadas (0,07334 en BFP4, 0,00201 en BFP8) para decidir el compromiso entre tamaño (10,297 GB vs 15,746 GB) y fidelidad frente a BF16.
- Investigación en aceleradores alternativos: comparar el rendimiento de Gemma 4 12B en Tensix frente a GPU (A100, H100, RTX 4090) en tareas de generación de texto de un solo turno.
- Despliegue con presupuesto energético ajustado: la variante BFP4 consume 61,3 W en decodificación, adecuada para entornos con límite térmico o de potencia.
- Generación de texto en inglés y coreano en producción interna: el modelo base cubre ambos idiomas según la evaluación KL, aunque no se garantiza calidad en otros.
- Pipeline de investigación reproducible: el repositorio `tensix-bfp-gptq` permite desempaquetar a BF16 y validar que las 32 primeras tokens greedy coinciden con `transformers`.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificación trazada, relojes de fábrica, media de 3 ejecuciones):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia decode (W) | KL media vs BF16 |
|---|---:|---:|---:|---:|---:|---:|
| BFP4 (`bfp4-packed/`) | 2.675 | 191,4 | 18,5 | 17,9 | 61,3 | 0,07334 |
| BFP8 (`bfp8-packed/`) | 2.765 | 185,2 | 16,5 | 16,0 | 65,7 | 0,00201 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica de calidad es la KL media frente a BF16 sobre 8.184 posiciones de inglés y coreano.

## Requisitos de hardware

- VRAM/RAM de dispositivo: 10,297 GB para BFP4 y 15,746 GB para BFP8 (tamaño empaquetado en disco).
- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole, TT-QuietBox 2; también se menciona Wormhole en los tags de marca).
- No cabe en GPU de consumo: el formato Tensix tile empaquetado no es directamente ejecutable en CUDA; requeriría desempaquetar a BF16 (no se indica el tamaño resultante).
- Despliegue: `tensix-runner` (`e4361257`+) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0; desempaquetado con `tensix-bfp-gptq`.
- Latencia y throughput: primer token 191,4 ms (BFP4) y 185,2 ms (BFP8) con prompt de 512 tokens; decodificación 18,5 y 16,5 tok/s respectivamente.
- Consumo: 61,3 W (BFP4) y 65,7 W (BFP8) en decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs BFP4 (`bfp4-packed/`) | no disponible (base 12B) | no disponible | KL 0,07334; 18,5 tok/s decode en Blackhole | Apache 2.0 | Hugging Face, requiere Tensix |
| Xylolabs BFP8 (`bfp8-packed/`) | no disponible (base 12B) | no disponible | KL 0,00201; 16,5 tok/s decode en Blackhole | Apache 2.0 | Hugging Face, requiere Tensix |
| `google/gemma-4-12B` (base BF16) | no disponible | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | límite KL 1,5× para validar cuantizaciones | no disponible | no disponible |

No se dispone de datos de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en dispositivo: solo se admiten prompts de texto en la versión actual.
- El formato Tensix tile empaquetado solo es cargable con `tensix-runner` (`e4361257`+) y TT-NN 0.83.0; no es un safetensors estándar pese al tag del repositorio.
- La cuantización BFP4 introduce una divergencia KL media de 0,07334 frente a BF16, superior a la de BFP8 (0,00201); puede afectar a tareas sensibles a precisión.
- La evaluación de calidad se limita a inglés y coreano; no hay verificación en otros idiomas.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad.
- El recuento de parámetros del repositorio no está verificado; no se debe inferir tamaño de pesos o VRAM a partir de él.
- Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia Apache 2.0 del modelo base se mantiene, pero los cambios de cuantización se documentan en `NOTICE`; conviene revisarlo antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Commit `tensix-runner` e4361257: https://github.com/XylolabsInc/tensix-runner/tree/70287df384a7751b91e23a0582afa75c1d3f8ce1
- Commit `tensix-runner` f46e7e1: https://github.com/XylolabsInc/tensix-runner/tree/f46e7e1c998196e3cef4bb003921c764799c7c52
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
