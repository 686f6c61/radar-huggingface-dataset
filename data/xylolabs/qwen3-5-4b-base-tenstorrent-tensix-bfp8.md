# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8 es una cuantización del modelo base Qwen/Qwen3.5-4B-Base preparada específicamente para el acelerador Tensix de Tenstorrent. El trabajo lo firma Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y convierte los pesos a formatos de bloque flotante propietarios del hardware: `bfloat4_b` y `bfloat8_b`, con cada formato en su propia carpeta (`bfp4-packed/` y `bfp8-packed/`).

El modelo subyacente Qwen3.5-4B-Base es un modelo causal multimodal (lenguaje + codificador de visión) de 4 000 millones de parámetros con arquitectura híbrida: capas Gated DeltaNet combinadas con atención dispersa y FFN, en un total de 32 capas y dimensión oculta 2560. La cuantización reduce el peso en disco a 5,476 GB (bfp4) y 7,258 GB (bfp8), frente a los 9,3 GB del repositorio completo, con una divergencia KL media frente a BF16 de 0,03398 y 0,00072 respectivamente sobre 8 188 posiciones de texto en inglés y coreano.

Su relevancia radica en que habilita la inferencia de un modelo Qwen3.5 de 4B sobre silicio Tenstorrent (Blackhole p300c) con decodificación codiciosa idéntica a Transformers en 32/32 (bfp4) y 31/32 más un empate (bfp8), alcanzando 95,10 tok/s sostenidos con 72,5 W de consumo en el formato de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet + atención dispersa + FFN (modelo base Qwen3.5-4B-Base) |
| Parametros totales | 4B (modelo base; el recuento del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` y `bfloat8_b` (carpetas `bfp4-packed/` y `bfp8-packed/`) |
| Idiomas soportados | 201 idiomas y dialectos según la model card del modelo base; el cálculo de KL se hizo sobre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (tiles `bfloat4_b`/`bfloat8_b` + tensores BF16/FP32); despliegue vía tensix-runner |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura híbrida denominada por Qwen como "Efficient Hybrid Architecture": capas Gated DeltaNet (una variante de atención lineal con estado recurrente) intercaladas con atención dispersa y FFN. El layout oculto se describe como 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention...)), con 32 capas, dimensión oculta 2560 y un vocabulario de 248 320 tokens (con padding). Es un modelo causal con codificador de visión, entrenado con fusión temprana sobre tokens multimodales. El entrenamiento incluyó pre-entrenamiento y post-entrenamiento, con RL escalado en entornos de millones de agentes según la documentación de Qwen; no se detallan el número de tokens ni la composición exacta del dataset.

La cuantización de Xylolabs aplica block floating point específico de Tensix: en `bfp4-packed/` se cuantizan atención, MLP y DeltaNet (salvo los tensores `a`/`b`) a `bfloat4_b`, mientras que los `a`/`b` de DeltaNet van a `bfloat8_b` y el resto queda en BF16/FP32. En `bfp8-packed/` se cuantizan atención, DeltaNet y MLP a `bfloat8_b`. Los tiles empaquetados se pueden desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` desde el repositorio tensix-bfp-gptq. La decodificación especulativa (MTP) está desactivada en las mediciones publicadas.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3.5-4B-Base.
- Capacidad multimodal de entrada imagen-texto: el pipeline declarado es `image-text-to-text` y el modelo base incluye codificador de visión. No obstante, la model card advierte de que la torre de visión todavía no se ejecuta en dispositivo.
- Soporte multilingüe amplio: 201 idiomas y dialectos según el modelo base.
- Tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para permitir PEFT/LoRA eficiente con la plantilla de chat oficial.
- En el formato cuantizado, la decodificación codiciosa reproduce a Transformers en 32/32 (bfp4) y 31/32 + 1 empate (bfp8) para prompts de texto.
- No se documentan en la información disponible capacidades de tool calling, agentes o modo de razonamiento específicas de esta cuantización.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent Blackhole: el caso principal es ejecutar Qwen3.5-4B en un chip p300c con `tensix-runner`, obteniendo 95,10 tok/s sostenidos en bfp4 con 72,5 W, útil para despliegues de bajo consumo energético.
- Servicio de chat de baja latencia en edge: con 70,47 tok/s en tg128 d=0 y 87,13 tok/s con contexto de 4096 tokens en bfp4, el modelo es adecuado para asistentes conversacionales en dispositivos con presupuesto térmico limitado (180 W TDP).
- Prellenado de prompts largos: el formato bfp8 alcanza 3 022,34 tok/s en pp512, lo que lo hace apropiado para cargas con prompts extensos donde prima el tiempo hasta el primer token.
- Experimentación e investigación con modelos híbridos: al ser un modelo base (no instruct), sirve para fine-tuning, aprendizaje en contexto y estudios de arquitecturas Gated DeltaNet sobre aceleradores Tensix.
- Evaluación de cuantización en producción: las métricas KL (0,03398 en bfp4 frente a 0,00072 en bfp8) permiten elegir el formato según la tolerancia a degradación, por ejemplo bfp4 para throughput y bfp8 para fidelidad.
- Integración en pipelines de CI/CD de modelos: el desempaquetado a BF16 con `tensix_bfp.packed unpack` facilita validar pesos y comparar contra la referencia Transformers antes de desplegar.
- Prototipado de aplicaciones multilingües: el soporte de 201 idiomas del modelo base permite probar casos en inglés, coreano y otros idiomas, aunque la validación publicada de la cuantización solo cubre inglés y coreano.

## Benchmarks y rendimiento

Mediciones en un chip Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación de texto trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) | KL media vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1 666,29 | 70,47 | 87,13 | 95,10 | 72,5 | 0,764 | 0,03398 |
| `bfp8-packed/` | 1 | 3 022,34 | 69,03 | 67,80 | 69,34 | 73,2 | 1,056 | 0,00072 |

