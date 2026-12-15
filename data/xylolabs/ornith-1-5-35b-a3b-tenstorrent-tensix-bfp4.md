# Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4 es una cuantización de los pesos del modelo base ornith-ai/Ornith-1.5-35B-A3B realizada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (familia Wormhole/Blackhole) mediante el stack tt-metal/ttnn. Se trata de una variante solo-texto: se han omitido los pesos de visión y de MTP (multi-token prediction) y se ha desactivado el drafting del modelo original.

El modelo conserva la arquitectura MoE del base (35B parámetros totales, unos 3B activos por token, de ahí el sufijo A3B) y aplica una cuantización de bloque en punto flotante (block floating point) con dos precisiones: bfloat4_b para los expertos enrutados y bfloat8_b para atención, expertos compartidos y la cabeza LM, manteniendo el resto en bf16. Los pesos se almacenan directamente como tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`), con un tamaño de 21,242 GB y una divergencia media de KL frente a BF16 de 0,058006 sobre 8.188 posiciones de texto en inglés y coreano.

Su relevancia es acotada pero clara: permite desplegar un MoE de 35B en hardware Tenstorrent con una huella de memoria de ~21 GB, algo que no sería viable en bf16 completo. No obstante, no es un checkpoint estándar de Transformers: requiere tensix-runner (build e4361257 o posterior) o desempaquetarlo a bf16 con `tensix_bfp.packed` para usarlo con Transformers 5.23.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Ornith-1.5-35B-A3B, componentes heredados de Qwen3.5) |
| Parámetros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | ~3B (según el sufijo A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Block floating point: bfloat4_b (expertos enrutados), bfloat8_b (atención, expertos compartidos, LM head), bf16 (resto) |
| Idiomas soportados | en, ko |
| Licencia | MIT (con componentes Qwen3.5 bajo Apache 2.0, Copyright 2026 Alibaba Cloud) |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetable a bf16 safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, que hereda componentes de Qwen3.5 (bajo Apache 2.0). Esta variante de Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento de bloque en punto flotante orientada a las unidades Tensix de Tenstorrent, donde los expertos enrutados se comprimen a 4 bits (bfloat4_b) y las capas más sensibles (atención, expertos compartidos y cabeza LM) se mantienen a 8 bits (bfloat8_b).

Los pesos se empaquetan como tiles Tensix nativos, de modo que el runtime tt-metal/ttnn los carga sin conversión adicional. La fidelidad de la cuantización se documenta con una KL media de 0,058006 frente al checkpoint BF16 sobre 8.188 posiciones de texto en inglés y coreano. Se han eliminado los pesos de visión y de MTP, y el drafting está desactivado, por lo que no hay decodificación especulativa disponible en esta variante. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y coreano.
- Razonamiento y matemáticas heredados del modelo base (sin benchmarks publicados en esta ficha).
- Generación de código (capacidad del base; no verificada en esta cuantización).
- Ejecución en aceleradores Tenstorrent Tensix mediante tensix-runner y tt-metal/ttnn.
- Modo solo texto: sin visión, sin audio y sin multi-token prediction (drafting desactivado).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a en y ko según la model card.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un MoE de 35B en Wormhole o Blackhole con ~21 GB de pesos empaquetados, aprovechando la carga directa de tiles Tensix sin conversión intermedia.
- Evaluación de cuantización BFP4/BFP8: uso del checkpoint para medir el impacto de bfloat4_b en expertos enrutados frente a BF16, con la métrica KL ya documentada como referencia.
- Servicio de texto en inglés y coreano: generación de texto en entornos con NPUs Tenstorrent donde no hay GPU convencional disponible.
- Prototipado de pipelines tt-metal/ttnn: validación de tensix-runner y del formato de tiles empaquetados en flujos de desarrollo propios.
- Investigación en cuantización de MoE: comparación de estrategias de precisión mixta (4 bits en expertos, 8 bits en atención) sobre un modelo de 35B.
- Desempaquetado a bf16 para Transformers: uso de `tensix_bfp.packed` para obtener un checkpoint bf16 y ejecutarlo con Transformers 5.23.0 y PyTorch en entornos estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de calidad es la divergencia KL media frente a BF16: 0,058006 sobre 8.188 posiciones de texto en inglés y coreano.

## Requisitos de hardware

- Huella de pesos: 21,242 GB empaquetados en tiles Tensix (tamaño del repo: 21,2 GB).
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole) con tt-metal/ttnn.
- Runtime: tensix-runner build e4361257 o posterior.
- Alternativa en GPU: desempaquetar a bf16 con `tensix_bfp.packed` y ejecutar con Transformers 5.23.0 y PyTorch; la VRAM necesaria en bf16 no está documentada, pero un modelo de 35B en bf16 requiere del orden de 70 GB, por lo que no cabe en GPU de consumo.
- Opciones de despliegue: tensix-runner (nativo); Transformers 5.23.0 tras desempaquetado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4 | 35B totales / ~3B activos | no disponible | BFP4/BFP8/bf16 mixta | MIT | Tenstorrent Tensix |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales / ~3B activos | no disponible | bf16 (incluye visión y MTP) | MIT | GPU/CPU genéricas |
| Qwen3.5 (componentes heredados) | no disponible | no disponible | no disponible | Apache 2.0 | GPU genéricas |

La diferencia principal frente al base es la precisión mixta y el formato de tiles Tensix, a cambio de perder visión y drafting. Frente a los componentes Qwen3.5 heredados, la licencia y el hardware objetivo difieren; no hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Checkpoint no estándar: los pesos están en tiles Tensix empaquetados y no se cargan directamente con Transformers sin desempaquetar.
- Solo texto: sin visión, sin MTP y con drafting desactivado; no reproduce todas las capacidades del base.
- Idiomas limitados a inglés y coreano; no hay soporte declarado de castellano.
- La cuantización bfloat4_b en expertos introduce una divergencia KL media de 0,058006 frente a BF16; puede degradar tareas sensibles a precisión.
- Recuento de parámetros no verificado por Hugging Face; no inferir VRAM a partir de él.
- Licencia MIT con componentes Qwen3.5 bajo Apache 2.0 (Copyright 2026 Alibaba Cloud); revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- Proyecto comunitario independiente: no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinación no evaluado en la información disponible.
- Requiere tensix-runner e4361257 o posterior; versiones anteriores no son compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
