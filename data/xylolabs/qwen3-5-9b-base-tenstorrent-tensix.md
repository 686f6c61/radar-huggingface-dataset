# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix

## Resumen

Qwen3.5-9B-Base-Tenstorrent-Tensix es una versión cuantizada del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs, que adapta los pesos al formato de bloques de punto flotante (block-floating-point) usado por los aceleradores Tensix de Tenstorrent. El modelo original es un transformer híbrido de 9.000 millones de parámetros con arquitectura Gated DeltaNet combinada con Mixture-of-Experts disperso, y capacidad multimodal de visión y texto mediante fusión temprana. La cuantización convierte las capas de atención, MLP y DeltaNet a los formatos `bfloat4_b` y `bfloat8_b` propios de las tiles Tensix, manteniendo el resto de tensores en BF16/FP32.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 9B en hardware no-GPU (Blackhole p300c) con un consumo medido de entre 70,6 W y 234,9 W según el número de chips, alcanzando hasta 131,32 tok/s de decodificación sostenida con cuatro chips en cuantización de 4 bits. El repositorio ofrece dos carpetas empaquetadas (`bfp4-packed/` de 9,377 GB y `bfp8-packed/` de 12,833 GB) con métricas de divergencia KL frente a BF16, lo que facilita evaluar el compromiso entre tamaño, precisión y rendimiento. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet y Mixture-of-Experts disperso; encoder de visión con fusión temprana |
| Parametros totales | 9B (modelo base); parámetros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block-floating-point de Tensix); tensores restantes en BF16/FP32 |
| Idiomas soportados | 201 idiomas y dialectos según el modelo base; el cálculo de KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |
| Dimension oculta | 4096 |
| Vocabulario | 24832 tokens |
| Tamano del repo | 16,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura híbrida que combina Gated Delta Networks (una forma de atención lineal con estado recurrente) con capas de Mixture-of-Experts disperso, lo que reduce el coste de inferencia frente a un transformer denso equivalente. Incluye un encoder de visión integrado mediante entrenamiento de fusión temprana sobre tokens multimodales, lo que permite procesar imágenes y texto en la misma secuencia. El modelo se distribuye como pre-entrenado (etapa de pre-training y post-training completadas en el modelo original), con tokens de control como `<|im_start|>` y `<|im_end|>` entrenados para facilitar ajuste fino tipo LoRA con la plantilla de chat oficial.

La cuantización de Xylolabs convierte las capas de atención, MLP y DeltaNet a tiles `bfloat4_b` o `bfloat8_b` según la carpeta. En `bfp4-packed/`, las matrices `a` y `b` de DeltaNet se mantienen en `bfloat8_b` para preservar precisión, mientras que el resto de tensores quedan en BF16/FP32. Las métricas de divergencia KL frente a BF16 son 0,02453 para `bfp4-packed/` y 0,00064 para `bfp8-packed/`, calculadas sobre 8.188 posiciones de texto plano en inglés y coreano. El modelo original se entrenó con RL escalado a entornos de millones de agentes y con infraestructura de entrenamiento multimodal asíncrona, según la documentación de Qwen.

## Capacidades

- Generación de texto y razonamiento en 201 idiomas y dialectos según el modelo base.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante encoder de visión con fusión temprana.
- Razonamiento, código y agentes: el modelo base declara paridad con Qwen3 y supera a Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada; el modelo base está orientado a investigación y ajuste fino, no a interacción directa.
- Razonamiento multi-paso y agentes: el modelo base se entrenó con RL en entornos multi-agente, lo que sugiere capacidad para tareas agénticas, aunque no se detallan modos específicos.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.
- Ajuste fino eficiente: tokens de control entrenados para PEFT tipo LoRA con la plantilla de chat oficial.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue del modelo en Blackhole p300c (TT-QuietBox 2) con `tensix-runner`, alcanzando 131,32 tok/s sostenidos con 4 chips en `bfp4-packed/` y 234,9 W, adecuado para entornos con restricciones de consumo energético.
- Evaluación de cuantización block-floating-point: comparación de las carpetas `bfp4-packed/` y `bfp8-packed/` mediante KL frente a BF16 para decidir el compromiso precisión/tamaño en producción.
- Investigación y experimentos de in-context learning: el modelo base está pensado para fine-tuning y experimentos de investigación, y la versión cuantizada permite ejecutarlos en hardware Tensix.
- Procesamiento multimodal de documentos: al ser `image-text-to-text`, puede extraer información de imágenes combinadas con texto, aunque la model card no detalla tareas específicas de OCR o VQA.
- Ajuste fino con LoRA: los tokens de control entrenados permiten PEFT eficiente sin reentrenar embeddings, útil para adaptar el modelo a dominios concretos con vocabulario de 24.832 tokens.
- Benchmarking de hardware Tensix: las métricas de pp512 y tg128 a distintas profundidades (d=0, d=4096) sirven para validar el rendimiento de chips Blackhole en cargas de decodificación de texto.
- Despliegue en entornos de bajo consumo: con 70,6 W y 1,108 J/token en un solo chip `bfp4-packed/`, es adecuado para inferencia en el borde o en clústeres con presupuesto energético ajustado.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación de texto trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.772,18 | 56,03 | 56,25 | 63,78 | 70,6 | 1,108 |
| `bfp4-packed/` | 2 | 4.510,68 | 87,98 | 86,00 | 94,57 | 134,4 | 1,421 |
| `bfp4-packed/` | 4 | 5.064,60 | 120,18 | 117,64 | 131,32 | 234,9 | 1,789 |
| `bfp8-packed/` | 1 | 1.602,25 | 40,95 | 42,34 | 45,62 | 74,0 | 1,622 |

