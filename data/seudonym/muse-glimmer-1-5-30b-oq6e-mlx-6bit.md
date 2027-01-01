# seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit es una cuantización de precisión mixta de 6 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario seudonym. El modelo resuelve la necesidad de ejecutar un modelo de 30.000 millones de parámetros con capacidades de visión, razonamiento matemático y generación de código en equipos Apple Silicon de memoria unificada entre 48 y 128 GB, donde el checkpoint original en BF16 no cabe.

La cuantización emplea el esquema `oQ6e` desarrollado por el autor, con pesos MLX afines de `group_size=64`, mientras que la torre de visión se mantiene íntegramente en BF16 sin cuantizar. El repositorio ocupa 27,2 GB en disco y requiere aproximadamente 27,3 GiB de memoria residente con el drafter DFlash-2 emparejado.

Su relevancia actual radica en la combinación de tres factores: precisión superior a la cuantización estándar de 4 bits en benchmarks oficiales, soporte de decodificación especulativa mediante DFlash-2 con una mejora de velocidad de 1,55× frente a la versión 4-bit, y una licencia Apache 2.0 que permite uso comercial sin restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna no disponible |
| Parámetros totales | Aproximadamente 30.000 millones (según el nombre del modelo base); recuento sin verificar |
| Parámetros activos | No disponible |
| Longitud de contexto | 128K (mencionado en las notas de KV cache: 1,83 GB a 128K) |
| Tipos de cuantización | 6 bits con precisión mixta (`oQ6e`, pesos MLX afines con `group_size=64`); torre de visión en BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX; compatible con `oMLX 0.8.7+` y `mlx-vlm >= 0.8.1` |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, de Meta, con modalidad image-text-to-text y una torre de visión integrada. La arquitectura interna (número de capas, dimensión de atención, mecanismo exacto) no está detallada en la información proporcionada.

Esta versión concreta es una cuantización realizada por seudonym con el esquema propietario `oQ6e` de precisión mixta a 6 bits sobre MLX. Los detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la ficha. La innovación técnica destacable de esta publicación es el soporte de decodificación especulativa mediante el drafter DFlash-2 (heredado de las etiquetas `dflash`, `dflash2`, `speculative-decoding`), que acelera la inferencia en Apple Silicon; el valor por defecto recomendado para `dflash_block_size` es 8 en decodificación con muestreo (`temperature=1.0`, `top_p=0.95`, `top_k=64`) y 16 en decodificación voraz (`temperature=0.0`). Se recomienda desactivar `dflash_draft_quant_enabled` porque los tensores selector, conv y norm del drafter deben permanecer sin cuantizar.

## Capacidades

- Generación de texto y razonamiento multimodal: la pipeline declarada es `image-text-to-text`, con visión nativa en BF16 sin pérdida de precisión.
- Generación de código: los benchmarks publicados por el autor muestran un Pass@1 de 97,56 % en HumanEval y 72,57 % en LiveCodeBench `test6`.
- Razonamiento matemático: Pass@1 de 98,6 % en MATH-500 y 86,67 % en AIME 2026 según los datos del autor.
- Soporte de tool calling y function calling (etiqueta `tool-calling`).
- Modo de razonamiento configurable mediante `reasoning_effort` (el autor evalúa con `reasoning_effort=low`).
- Conversacional multi-turno (etiqueta `conversational`).
- Optimizado para Apple Silicon (M1 a M5), con soporte recomendado de decodificación especulativa DFlash-2.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta entradas de imagen y texto con una ventana de 128K tokens, lo que permite gestionar conversaciones multi-turno extensas con documentos, capturas o fotografías adjuntas en equipos Mac de 48 a 128 GB.
- Asistente de programación local: con Pass@1 del 97,56 % en HumanEval y soporte de tool calling, puede integrarse en flujos de edición de código con ejecución de herramientas sobre Apple Silicon sin depender de la nube.
- Razonamiento matemático y científico: el Pass@1 del 98,6 % en MATH-500 avala su uso en tutores de matemáticas o validación de pasos intermedios en tareas analíticas ejecutadas localmente.
- Análisis de documentos con visión: al mantener la torre de visión en BF16 sin cuantizar, resulta adecuado para tareas de extracción y comprensión de imagen y texto donde la pérdida de calidad visual importara.
- Despliegue en estación de trabajo Mac: para desarrolladores o investigadores que requieran un modelo de 30B con capacidades multimodales sin GPU dedicada, con 27,3 GiB de memoria residente y decodificación especulativa que acelera la generación.
- Agentes multi-paso: la combinación de tool calling, contexto de 128K y modo de razonamiento configurable permite orquestar tareas encadenadas en local, midiendo el coste de latencia con el drafter DFlash-2.

## Benchmarks y rendimiento

Resultados declarados por el autor (sin verificar de forma independiente):

| Benchmark | Métrica | Resultado |
|---|---|---|
| HumanEval+ (EvalPlus v0.1.10), test | Pass@1 | 97,56 % |
| HumanEval+, test | Pass@1 | 92,07 % |
| LiveCodeBench `test6` (175 problemas) | Pass@1 | 72,57 % |
| MATH-500, test | Pass@1 | 98,6 % |
| AIME 2026 (MathArena), train | Pass@1 | 86,67 % |

