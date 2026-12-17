# Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8

## Resumen

Qwen3.5-4B-Base-Tensix-BFP8 es una cuantización comunitaria del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs y orientada específicamente a aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo original es un causal language model multimodal de 4.000 millones de parámetros con codificador de visión, desarrollado por Alibaba Qwen, que combina una arquitectura híbrida de Gated Delta Networks con atención gated y una capa de mezcla de expertos dispersa. Esta variante reempaqueta los pesos en formatos de bloque flotante nativos de Tensix (`bfloat4_b` y `bfloat8_b`) para ejecutarse con el stack `tt-metal`/`ttnn` a través de `tensix-runner`.

El interés de esta ficha no reside en el modelo base, sino en la cuantización: reduce el peso empaquetado de 9,3 GB del repositorio a 5,476 GB (bfp4) o 7,258 GB (bfp8), con una divergencia KL media frente a BF16 de 0,03398 y 0,00072 respectivamente sobre 8.188 posiciones de texto en inglés y coreano. Es relevante ahora porque permite desplegar un modelo de 4B con capacidades multimodales en hardware Tenstorrent de bajo consumo (180 W TDP), algo poco habitual en el ecosistema abierto.

Hay que subrayar que se trata de un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc., y que la torre de visión todavía no se ejecuta en dispositivo: solo se validan las rutas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal language model con codificador de visión; híbrida de Gated DeltaNet (DeltaNet con compuerta) y atención gated, con FFN y mezcla de expertos dispersa |
| Parametros totales | 4B (según model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point nativo de Tensix); tensores restantes en BF16/FP32 |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`) |

Datos adicionales del modelo base: dimensión oculta 2.560, 32 capas, vocabulario de 248.320 tokens (con padding), layout oculto 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)).

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que alterna bloques de Gated DeltaNet con bloques de atención gated en una proporción 3:1 dentro de cada grupo de 4 capas, seguidos de FFN. La model card del modelo base menciona además una mezcla de expertos dispersa como parte del diseño eficiente, aunque no se detalla el número de expertos ni su configuración. El entrenamiento incluye preentrenamiento con fusión temprana de tokens multimodales (visión y texto) y una etapa de post-entrenamiento con refuerzo escalado a entornos de millones de agentes.

La cuantización de Xylolabs aplica block floating point con cuantización GPTQ (el repositorio de herramientas se llama `tensix-bfp-gptq`) sobre los tensores de atención, MLP y DeltaNet. En la variante `bfp4-packed`, los tensores `a` y `b` de DeltaNet se mantienen en `bfloat8_b` para preservar precisión, mientras que el resto de tensores quedan en BF16/FP32. En `bfp8-packed` todos los bloques de atención, DeltaNet y MLP pasan a `bfloat8_b`. La validación en dispositivo reporta PCC por capa de al menos 0,999991 (bfp4) y 0,999989 (bfp8) en las capas 0, 16 y 31, y coincidencia de decodificación greedy con Transformers en 32/32 y 31/32 casos respectivamente.

## Capacidades

- Generación de texto y razonamiento en el modelo base; la variante cuantizada conserva la ruta de texto.
- Procesamiento de imagen y texto según el pipeline declarado (`image-text-to-text`), aunque la torre de visión no está portada todavía al dispositivo Tenstorrent.
- Razonamiento multi-paso y soporte de agentes, según las capacidades declaradas del modelo base Qwen3.5.
- Generación de código y matemáticas, heredadas del modelo base.
- Capacidades multilingües amplias en el modelo base (201 idiomas y dialectos); la validación de la cuantización se hizo sobre inglés y coreano.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en esta variante.

## Casos de uso

- Inferencia de texto en aceleradores Tenstorrent Blackhole o Wormhole: el caso principal, con `tensix-runner` sobre `bfp4-packed` o `bfp8-packed`. El bfp4 ofrece mayor ahorro de memoria (5,476 GB) y decodificación sostenida de 95,10 tok/s; el bfp8 prioriza fidelidad numérica (KL 0,00072) con 69,34 tok/s.
- Servicio de chat o generación de texto de bajo consumo energético: con 72,5-73,2 W medidos en un chip p300c y 0,764-1,056 J/token, es adecuado para despliegues con restricciones térmicas o de consumo.
- Investigación en cuantización de bloques flotantes: los ficheros `BENCHMARKS.md` y las métricas KL por capa permiten estudiar el impacto de `bfloat4_b` frente a `bfloat8_b` en arquitecturas híbridas DeltaNet.
- Punto de partida para fine-tuning LoRA: el modelo base declara tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para PEFT eficiente con la plantilla de chat oficial; los pesos pueden desempaquetarse a BF16 con `tensix_bfp.packed unpack` para trabajar en Transformers.
- Evaluación de portabilidad de modelos multimodales a hardware no NVIDIA: útil para equipos que quieran medir el coste de portar un modelo Qwen3.5 a Tensix antes de comprometerse con la torre de visión.
- Benchmarking de precisión numérica en producción: la coincidencia greedy 32/32 en bfp4 permite usar esta variante como referencia de que la cuantización a 4 bits de bloque no degrada la salida determinista en prompts de prueba.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole `p300c` (180 W TDP, relojes de stock, batch 1, decodificación de texto trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.666,29 | 70,47 | 87,13 | 95,10 | 72,5 | 0,764 |
| `bfp8-packed/` | 1 | 3.022,34 | 69,03 | 67,80 | 69,34 | 73,2 | 1,056 |

Fidelidad numérica frente a BF16:

| Carpeta | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 5,476 | 0,03398 |
| `bfp8-packed/` | 7,258 | 0,00072 |

La KL se calcula sobre 8.188 posiciones de texto plano en inglés y coreano. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM en dispositivo: 5,476 GB para `bfp4-packed` y 7,258 GB para `bfp8-packed` (tamaño empaquetado de pesos).
- Hardware objetivo: chips Tenstorrent Tensix, validado en Blackhole `p300c` (TT-QuietBox 2); los tags mencionan también Wormhole y `tt-forge`, pero no hay mediciones publicadas para Wormhole.
- No es un modelo para GPU consumer NVIDIA en su formato actual: los pesos están empaquetados en tiles `bfloat4_b`/`bfloat8_b` y requieren el stack `tt-metal`/`ttnn`. Para ejecutarlo en GPU sería necesario desempaquetar a BF16.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para ejecución en dispositivo; `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq` para convertir a BF16 y usar con Transformers, vLLM o SGLang.
- Latencia y throughput: ver tabla de benchmarks (95,10 tok/s sostenidos en bfp4, 69,34 tok/s en bfp8, con 72,5-73,2 W).
- Consumo: 180 W TDP de chip; 0,764 J/token (bfp4) y 1,056 J/token (bfp8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8 | 4B | no disponible | safetensors bfp4/bfp8 empaquetado | Apache 2.0 | Hugging Face, 110 descargas |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face, modelo oficial |
| Otras cuantizaciones de Qwen3.5-4B (GGUF, AWQ, GPTQ) | 4B | no disponible | GGUF, safetensors | Apache 2.0 (heredada) | no disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. La diferencia clave frente al modelo base es el formato de bloque flotante para Tensix y la reducción de tamaño (5,476 GB frente a los 9,3 GB del repositorio completo), a cambio de una divergencia KL medible y de la pérdida temporal de la ruta de visión en dispositivo.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en dispositivo todavía; solo se validan prompts de texto. El pipeline declarado es `image-text-to-text`, pero la capacidad multimodal no está operativa en Tensix.
- La cuantización introduce divergencia numérica: KL media de 0,03398 en bfp4 frente a 0,00072 en bfp8. Para tareas sensibles a precisión conviene usar `bfp8-packed` o desempaquetar a BF16.
- La validación de la cuantización se limita a inglés y coreano (8.188 posiciones); no hay evaluación en castellano ni en el resto de los 201 idiomas del modelo base.
- El modelo base es de preentrenamiento ("pre-trained only"), pensado para fine-tuning, in-context learning e investigación, no para interacción directa sin ajuste.
- Riesgo de alucinación inherente a un modelo de 4B; no hay benchmarks publicados que permitan cuantificarlo.
- Licencia Apache 2.0 heredada del modelo base; el repositorio incluye `LICENSE` y `NOTICE` con los cambios. No hay restricciones comerciales adicionales declaradas.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Dependencia de versiones concretas del stack (`ttnn 0.83.0`, `tensix-runner ce67aea`, kernels en `02d7470`); versiones distintas pueden no reproducir los resultados.
- El recuento de parámetros de Hugging Face está sin verificar; no debe inferirse VRAM a partir de él.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido en esta variante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- README del modelo base (commit referenciado): https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Herramienta de ejecución tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