Precisión: las capas 0, 16 y 31 alcanzan PCC ≥ 0,999993 y la decodificación greedy coincide con Transformers en 32/32 tokens en todas las filas. La imagen más texto (`--image`) funciona en Blackhole con `tensix-runner` 75a66da o posterior.

Divergencia KL frente a BF16 (8.188 posiciones de inglés y coreano):

| Carpeta | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 9,377 | 0,02453 |
| `bfp8-packed/` | 12,833 | 0,00064 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/tamaño en disco: `bfp4-packed/` ocupa 9,377 GB empaquetado; `bfp8-packed/` ocupa 12,833 GB. El repo completo son 16,7 GB.
- Hardware objetivo: chips Tenstorrent Blackhole p300c (TT-QuietBox 2), con configuraciones de 1, 2 y 4 chips medidas. No se proporcionan requisitos para GPU convencionales.
- GPU consumer: no disponible; el formato de tiles Tensix no es directamente ejecutable en GPU sin desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Despliegue: `tensix-runner` (commit ce67aea o posterior) para carga directa; `ttnn 0.83.0` como runtime; `tt-forge` y `tt-metal` aparecen como etiquetas del repo. Compatibilidad con vLLM, SGLang o Transformers solo aplica al modelo base sin cuantizar.
- Latencia y throughput: ver tabla de benchmarks; la decodificación sostenida va de 45,62 tok/s (1 chip, bfp8) a 131,32 tok/s (4 chips, bfp4). La energía por token va de 1,108 a 1,789 J/tok.
- Potencia: 70,6 W (1 chip, bfp4), 134,4 W (2 chips), 234,9 W (4 chips), 74,0 W (1 chip, bfp8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix | 9B (cuantizado bfp4/bfp8) | no disponible | Apache 2.0 | Tenstorrent Blackhole | Hugging Face, 103 descargas |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | Apache 2.0 | GPU (Transformers, vLLM, SGLang) | Hugging Face |
| Qwen3-VL (versión previa) | no disponible | no disponible | no disponible | GPU | Hugging Face; el modelo base declara superarlo en razonamiento, código, agentes y visión |

La comparativa se limita al modelo base y a la generación previa Qwen3-VL citada en la documentación; no se dispone de datos de modelos comparables en formato Tensix.

## Limitaciones y advertencias

- Modelo pre-entrenado: la model card del base indica que los usos previstos son fine-tuning, experimentos de in-context learning e investigación, no interacción directa; no es un modelo de chat listo para producción sin ajuste.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base no incluye datos de evaluación de fiabilidad factual.
- Precisión de la cuantización: `bfp4-packed/` presenta KL media de 0,02453 frente a BF16, sustancialmente mayor que `bfp8-packed/` (0,00064); para tareas sensibles a precisión conviene usar la variante de 8 bits.
- Cobertura de la evaluación de KL: solo 8.188 posiciones en inglés y coreano, por lo que la degradación en otros de los 201 idiomas declarados no está medida.
- Contexto: la longitud de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Hardware: los pesos están en formato de tiles Tensix empaquetados; no se ejecutan directamente en GPU sin desempaquetar a BF16, lo que aumenta el tamaño y elimina la ventaja de compresión.
- Soporte multimodal: la ejecución con imagen (`--image`) requiere `tensix-runner` 75a66da o posterior; las métricas de rendimiento publicadas son solo de texto.
- Tool calling y modo de pensamiento: no confirmados para esta versión cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- README del modelo base (referencia): https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat Qwen: https://chat.qwen.ai
