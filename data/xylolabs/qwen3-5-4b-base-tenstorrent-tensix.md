# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix

## Resumen

Qwen3.5-4B-Base-Tenstorrent-Tensix es una compilación de pesos cuantizados del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (arquitectura Blackhole, entre otros). El repositorio no contiene un modelo nuevo, sino dos carpetas de pesos con cuantización de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`), pensadas para el formato de tiles nativo de Tensix y consumibles mediante `tensix-runner` o el paquete `tensix-bfp-gptq`.

El modelo subyacente es un transformer causal híbrido de 4.000 millones de parámetros con 32 capas, dimensión oculta de 2560, vocabulario de 248.320 tokens y un diseño que combina Gated DeltaNet (atención lineal) con capas de atención y FFN. La model card del modelo base menciona además un codificador de visión con fusión temprana, aunque en esta compilación la torre de visión todavía no se ejecuta en el dispositivo.

La relevancia de esta ficha es doble: por un lado, documenta una ruta de despliegue de Qwen3.5-4B en hardware no-GPU (Tenstorrent) con métricas de rendimiento y energía medidas; por otro, sirve como referencia de cuantización de bloque con pérdida de fidelidad cuantificada (KL frente a BF16) para desarrolladores que evalúan modelos en silicio alternativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Gated DeltaNet (atención lineal) + atención y FFN; capas 0, 16 y 31 verificadas en dispositivo |
| Parametros totales | 4B (modelo base Qwen3.5-4B-Base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card del base no especifica; se miden decodificaciones con `d=4096`) |
| Tipos de cuantizacion | `bfloat4_b` (bloque 4 bits), `bfloat8_b` (bloque 8 bits), BF16/FP32 para tensores residuales |
| Idiomas soportados | El modelo base declara soporte para 201 idiomas y dialectos; la evaluación KL de esta compilación cubre inglés y coreano (8.188 posiciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles empaquetados (`bfp4-packed/`, `bfp8-packed/`); repo de 9,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura híbrida descrita en su model card como "Gated Delta Networks combined with sparse Mixture-of-Experts", con 32 capas, dimensión oculta de 2560, embedding de 248.320 tokens (con padding) y un layout de capas del tipo `8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention ...))`. Incluye un codificador de visión con entrenamiento de fusión temprana sobre tokens multimodales. La model card del base menciona además escalado de RL en entornos multiagente para mejorar la adaptabilidad, aunque no se detalla el número de tokens de entrenamiento ni la composición del dataset.

La compilación de Xylolabs aplica cuantización de bloque en coma flotante (`bfloat4_b` / `bfloat8_b`) sobre atención, MLP y DeltaNet, dejando los tensores restantes en BF16/FP32. En `bfp4-packed/` los parámetros `a`/`b` de DeltaNet se mantienen en `bfloat8_b` para preservar precisión. La fidelidad frente a BF16 se mide con KL sobre 8.188 posiciones de texto en inglés y coreano: 0,03398 para `bfp4-packed` y 0,00072 para `bfp8-packed`. En Blackhole `p300c` las capas 0, 16 y 31 alcanzan PCC ≥ 0,999991 (`bfp4-packed`) y ≥ 0,999989 (`bfp8-packed`), y la decodificación greedy coincide con Transformers en 32/32 y 31/32 (más un empate), respectivamente.

## Capacidades

- Generación de texto y razonamiento en inglés y coreano (evaluados); el base declara 201 idiomas.
- Capacidades multimodales (image-text-to-text) declaradas por el pipeline y por el modelo base, pero la torre de visión no se ejecuta en dispositivo en esta compilación.
- Razonamiento, código y agentes heredados del modelo base Qwen3.5 (según su model card).
- Soporte de tokens de control `<|im_start|>` y `<|im_end|>` para PEFT/LoRA con la plantilla de chat oficial.
- No se documenta tool calling ni function calling específico en esta compilación.
- No se documenta modo thinking ni decodificación especulativa activada (MTP off en las mediciones).

## Casos de uso

- Inferencia de texto en aceleradores Tenstorrent: despliegue de Qwen3.5-4B en un chip Blackhole `p300c` con 72,5 W de consumo sostenido y 95,10 tok/s en `bfp4-packed`, útil para entornos con restricciones de energía.
- Evaluación de cuantización de bloque: uso de `bfp4-packed` y `bfp8-packed` como referencia para medir el impacto de `bfloat4_b`/`bfloat8_b` en KL y PCC frente a BF16 antes de adoptar el formato en producción.
- Investigación en hardware no-GPU: comparación de latencia y throughput entre Tenstorrent y GPU mediante `tensix-runner` con prompts de texto (pp512 y tg128 a distintas distancias de contexto).
- Prototipado de modelos híbridos Gated DeltaNet: estudio del comportamiento de atención lineal frente a atención clásica en tareas de contexto largo (mediciones a `d=4096`).
- Fine-tuning y experimentos de in-context learning: el modelo base está orientado a fine-tuning y PEFT con tokens de control ya entrenados, lo que reduce el coste de adaptar el vocabulario de 248.320 tokens.
- Base para pipelines multimodales futuros: el pipeline `image-text-to-text` y el codificador de visión del base permiten planificar aplicaciones de visión-lenguaje cuando la torre de visión esté soportada en dispositivo.
- Benchmarking de energía por token: los datos de 0,764 J/tok (`bfp4-packed`) y 1,056 J/tok (`bfp8-packed`) sirven para comparar eficiencia energética en despliegues edge.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP off, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `bfp4-packed/` | 1 | 1.666,29 | 70,47 | 87,13 | 95,10 | 72,5 | 0,764 |
| `bfp8-packed/` | 1 | 3.022,34 | 69,03 | 67,80 | 69,34 | 73,2 | 1,056 |

Fidelidad de cuantización:

| Carpeta | Tamaño empaquetado (GB) | KL medio a BF16 |
| --- | ---: | ---: |
| `bfp4-packed/` | 5,476 | 0,03398 |
| `bfp8-packed/` | 7,258 | 0,00072 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 5,476 GB empaquetados para `bfp4-packed` y 7,258 GB para `bfp8-packed`; el repositorio completo ocupa 9,3 GB.
- Hardware objetivo: un chip Tenstorrent Blackhole `p300c` (TT-QuietBox 2), 180 W TDP; no se documenta ejecución en GPU.
- Compatibilidad con GPU de consumo: no disponible; los pesos están en tiles Tensix empaquetados y requieren `tensix-runner` o desempaquetado a BF16 con `tensix_bfp.packed unpack`.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) y `tensix-bfp-gptq`; el modelo base es compatible con Transformers, vLLM y SGLang, pero esta compilación cuantizada no.
- Latencia y throughput: ver tabla de benchmarks; decodificación sostenida de 95,10 tok/s (`bfp4-packed`) y 69,34 tok/s (`bfp8-packed`) con 72,5-73,2 W.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
| --- | ---: | --- | --- | --- | --- |
| Qwen3.5-4B-Base-Tenstorrent-Tensix (esta ficha) | 4B | no disponible | `bfloat4_b`, `bfloat8_b` | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | BF16 | Apache 2.0 | GPU/CPU (Transformers, vLLM, SGLang) |
| Qwen3-VL (referencia citada en la model card del base) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card del base afirma que Qwen3.5 supera a Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual, pero no se aportan cifras concretas en la información disponible.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en dispositivo: el pipeline `image-text-to-text` está declarado, pero las mediciones son solo con prompts de texto.
- La cuantización `bfloat4_b` introduce una KL media de 0,03398 frente a BF16, lo que puede degradar tareas sensibles a precisión; `bfloat8_b` reduce la KL a 0,00072.
- Los pesos están empaquetados en formato Tensix y no son cargables directamente en Transformers, vLLM ni SGLang sin desempaquetado previo a BF16.
- La evaluación de fidelidad cubre solo inglés y coreano (8.188 posiciones), aunque el base declara 201 idiomas.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del base; el uso comercial está permitido, pero conviene revisar el `NOTICE` del repositorio por los cambios introducidos en la cuantización.
- El modelo base está orientado a fine-tuning e investigación, no a interacción directa según su propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- README del base (commit referenciado): https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