Comparativa declarada por el autor frente a `lmstudio-community/Muse-Glimmer-1.5-30B-MLX-4bit`: sobre 869 ítems de benchmark sin modificar en un Apple M5 Max (`oMLX 0.8.7`, `reasoning_effort=low`, `temp=0.0`), la versión `oQ6e` obtiene 36–19 en ítems discordantes (p = 0,030, post-hoc agrupado; +6,86 puntos en LiveCodeBench `test6`), con 798 aciertos frente a 781. El rendimiento end-to-end es 1,55× más rápido con el drafter DFlash-2 emparejado.

## Requisitos de hardware

- Memoria unificada recomendada: 48–128 GB en Apple Silicon (M1 a M5); el checkpoint ocupa 27,17 GB en disco (29,04 GB con el drafter) y requiere 27,3 GiB de memoria residente con el drafter.
- Alternativa para Mac de 32–36 GB: el autor recomienda `Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit` (17,40 GB en disco, 18,1 GiB residente), con precisión equivalente (23–19, p = 0,64) y 2,51× de velocidad con el drafter.
- Para M1/M2: el drafter DFlash-2 emparejado se recomienda en versión FP16 (`...-QAT-INT4-DFlash2-MLX-4bit-FP16`), experimental; en M3–M5 se usa la versión nativa `QAT-INT4-DFlash2`.
- Runtime: `oMLX 0.8.7+` o `mlx-vlm >= 0.8.1`; LM Studio no adjunta actualmente los drafters DFlash-2 para Muse Glimmer 1.5, por lo que no obtiene la aceleración.
- Caché KV: BF16 completa por defecto (1,83 GB a 128K); opcionalmente, `turboquant_kv_enabled` con esquema `affine8` a 8 bits ahorra unos 0,85 GiB a 128K con paridad en 30 ítems de AIME 2026 (26/30, 60,0 tok/s) y recall de aguja en 16K; la paridad completa de la suite no está medida.
- Throughput declarado: 58,0 tok/s con `dflash_block_size=8` (muestreo) frente a 46,6 tok/s con `block=16`; en voraz, `block=16` fue un 4,1 % más rápido en global y un 10,4 % en prosa.
- No se dispone de estimaciones de VRAM para GPU dedicadas ni de despliegue con vLLM o llama.cpp en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disco / RAM residente | Notas |
|---|---|---|---|---|---|
| `seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit` (este) | ~30B (sin verificar) | 128K | Apache 2.0 | 27,17 GB / 27,3 GiB con drafter | Visión BF16, 6 bits `oQ6e`; +6,86 pts en LiveCodeBench `test6` frente a 4-bit |
| `lmstudio-community/Muse-Glimmer-1.5-30B-MLX-4bit` | ~30B (sin verificar) | 128K | Apache 2.0 (base) | No detallado | Menor precisión en evaluación del autor (781 frente a 798 de 869); sin soporte de drafter DFlash-2 en LM Studio |
| `seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit` | ~30B (sin verificar) | 128K | Apache 2.0 (base) | 17,40 GB / 18,1 GiB con drafter | Para Mac de 32–36 GB; precisión estadísticamente equivalente (p = 0,64); 2,51× más rápido con drafter |
| Familia Muse-Glimmer-1.5-30B (base BF16) | ~30B (sin verificar) | No disponible | Apache 2.0 | No detallado | Modelo original de Meta; referencia sin cuantizar |

El autor publica además benchmarks cruzados en Apple Silicon en el Space `seudonym/apple-silicon-bench`, que compara Muse 1.5 con Gemma 4 31B, Qwen3.6-35B y NemoChonk-Nano-95B en el mismo M5 Max; los datos concretos de esa comparativa no están incluidos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados; no deben tomarse como cifras de referencia independiente.
- El recuento de parámetros de 30B procede del nombre del checkpoint base y no está verificado.
- La aceleración de 1,55×–2,51× depende de emparejar el drafter DFlash-2 y de usar `oMLX` o `mlx-vlm`; LM Studio no la aplica.
- El drafter FP16 para M1/M2 está marcado como experimental por el autor.
- La cuantización KV opcional (`turboquant_kv_enabled`) solo ha demostrado paridad en 30 ítems de AIME 2026 y en recall de aguja de 16K; la paridad completa no está medida.
- El contexto de 128K es el valor citado en las notas de caché KV; la longitud máxima efectiva no está confirmada de forma independiente.
- No hay datos disponibles sobre sesgos, tasas de alucinación, idiomas soportados ni evaluaciones de seguridad.
- Cualquier uso fuera de Apple Silicon no está respaldado por la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia del modelo base de Meta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección "Muse Glimmer 1.5 30B MLX + DFlash-2": https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Benchmarks cruzados Apple Silicon (HF Space): https://huggingface.co/spaces/seudonym/apple-silicon-bench
- Alternativa 4-bit para 32–36 GB: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Drafter DFlash-2 QAT INT4 (M3–M5): https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Drafter DFlash-2 QAT INT4 FP16 (M1/M2, experimental): https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit-FP16
