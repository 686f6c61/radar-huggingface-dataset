# Xylolabs/Qwen3-8B-Base-Tensix-BFP8

## Resumen

Qwen3-8B-Base-Tensix-BFP8 es una cuantización de los pesos de Qwen/Qwen3-8B-Base, publicada por Xylolabs, orientada específicamente al hardware Tenstorrent Tensix (Blackhole y Wormhole). El modelo transforma los tensores de atención y MLP del transformer original a formatos de bloque en coma flotante propietarios del acelerador (`bfloat4_b` y `bfloat8_b`), almacenados como tiles Tensix nativos, mientras que el resto de tensores permanece en BF16.

El interés de esta ficha radica en que no es un checkpoint convencional para GPU NVIDIA o AMD: es un artefacto de despliegue para aceleradores Tenstorrent, con métricas medidas en chips Blackhole `p300c` (hasta 5.598 tok/s en prefill y 117,57 tok/s en decodificación sostenida con 2 chips en el formato `bfp4-packed`). La arquitectura subyacente es Qwen3-8B-Base, un transformer causal denso de 8,2 mil millones de parámetros con contexto de 32.768 tokens y licencia Apache 2.0.

La relevancia actual está en la aparición de checkpoints cuantizados para silicios alternativos a NVIDIA, que permiten evaluar el rendimiento real de modelos abiertos sobre hardware Tensix con pérdidas de fidelidad cuantificadas (KL media de 0,04163 en BFP4 y 0,00161 en BFP8 frente a BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con GQA y qk layernorm |
| Parametros totales | 8,2B (6,95B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat4_b` (atención y MLP) y `bfloat8_b` (atención y MLP); resto de tensores en BF16; almacenamiento como tiles Tensix |
| Idiomas soportados | No disponible en la model card (el modelo base se entrenó sobre 119 idiomas según Qwen3) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |
| Capas | 36 |
| Cabezas de atención | 32 para Q y 8 para KV (GQA) |
| Tamaño del repositorio | 13,8 GB |
| Tamaño empaquetado | 6,404 GB (`bfp4-packed`), 9,877 GB (`bfp8-packed`) |
| Modelo base | Qwen/Qwen3-8B-Base |

## Arquitectura y entrenamiento

El checkpoint hereda íntegramente la arquitectura de Qwen3-8B-Base: un transformer causal denso de 36 capas, con atención de cabezas agrupadas (32 cabezas de query y 8 de clave/valor), qk layernorm y una ventana de contexto de 32.768 tokens. El modelo base se preentrenó en tres fases sobre 36 billones de tokens en 119 idiomas, con una segunda fase centrada en razonamiento, STEM y código, y una tercera de extensión de contexto hasta 32k. No se ha aplicado ajuste por instrucciones ni RLHF en este checkpoint, ya que es la variante Base.

La aportación técnica de Xylolabs es la cuantización de bloque en coma flotante (block floating point) para el formato Tensix. Los tensores de atención y MLP se convierten a `bfloat4_b` o `bfloat8_b`, formatos de bloque propietarios del acelerador que comparten exponente dentro de un bloque de valores, y se almacenan directamente como tiles Tensix para evitar conversiones en tiempo de ejecución. El resto de tensores (embeddings, layernorms, cabezas) permanece en BF16. La fidelidad de la cuantización se documenta con KL media frente a BF16 sobre 8.184 posiciones de texto en inglés y coreano: 0,04163 para BFP4 y 0,00161 para BFP8. Las capas 0, 18 y 35 alcanzan PCC ≥ 0,999956 (BFP4) y ≥ 0,999991 (BFP8), y la decodificación greedy coincide con Transformers en 32 de 32 tokens.

## Capacidades

- Generación de texto autoregresiva en modo base (sin ajuste de instrucciones), orientada a continuación de contexto y tareas de lenguaje.
- Razonamiento, matemáticas y generación de código heredados del preentrenamiento de Qwen3-8B-Base (fases 2 y 3 del entrenamiento).
- Comprensión de contexto largo hasta 32.768 tokens.
- Capacidad multilingüe heredada del modelo base (119 idiomas durante el preentrenamiento), aunque la model card no detalla el conjunto evaluado.
- No incluye modo thinking, tool calling, function calling ni capacidades de agente: al ser un checkpoint Base, esas habilidades requieren ajuste posterior.
- No dispone de visión, audio ni modalidades adicionales.
- Ejecución nativa en hardware Tenstorrent Tensix mediante `tensix-runner` y `ttnn`, con decodificación trazada y soporte de MTP desactivado en las mediciones publicadas.

## Casos de uso

- Evaluación de hardware Tenstorrent en producción: el checkpoint permite medir el rendimiento real de un modelo de 8B sobre chips Blackhole `p300c` (hasta 5.598 tok/s en prefill y 117,57 tok/s en decodificación sostenida con 2 chips en BFP4), útil para dimensionar despliegues en TT-QuietBox 2.
- Servicio de generación de texto en aceleradores Tensix: al estar empaquetado como tiles nativos, se evita la conversión en tiempo de ejecución y se reduce la latencia de arranque en despliegues con `tensix-runner`.
- Base para ajuste fino posterior (SFT/DPO): al ser un checkpoint Base con licencia Apache 2.0, sirve como punto de partida para adaptar el modelo a dominios concretos antes de cuantizar a BFP4/BFP8.
- Procesamiento de documentos largos en inglés y coreano: el contexto de 32.768 tokens y la fidelidad medida sobre posiciones en ambos idiomas lo hacen adecuado para resumen y extracción sobre textos extensos en esos idiomas.
- Investigación en cuantización de bloque: los formatos `bfloat4_b` y `bfloat8_b` con KL documentada permiten estudiar el compromiso entre tamaño (6,404 GB frente a 9,877 GB) y fidelidad frente a BF16.
- Inferencia de bajo consumo energético: las mediciones reportan 1,034 J/token en BFP4 con 1 chip y 83,9 W de potencia, relevante para despliegues con restricciones térmicas o de energía.
- Benchmarking comparativo de silicios alternativos: permite contrastar el rendimiento de Tensix frente a GPU convencionales ejecutando el mismo modelo base Qwen3-8B.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.960,52 | 75,26 | 64,97 | 81,09 | 83,9 | 1,034 |
| `bfp4-packed/` | 2 | 4.742,52 | 106,51 | 89,02 | 117,57 | 141,9 | 1,207 |
| `bfp4-packed/` | 4 | 5.598,44 | 102,73 | 89,45 | 116,89 | 226,4 | 1,937 |
| `bfp8-packed/` | 1 | 3.303,14 | 50,73 | 45,23 | 53,71 | 87,4 | 1,628 |

Fidelidad de cuantización frente a BF16 (KL media sobre 8.184 posiciones en inglés y coreano):

| Carpeta | KL media | PCC mínimo en capas 0/18/35 | Coincidencia greedy |
|---|---:|---:|---:|
| `bfp4-packed/` | 0,04163 | ≥ 0,999956 | 32/32 tokens |
| `bfp8-packed/` | 0,00161 | ≥ 0,999991 | 32/32 tokens |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; la model card remite al blog de Qwen3 para las evaluaciones del modelo base.

## Requisitos de hardware

- VRAM equivalente en Tensix: 6,404 GB empaquetados en `bfp4-packed` y 9,877 GB en `bfp8-packed`, más memoria para el resto de tensores en BF16 y buffers de ejecución.
- Hardware objetivo: chips Tenstorrent Blackhole `p300c` (TT-QuietBox 2). Las mediciones se realizaron con 1, 2 y 4 chips.
- No está diseñado para GPU NVIDIA, AMD ni Apple Silicon: los pesos están en formato de tiles Tensix y requieren `tensix-runner` o desempaquetado previo a BF16.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para ejecución directa; `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`) para convertir los tiles a BF16 y usar con `transformers`.
- Latencia y throughput: 3.960,52 tok/s de prefill (1 chip, BFP4) y 81,09 tok/s de decodificación sostenida; con 2 chips se alcanzan 117,57 tok/s en BFP4 y 53,71 tok/s en BFP8 con 1 chip.
- Consumo: 83,9 W (1 chip, BFP4), 141,9 W (2 chips) y 226,4 W (4 chips); 1,034 J/token en la configuración más eficiente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-Tensix-BFP8 | 8,2B | 32.768 | BFP4/BFP8 en tiles Tensix | Apache 2.0 | Tenstorrent Blackhole/Wormhole |
| Qwen/Qwen3-8B-Base | 8,2B | 32.768 | BF16 original | Apache 2.0 | GPU/CPU genéricos |
| Qwen/Qwen3-8B | 8,2B | 32.768 | BF16, con ajuste de instrucciones | Apache 2.0 | GPU/CPU genéricos |

La diferencia principal frente a las dos alternativas es el formato de pesos y el hardware objetivo: el checkpoint de Xylolabs no es portable a GPU sin desempaquetado, pero ofrece métricas de rendimiento y fidelidad específicas para Tensix. Frente a Qwen3-8B (ajustado por instrucciones), este checkpoint es Base y no incorpora modo thinking ni tool calling.

## Limitaciones y advertencias

- Es un modelo Base: no sigue instrucciones de forma fiable sin ajuste posterior (SFT/DPO).
- La cuantización BFP4 introduce una pérdida de fidelidad medible (KL 0,04163 frente a 0,00161 en BFP8); para tareas sensibles a la precisión conviene usar `bfp8-packed` o desempaquetar a BF16.
- Los pesos están en formato de tiles Tensix: no son cargables directamente con `transformers`, vLLM, llama.cpp ni Ollama sin conversión previa.
- Requiere `tensix-runner` (commit `ce67aea` o posterior) y `ttnn 0.83.0`; versiones anteriores pueden no ser compatibles.
- Las mediciones de rendimiento se hicieron con MTP desactivado y batch 1; el throughput con lotes mayores o MTP activo no está documentado.
- La model card no detalla los idiomas evaluados ni sesgos conocidos; la cobertura multilingüe se hereda del modelo base sin verificación específica en esta cuantización.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de cambios (`NOTICE`) debe respetarse al redistribuir.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
