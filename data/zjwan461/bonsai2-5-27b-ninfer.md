# zjwan461/bonsai2.5-27b-ninfer

## Resumen

Bonsai 2.5 27B NInfer es un artefacto de inferencia derivado del modelo Ternary Bonsai 2.5 27B de Prism, un transformer de 27.000 millones de parámetros cuantizado en formato ternario (2 bits por peso, con grupos de 128). Este repositorio, publicado por zjwan461, no contiene pesos nuevos: es una reescritura del contenedor de los pesos GGUF originales al formato propietario NInfer v3, pensado para el motor de inferencia ninfer-windows. La conversión preserva la base de Hadamard por bloques que el runtime aplica sobre las activaciones.

El modelo base emplea una arquitectura de atención híbrida y, según los tags del repositorio, incorpora capacidades de visión mediante una torre multimodal (mmproj). El repositorio ofrece cuatro variantes del artefacto: solo texto, texto más visión, texto más cabeza de borrador para decodificación especulativa, y la combinación de las tres. El tamaño del repositorio es de 51,8 GB, aunque cada artefacto individual ocupa entre 5,94 y 6,69 GB.

La relevancia de esta ficha es doble: por un lado documenta un modelo de 27B que cabe en aproximadamente 5,5 GiB de VRAM gracias a la cuantización ternaria; por otro, ilustra una técnica de decodificación especulativa con una tasa de aceptación del 87 % y aceleraciones de hasta 2,1x en tarjetas con carga. La licencia es Apache 2.0 y el modelo se distribuye bajo la librería `ninfer`, lo que limita su uso a dicho runtime o a conversiones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (hybrid-attention), pesos ternarios con grupos de 128 y base de Hadamard por bloques |
| Parámetros totales | 27.000 millones (27B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32.768 tokens en los ejemplos de ejecución (`--max-context 32768`) |
| Tipos de cuantización | Ternaria de 2 bits (g128); empaquetados de origen PTQ1_0, PQ2_0 y Q2_0 de llama.cpp; torre de visión en Q4/Q5/Q6/Q8 según componente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor NInfer v3 (`.ninfer`); origen GGUF |
| Tamaño de los artefactos | 5,94 GB (texto), 6,24 GB (texto+visión), 6,39 GB (texto+MTP), 6,69 GB (texto+visión+MTP) |
| VRAM de pesos en GPU | 5,52 GiB (texto) |
| VRAM total planificada | 6,34 GiB (texto) |
| Modelo base | prism-ml/Ternary-Bonsai-2.5-27B-GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es la arquitectura de inferencia: un transformer con atención híbrida cuyos pesos están cuantizados en ternario con grupos de 128 elementos, y que requiere que el runtime aplique una transformación de Hadamard por bloques sobre las activaciones para que la cuantización sea coherente. Esta base rotacional se preserva intacta en la conversión al contenedor NInfer.

El repositorio incluye una torre de visión (mmproj) con 111 tensores, tomada del fichero BF16 original y re-cuantizada a formatos registrados: Q4 para qkv y fc1, Q5 para output y fc2, Q6 para patch y Q8 para merger. También se documenta una cabeza de borrador (draft head) para decodificación especulativa, extraída del GGUF `-mtp` de Prism. La conversión se realizó con las herramientas `bonsai_base` y `tools.convert` con la receta `bonsai2_27b`, y se verificó que los empaquetados PTQ1_0 y PQ2_0 producen 714 de 714 objetos idénticos por SHA-256, lo que confirma que el empaquetado es una propiedad del fichero GGUF y no de los pesos.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto de hasta 32.768 tokens.
- Razonamiento configurable mediante `--reasoning-effort`: admite `xhigh` (valor por defecto del modelo) y `medium`; `low` no está soportado.
- Comprensión de imágenes: la variante VL incorpora torre de visión y responde correctamente a preguntas sobre contenido visual (probado con un círculo rojo en PNG de 448x448).
- Decodificación especulativa con cabeza de borrador propia (MTP), con tasa de aceptación del 87 % y texto generado byte-idéntico respecto a la decodificación sin especulación.
- Generación de código: el ejemplo de la model card solicita una función Python para invertir una lista enlazada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni otros idiomas distintos del inglés.

## Casos de uso

- Inferencia de un modelo de 27B en hardware de gama media: con 5,52 GiB de pesos en GPU y 6,34 GiB planificados, el modelo cabe en tarjetas consumer con 8 GB o más, lo que permite desplegar un 27B donde un modelo en FP16 no cabría.
- Generación de código en local: el ejemplo de la model card genera funciones Python; puede integrarse en editores o pipelines de revisión que requieran ejecución sin conexión.
- Asistentes con contexto largo: la ventana de 32.768 tokens permite gestionar conversaciones multi-turno extensas o analizar documentos de decenas de miles de tokens en una sola pasada.
- Procesamiento de imágenes con descripción textual: la variante VL responde a preguntas sobre imágenes (formas, colores, contenido) con un coste de 34 ms en la etapa de visión dentro de una petición de 307 ms.
- Despliegue en entornos con GPU compartida: la decodificación especulativa con MTP ofrece hasta 2,1x de aceleración en tarjetas con contención, lo que resulta útil en clústeres MIG o servidores multiinquilino.
- Prototipado de razonamiento con esfuerzo configurable: el selector `xhigh`/`medium` permite ajustar la profundidad de razonamiento según el presupuesto de latencia del caso de uso.
- Evaluación de técnicas de cuantización extrema: sirve como banco de pruebas para comparar empaquetados PTQ1_0, PQ2_0 y Q2_0, dado que el repositorio demuestra su equivalencia objeto por objeto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos medidos son de rendimiento de inferencia, sobre una slice MIG de Hopper compartida y no sobre la tarjeta objetivo:

| Métrica | Valor |
|---|---|
| Decodificación (greedy, 128 tokens) | 143,8-143,9 tok/s |
| Decodificación con MTP, 2 tokens de borrador | 161,5-166,4 tok/s |
| Tasa de aceptación de la especulación | 87,0 % |
| Aceleración en tarjeta ociosa | 1,1x |
| Aceleración en tarjeta con carga | 2,1x |
| Prefill de texto, prompt corto | 38-54 ms |
| Etapa de visión (imagen 448x448) | 34 ms de 307 ms totales |
| Cabeza de borrador alternativa (Qwen3.8-27B) | 159,0 tok/s con 81,2 % de aceptación |

## Requisitos de hardware

- VRAM de pesos en GPU: 5,52 GiB para la variante de texto; 6,34 GiB planificados en dispositivo para texto.
- VRAM adicional para KV cache: no cuantificada en la información; el flag `--kv-capacity auto` la gestiona dinámicamente según el contexto configurado.
- GPU recomendadas: los datos se midieron en una slice MIG de Hopper; no se especifica la tarjeta objetivo. La compilación de ejemplo usa `CMAKE_CUDA_ARCHITECTURES=89` (Ada Lovelace, p. ej. RTX 4090) y `NINFER_TARGET_SM_COUNT=80`.
- Cabe en GPU consumer: con 5,52 GiB de pesos, sí cabe en tarjetas de 8 GB o más, aunque la información no confirma pruebas en dichas tarjetas.
- Opciones de despliegue: exclusivamente el motor ninfer-windows (compilación con CMake y CUDA); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- La variante con visión requiere una compilación con la ruta de medios FFmpeg y bibliotecas v60/v58 o superiores.
- Latencia y throughput: 143,8 tok/s en decodificación simple y hasta 166,4 tok/s con especulación en la slice MIG medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Bonsai 2.5 27B NInfer | 27B | 32.768 | Ternaria 2 bits (g128) | Apache 2.0 | NInfer v3 (ninfer) |
| Ternary Bonsai 2.5 27B (base) | 27B | no disponible | Ternaria 2 bits (g128) | Apache 2.0 | GGUF (llama.cpp) |
| Qwen3.8 27B | 27B | no disponible | no disponible | no disponible | NInfer (referencia de conversión) |

La información solo permite comparar con el modelo base de Prism, del que este repositorio es una conversión de contenedor con pesos idénticos, y con Qwen3.8 27B, mencionado únicamente como fuente alternativa de cabeza de borrador y como referencia de conversión. No se dispone de datos de rendimiento de calidad para establecer comparaciones con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos nuevos: es una reescritura de contenedor, por lo que hereda cualquier sesgo o limitación del modelo base de Prism, no documentados en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; no hay benchmarks de fidelidad factual.
- Idiomas soportados: no disponibles; los ejemplos y pruebas están en inglés.
- El motor está atado a ninfer-windows; no hay soporte documentado para otros runtimes, lo que limita la portabilidad.
- El modo de razonamiento `low` no está soportado por el modelo; solo `xhigh` y `medium`.
- La compilación con visión requiere FFmpeg v60/v58 o superior con cabeceras de desarrollo, lo que puede complicar el despliegue en sistemas con versiones antiguas.
- La cabeza MTP propia del modelo (`blk.64` nextn) no está implementada en el motor; la especulación usa la cabeza incluida en los GGUF `-mtp` o, alternativamente, la de Qwen3.8-27B, con menor aceptación (81,2 % frente a 87,0 %).
- Las mediciones de rendimiento se realizaron en una slice MIG de Hopper compartida, no en la tarjeta objetivo, por lo que los valores de throughput pueden no ser representativos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base de Prism, que no se detalla en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjwan461/bonsai2.5-27b-ninfer
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Motor ninfer-windows: https://github.com/zjwan461/ninfer-windows
