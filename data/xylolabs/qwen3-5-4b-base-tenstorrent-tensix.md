# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix

## Resumen

Qwen3.5-4B-Base-Tenstorrent-Tensix es una versión cuantizada del modelo base Qwen3.5-4B-Base de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal/ttnn. No es un modelo nuevo: es un artefacto de despliegue que reempaqueta los pesos originales en formatos de bloque en coma flotante (BFP4 y BFP8) almacenados como tiles Tensix, listos para cargarse con la herramienta tensix-runner.

El modelo subyacente es un transformer multimodal de 4 mil millones de parámetros con torre de visión, pensado por Qwen para fine-tuning, experimentos de aprendizaje en contexto y desarrollo de investigación, no para interacción directa. Xylolabs ofrece dos variantes de precisión: BFP8 (7,26 GB empaquetados, KL medio de 0,00072 frente a BF16) y BFP4 (5,48 GB, KL medio de 0,03398), ambas con licencia Apache 2.0.

Su relevancia es acotada pero clara: permite validar y desplegar un modelo de 4B en hardware Tenstorrent sin depender de GPU NVIDIA, con métricas de rendimiento publicadas sobre un chip Blackhole (4.388 tok/s de prefill y 22,1 tok/s de decodificación en batch 1). Es material de nicho para equipos que ya trabajan con tt-metal o que evalúan alternativas de inferencia en silicio no convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (atención, MLP y capas DeltaNet) con torre de visión; pesos empaquetados como tiles Tensix |
| Parametros totales | 4B (modelo base Qwen3.5-4B-Base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención/MLP/DeltaNet, bfloat8_b en a/b de DeltaNet) y BFP8 (bfloat8_b en atención, DeltaNet y MLP); resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano, pero no se declara lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); carpetas `bfp4-packed/` y `bfp8-packed/` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base combina capas de atención con capas DeltaNet, un mecanismo de estado recurrente lineal que reduce el coste de contexto largo frente a atención cuadrática pura. Incluye además una torre de visión, lo que lo sitúa en la categoría image-text-to-text. Qwen no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card upstream solo indica que es un modelo pre-entrenado y que los tokens de control (`<|im_start|>`, `<|im_end|>`) se entrenaron para permitir PEFT tipo LoRA con la plantilla de chat oficial.

La contribución de Xylolabs es la cuantización de bloque en coma flotante (BFP) con GPTQ sobre los pesos, empaquetada en el formato de tiles que consume TT-NN. La carpeta BFP4 cuantiza atención, MLP y DeltaNet a bfloat4_b, salvo los parámetros a/b de DeltaNet, que quedan en bfloat8_b; el resto se mantiene en bf16 o float32. La carpeta BFP8 cuantiza atención, DeltaNet y MLP a bfloat8_b. Los pesos empaquetados son idénticos a la rejilla sin empaquetar salvo el signo del cero (-0.0 se carga como +0.0). Se requiere tensix-runner e4361257 o posterior.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-4B-Base.
- Procesamiento image-text-to-text según el pipeline declarado, aunque la torre de visión no se ejecuta todavía en el dispositivo Tenstorrent; solo se validan prompts de texto.
- Capacidad de fine-tuning y PEFT: los tokens de control permiten LoRA con la plantilla de chat oficial sin reentrenar embeddings.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no declaradas oficialmente; la evaluación de fidelidad cubre inglés y coreano.
- Modo thinking: no disponible en la información proporcionada.
- Inferencia en NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner.

## Casos de uso

- Evaluación de hardware Tenstorrent: cargar `bfp8-packed/` con tensix-runner para medir prefill, decodificación y consumo en un chip Blackhole antes de comprometer un despliegue mayor; las métricas publicadas (4.388 tok/s pp512, 22,1 tok/s tg128, 56,9 W) sirven de referencia.
- Fine-tuning con LoRA sobre el checkpoint desempaquetado: usar `tensix_bfp.packed unpack` para obtener un checkpoint bf16 compatible con Transformers y entrenar adaptadores con la plantilla de chat oficial.
- Investigación en cuantización de bloque: comparar la fidelidad de BFP4 (KL 0,03398) y BFP8 (KL 0,00072) frente a BF16 sobre WikiText-2 y Wikipedia en coreano para estudiar el impacto de la precisión en capas DeltaNet.
- Prototipado de asistentes de texto en entornos sin GPU NVIDIA: desplegar el modelo en un TT-QuietBox 2 para tareas de generación de texto en batch 1, donde el consumo de 56,9 W es competitivo frente a aceleradores convencionales.
- Validación numérica de kernels: comparar las 32 primeras tokens generadas en dispositivo con las de Transformers sobre los mismos pesos, y verificar la PCC de al menos 0,99998 en las capas 0, 16 y 31, como parte de la suite de pruebas de tt-metal.
- Experimentos de aprendizaje en contexto: el modelo base está pensado para esta finalidad, y la variante BFP8 conserva la fidelidad suficiente (KL 0,00072) para que los resultados sean trasladables al modelo original.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de una placa p300c, batch 1, decodificación eager sin MTP, relojes de fábrica, media de 3 ejecuciones con tensix-runner 580d273 sobre TT-NN 0.83.0):

