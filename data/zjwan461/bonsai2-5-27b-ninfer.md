# zjwan461/bonsai2.5-27b-ninfer

## Resumen

Ternary Bonsai 2.5 27B - NInfer artifacts es una conversión del modelo Ternary Bonsai 2.5 27B de Prism (publicado originalmente en formato GGUF) al contenedor de artefactos propietario de NInfer v3, pensado para el runtime `ninfer-windows` desarrollado por zjwan461. Los pesos no se modifican: se trata de una reescritura de contenedor de los pesos ternarios con granularidad de grupo 128 (g128) de Prism, preservando la base de Hadamard por bloques que el runtime aplica sobre las activaciones. El modelo base es un transformer híbrido de 27B parámetros con soporte de visión y decodificación especulativa mediante cabezas draft.

La relevancia de esta ficha radica en que expone un caso poco habitual: un modelo ternario de 27B con cuantización de 2 bits efectivos, empaquetado en un contenedor de inferencia específico (NInfer) que reduce el peso en GPU a 5,52 GiB y alcanza 143,8 tok/s de decodificación en una porción MIG de Hopper. No es un modelo nuevo, sino un artefacto de despliegue que facilita ejecutar el modelo base en hardware modesto con soporte para texto, visión y decodificación especulativa (MTP).

El repositorio ocupa 51,8 GB y ofrece cuatro variantes de artefacto (texto, texto+visión, texto+MTP y texto+visión+MTP) con tamaños entre 5,94 y 7,05 GB. La licencia es Apache 2.0 y la librería de inferencia es `ninfer`, con 6.493 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención híbrida (hybrid-attention), pesos ternarios g128 con base de Hadamard por bloques |
| Parametros totales | 27B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32.768 tokens (según el flag `--max-context 32768` en los ejemplos de ejecución) |
| Tipos de cuantizacion | Ternario (2-bit efectivos), empaquetados PTQ1_0, PQ2_0 y Q2_0 en el GGUF de origen; torre de visión en Q4 qkv/fc1, Q5 output/fc2, Q6 patch, Q8 merger |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor NInfer v3 (`.ninfer`), derivado de GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con atención híbrida y pesos ternarios cuantizados con granularidad de grupo 128, una técnica de cuantización extrema (2 bits efectivos) que reduce drásticamente el peso en memoria a costa de una pérdida de precisión que el autor del artefacto no documenta explícitamente. La conversión preserva la base de Hadamard por bloques, y el runtime aplica la transformación correspondiente sobre las activaciones en tiempo de inferencia, lo que es esencial para que la cuantización ternaria funcione correctamente. El modelo incluye una torre de visión (vision tower) con 111 tensores y una cabeza draft (MTP) para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El modelo base se distribuye en tres empaquetados GGUF (`PTQ1_0`, `PQ2_0` y un `Q2_0` estándar de llama.cpp), y los dos primeros producen artefactos idénticos objeto por objeto (714 de 714 objetos idénticos por SHA-256), lo que indica que el empaquetado es una propiedad del archivo GGUF y no de los pesos. La torre de visión se re-cuantiza desde el mmproj en BF16 (no desde el Q8_0) para evitar cuantizar un tower ya cuantizado.

## Capacidades

- Generación de texto y razonamiento en modo `xhigh` (por defecto) o `medium`; el modo `low` no está soportado por el modelo.
- Generación de código (el ejemplo de la model card pide una función Python que invierta una lista enlazada).
- Comprensión de imágenes: la torre de visión responde correctamente a preguntas sobre formas y colores (por ejemplo, "The image shows a red circle.").
- Decodificación especulativa mediante cabeza draft (MTP) con aceptación del 87,0 % y hasta 2 tokens draft.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de razonamiento `xhigh` sugiere capacidades de razonamiento extendido.

## Casos de uso

- Inferencia de texto de bajo consumo en GPU de consumo: con 5,52 GiB de pesos en GPU y 6,34 GiB de total planificado en dispositivo, el modelo cabe en tarjetas con 8-12 GB de VRAM, lo que permite ejecutar un modelo de 27B en hardware asequible gracias a la cuantización ternaria.
- Procesamiento de imágenes en pipelines de visión: la variante `bonsai25-VL.ninfer` permite enviar imágenes (por ejemplo, PNG de 448x448) junto con preguntas en lenguaje natural, con la etapa de visión tomando 34 ms de una petición de 307 ms, adecuado para tareas de inspección visual o moderación de contenido.
- Decodificación especulativa en entornos con contención: en una tarjeta Hopper MIG compartida y bajo carga, la especulación con `--spec mtp --draft-tokens 2` alcanza una aceleración de hasta 2,1x, lo que la hace útil en servicios multiusuario donde el tiempo de host domina.
- Generación de código asistida en local: el modelo responde a prompts de programación (por ejemplo, invertir una lista enlazada) con 143,8 tok/s de decodificación, suficiente para autocompletado interactivo en un IDE.
- Prototipado de razonamiento extendido: el modo `--reasoning-effort xhigh` permite obtener cadenas de razonamiento más largas para tareas de análisis, aunque el modo `low` no está disponible.
- Despliegue en Windows con CUDA: el runtime `ninfer-windows` se compila con CMake para arquitecturas CUDA específicas (por ejemplo, `-DCMAKE_CUDA_ARCHITECTURES=89`), lo que facilita su uso en estaciones de trabajo Windows con GPU NVIDIA.
- Evaluación de cuantización ternaria: investigadores pueden comparar el comportamiento de los empaquetados PTQ1_0 y PQ2_0, que producen artefactos idénticos, para estudiar el impacto de la cuantización extrema en tareas concretas.