Precisión por capas: las capas 0, 16 y 31 alcanzan PCC ≥ 0,999991 (bfp4) y ≥ 0,999989 (bfp8). La coincidencia de decodificación codiciosa con Transformers es de 32/32 en bfp4 y 31/32 más un empate en bfp8. La KL se calculó sobre 8 188 posiciones de texto plano en inglés y coreano. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: acelerador Tenstorrent Tensix, medido en un chip Blackhole p300c (TT-QuietBox 2), 180 W TDP.
- VRAM: no disponible; el modelo se ejecuta sobre memoria del acelerador Tensix, no sobre GPU convencional. Tamaño empaquetado: 5,476 GB (bfp4) y 7,258 GB (bfp8).
- GPU recomendadas: no aplica para esta cuantización; no se documenta ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible para esta versión cuantizada.
- Despliegue: tensix-runner (commit ce67aea o posterior) con ttnn 0.83.0; desempaquetado a BF16 mediante tensix-bfp-gptq. El modelo base sin cuantizar es compatible con Transformers, vLLM y SGLang.
- Rendimiento: ver tabla de benchmarks (hasta 95,10 tok/s sostenidos en bfp4 y 3 022,34 tok/s de prellenado en bfp8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Rendimiento / notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8 | 4B (base) | no disponible | Apache 2.0 | Tenstorrent Blackhole | 95,10 tok/s sostenidos (bfp4); KL 0,03398 |
| Qwen/Qwen3.5-4B-Base (original) | 4B | no disponible | Apache 2.0 | GPU (Transformers, vLLM, SGLang) | Referencia BF16; sin cuantizar |
| Cuantizaciones GGUF/AWQ de Qwen3.5-4B | 4B | no disponible | Apache 2.0 | GPU de consumo | No disponibles en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión no se ejecuta todavía en dispositivo; pese al pipeline `image-text-to-text`, el uso en Tensix está limitado a prompts de texto.
- La cuantización bfp4 introduce una divergencia KL de 0,03398 frente a BF16, notablemente superior a la de bfp8 (0,00072); puede degradar tareas sensibles a precisión.
- La validación de KL solo cubre inglés y coreano, aunque el modelo base declara 201 idiomas.
- El modelo base es de pre-entrenamiento, no instruct: no está pensado para interacción directa y requiere fine-tuning o plantilla de chat para uso conversacional.
- Las mediciones se hicieron con batch 1 y MTP desactivado; el throughput con lotes mayores no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente, sin afiliación ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible; son inherentes al modelo base.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- README del modelo base (referencia): https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