| Metrica | Xylolabs BFP8 (`bfp8-packed/`) |
|---|---|
| Prefill pp512 (tok/s) | 4.388 |
| Primer token, prompt de 512 tokens (ms) | 116,7 |
| Decodificación tg128 (tok/s) | 22,1 |
| Decodificación a profundidad 4096 (tok/s) | 27,3 |
| Consumo en decodificación (W) | 56,9 |

Fidelidad frente a BF16 (KL medio sobre 8.188 posiciones de texto en inglés y coreano, WikiText-2 test y Wikipedia en coreano):

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4-packed/`) | 5,476 | 0,03398 |
| Xylolabs BFP8 (`bfp8-packed/`) | 7,258 | 0,00072 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; el autor remite a BENCHMARKS.md para la comparación completa.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole. Las métricas publicadas corresponden a un chip Blackhole de una placa p300c (TT-QuietBox 2).
- VRAM: no aplica; el modelo se ejecuta en memoria de la NPU. El tamaño empaquetado es de 5,476 GB (BFP4) y 7,258 GB (BFP8).
- GPU consumer: no compatible de forma nativa; para GPU convencional hay que desempaquetar a bf16 con `tensix_bfp.packed` y usar Transformers, vLLM o SGLang sobre el checkpoint resultante.
- Despliegue: tensix-runner (e4361257 o posterior) sobre TT-NN 0.83.0, con KMD 2.12.0 y firmware 19.15.0 en el caso medido.
- Latencia y throughput: prefill de 4.388 tok/s, primer token en 116,7 ms con prompt de 512 tokens, decodificación de 22,1 tok/s en batch 1 y 27,3 tok/s a profundidad 4096, con 56,9 W de consumo.
- La torre de visión no se ejecuta en el dispositivo; solo se admiten prompts de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-4B-Base-Tenstorrent-Tensix (BFP8) | 4B | no disponible | Tiles Tensix para NPU Tenstorrent | Apache 2.0 | Hugging Face, 133 descargas |
| Xylolabs Qwen3.5-4B-Base-Tenstorrent-Tensix (BFP4) | 4B | no disponible | Tiles Tensix para NPU Tenstorrent | Apache 2.0 | Hugging Face, mismo repo |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | safetensors, Transformers/vLLM/SGLang | Apache 2.0 | Hugging Face (upstream) |
| Cuantizaciones GGUF Q4_K_M del mismo base | 4B | no disponible | GGUF, llama.cpp | Apache 2.0 | no disponible en la informacion proporcionada |

La referencia Q4_K_M se cita en la model card como límite de KL (1,5 veces su valor), pero no se aportan sus cifras concretas.

## Limitaciones y advertencias

- No es un modelo para interacción directa: Qwen declara el base para fine-tuning, aprendizaje en contexto e investigación.
- La torre de visión no funciona en el dispositivo Tenstorrent; el pipeline image-text-to-text no es operativo en esta variante.
- BFP4 introduce una degradación medible (KL 0,03398 frente a 0,00072 de BFP8); para tareas sensibles a la fidelidad numérica conviene BFP8 o el checkpoint bf16 desempaquetado.
- Dependencia estricta de la versión de tensix-runner (e4361257 o posterior) y del stack TT-NN; versiones anteriores no cargan los tiles empaquetados.
- Solo se han validado prompts de texto y una única configuración de hardware (un chip Blackhole, batch 1, sin MTP); no hay datos de throughput con batching ni en Wormhole.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son heredados del modelo base y no se han evaluado en esta variante.
- Idiomas: no hay lista oficial; la evaluación de fidelidad solo cubre inglés y coreano, por lo que el comportamiento en castellano no está medido.
- Las carpetas de rejilla sin empaquetar (`bfp4/`, `bfp8/`) se eliminaron el 2026-12-12; los scripts que apuntaban a ellas deben actualizarse.
- Licencia Apache 2.0 permite uso comercial, pero los cambios de Xylolabs se documentan en NOTICE y conviene revisarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- README upstream fijado: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Commit de tensix-runner usado en las mediciones: https://github.com/XylolabsInc/tensix-runner/tree/580d2730a6b212a8a3a657db86a418c176660030
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Qwen Chat: https://chat.qwen.ai