## Benchmarks y rendimiento

Los datos disponibles son medidas de rendimiento del runtime, no benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.), que no se han publicado en la información proporcionada.

| Metrica | Valor |
|---|---|
| Decodificación (greedy, 128 tokens, MIG Hopper) | 143,8-143,9 tok/s |
| Decodificación con 0 tokens draft | 144,2 tok/s |
| Decodificación con 2 tokens draft | 161,5-166,4 tok/s |
| Tasa de aceptación (2 tokens draft) | 87,0 % |
| Aceleración en tarjeta ociosa | 1,1x |
| Aceleración en tarjeta con contención | 2,1x |
| Pesos en GPU | 5,52 GiB |
| Total planificado en dispositivo (texto) | 6,34 GiB |
| Prefill de texto (prompt corto) | 38-54 ms |
| Etapa de visión (PNG 448x448) | 34 ms de 307 ms totales |
| Aceptación con cabeza de Qwen3.8-27B | 81,2 % (159,0 tok/s) |

## Requisitos de hardware

- VRAM estimada: 5,52 GiB de pesos en GPU y 6,34 GiB de total planificado en dispositivo para texto; la variante con visión y MTP ocupa 7,05 GB en disco y requiere algo más de VRAM.
- GPU recomendadas: Hopper (H100, H200) para máximo rendimiento; el build de ejemplo usa `CMAKE_CUDA_ARCHITECTURES=89` (Ada Lovelace, RTX 4090).
- Cabe en GPU de consumo: sí, con al menos 8 GB de VRAM para texto; la variante VL-MTP requiere más margen.
- Opciones de despliegue: runtime `ninfer-windows` (compilado con CMake y CUDA); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput: 143,8 tok/s de decodificación y 38-54 ms de prefill en una porción MIG de Hopper; con especulación MTP se alcanzan 161,5-166,4 tok/s y hasta 2,1x bajo carga.
- Requisito adicional: para visión se necesita un build con la ruta de medios FFmpeg (v60/v58 mínimo), que no estaba disponible en el entorno de prueba del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B (NInfer) | 27B | 32.768 | Ternaria 2-bit g128 | Apache 2.0 | Hugging Face (este repo) |
| Ternary Bonsai 2.5 27B (GGUF original) | 27B | no disponible | PTQ1_0, PQ2_0, Q2_0 | Apache 2.0 | Hugging Face (prism-ml) |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento entre estos modelos en la información proporcionada. La comparación con Qwen3.8-27B se limita a que su cabeza draft se puede copiar en el motor NInfer y mide 159,0 tok/s con 81,2 % de aceptación, frente al 87,0 % de la cabeza propia de Bonsai.

## Limitaciones y advertencias

- La cuantización ternaria (2 bits efectivos) implica una pérdida de precisión no documentada; no hay benchmarks de calidad que permitan evaluar el impacto en tareas de razonamiento o código.
- El modelo base es un finetune de Prism sobre el que no se detallan sesgos conocidos; no hay información sobre sesgos en la documentación proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible.
- El modo de razonamiento `low` no está soportado; solo `xhigh` (por defecto) y `medium`.
- La cabeza draft MTP propia del modelo (bloque `blk.64` nextn) no está implementada en el motor; se usa la cabeza incluida en los GGUF `-mtp` o, alternativamente, la de Qwen3.8-27B.
- El artefacto `bonsai25-VL-MTP.ninfer` construido antes del 2026-12-03 carece de la cabeza de propuesta indexada y de 357 MB; si `--lm-head-draft` falla con `selected proposal head is absent from artifact`, hay que volver a descargar el archivo.
- El soporte de visión requiere un build con FFmpeg v60/v58 y cabeceras de desarrollo, que no estaban disponibles en el entorno de prueba del autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos originales de Prism deben verificarse por separado.
- El contenedor NInfer es específico del runtime `ninfer-windows`; no es portable a otros motores de inferencia sin conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjwan461/bonsai2.5-27b-ninfer
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Runtime NInfer para Windows: https://github.com/zjwan461/ninfer-windows
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
