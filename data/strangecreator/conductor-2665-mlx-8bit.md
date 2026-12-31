# strangecreator/Conductor-2665-MLX-8bit

## Resumen

Conductor-2665-MLX-8bit es una cuantización en 8 bits para MLX (Apple silicon) del modelo Conductor-2665, un ajuste fino directo de Qwen4-35B-A3B realizado por el usuario strangecreator mediante *activation steering* basado en preferencias. El modelo base es un transformer de mezcla de expertos (MoE) con pipeline image-text-to-text, es decir, admite entradas multimodales de imagen y texto. Esta build MLX 8-bit ocupa 60,33 GB de pesos, frente a los 113,65 GB de la versión BF16 original.

La relevancia de esta versión radica en que permite ejecutar en Apple silicon un modelo MoE de la familia Qwen4 con cuantización de 8 bits, manteniendo el pipeline multimodal (requiere el proyector de visión compartido en los formatos GGUF) y la licencia Apache 2.0. La model card publica comparativas frente a Qwen4 original en matemáticas difíciles (AIME 2024+2025) y programación (LiveCodeBench Lite), aunque las mediciones de la tabla se refieren a los pesos BF16, no a esta build MLX 8-bit.

El modelo no dispone de datos declarados de idiomas soportados ni de parámetros activos verificados en la información disponible; el recuento de parámetros del repositorio no está verificado y no debe inferirse de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), familia Qwen4, con activation steering; pipeline image-text-to-text |
| Parametros totales | No disponible (recuento no verificado; el nombre del base sugiere 35B-A3B, no confirmado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX); existen builds BF16, MLX 4-bit, GGUF Q8_0 y GGUF Q4_K_M del mismo modelo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 60,33 GB |

## Arquitectura y entrenamiento

Conductor-2665 es un ajuste fino directo de Qwen4-35B-A3B mediante *activation steering* basado en preferencias, una técnica que modifica las activaciones internas de determinadas capas (la imagen de la model card indica capas editadas 14–27) para orientar el comportamiento del modelo sin un entrenamiento completo tradicional. El modelo conserva la arquitectura MoE del base y el soporte multimodal image-text-to-text.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La comparativa publicada en la model card muestra mejoras del ajuste frente a Qwen4 en varios benchmarks de matemáticas y código (ver sección de benchmarks), medidas sobre los pesos BF16.

## Capacidades

- Generación de texto y razonamiento en modo con esfuerzo de razonamiento configurable (`reasoning-effort`: off, low, high, xhigh), con etiquetas think en la salida cuando corresponde.
- Razonamiento matemático de alta dificultad: la model card reporta resultados en AIME 2024+2025.
- Generación y resolución de código Python: evaluado en LiveCodeBench Lite.
- Capacidades multimodales de imagen y texto (pipeline image-text-to-text); en GGUF requiere el proyector de visión F16 compartido de 0,90 GB.
- Búsqueda y memoria en tareas de recuperación: evaluado en BrowseComp-Plus con índice BM25 y 6 rondas.
- Uso de herramientas de recuperación (BFCL retrieval check) con sesiones precargadas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido en local: el modelo alcanza 90,00% en AIME 2024+2025 con esfuerzo `high` (pesos BF16), lo que permite usarlo como asistente de resolución de problemas en una estación Apple silicon sin enviar datos a la nube.
- Generación de código Python con verificación de tests: evaluado en LiveCodeBench Lite, adecuado para asistir en tareas de programación competitiva o scripts con pruebas automáticas.
- Búsqueda aumentada sobre corpus locales: evaluado en BrowseComp-Plus con índices BM25, sirve para construir agentes de recuperación de información sobre documentación interna.
- Análisis de imágenes con texto: el pipeline image-text-to-text permite describir, comparar o extraer información de imágenes, emparejando la build con el proyector de visión apropiado.
- Asistente de planificación y comparación de opciones: la model card propone como ejemplo comparar formas de planificar un proyecto con fecha límite fija; útil para tareas de decisión estructurada con reasoning effort configurable.
- Prototipado de agentes multi-paso en Apple silicon: la combinación de tool calling, reasoning por niveles y cuantización 8-bit permite desarrollar agentes locales con memoria entre rondas de recuperación.
- Evaluación y experimentación con activation steering: al ser un fine-tune por steering de Qwen4, resulta útil para estudiar cómo se comportan las modificaciones de activaciones en un MoE multimodal en producción local.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan Qwen4 original con Conductor BF16 (no con esta build MLX 8-bit). Se transcriben los resultados disponibles:

| Benchmark | Protocolo | Items | Esfuerzo | max_tokens | Qwen4 | Conductor BF16 |
|---|---|---|---:|---|---:|---:|
| AIME 2024+2025 | Integer, 30 por año | 60 | off | 32.768 | 55,00% | 63,33% |
| AIME 2024+2025 | Integer, 30 por año | 60 | low | 32.768 | 83,33% | 88,33% |
| AIME 2024+2025 | Integer, 30 por año | 60 | high | 32.768 | 88,33% | 90,00% |
| AIME 2024+2025 | Integer, 30 por año | 60 | xhigh | 32.768 | 88,33% | 83,33% |
| LiveCodeBench Lite | Hard sample, Python pass@1 | 32 | off | 32.768 | 9,38% | 12,50% |
| LiveCodeBench Lite | Hard sample, Python pass@1 | 32 | low | 32.768 | 25,00% | 28,12% |
| LiveCodeBench Lite | Hard sample, Python pass@1 | 32 | high | 32.768 | 21,88% | 25,00% |
| LiveCodeBench Lite | Hard sample, Python pass@1 | 32 | xhigh | 32.768 | 18,75% | 25,00% |
| LiveCodeBench Lite | All hard test5-6, Python pass@1 | 154 | low | 32.768 | 30,52% | 24,68% |
| BrowseComp-Plus | Shard 1, BM25, 6 rondas | 139 | off | 6.144 | 31,65% | 34,53% |
| BrowseComp-Plus | Shard 1, BM25, 6 rondas | 139 | low | 6.144 | 33,09% | 35,25% |

Notas de protocolo: en `xhigh`, Qwen4 agotó el límite de tokens en 23 de 32 problemas de código y Conductor en 21; los intentos sin terminar cuentan como fallo. En BrowseComp-Plus con `xhigh`, Qwen4 completó 59 de 139 respuestas y Conductor 68. Las pruebas con cuantizaciones se ejecutaron en vLLM con pesos decodificados a BF16 sobre CUDA. No hay benchmark específico de esta build MLX 8-bit en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 60,33 GB para la build MLX 8-bit; la build BF16 ocupa 113,65 GB y la MLX 4-bit 35,27 GB.
- VRAM/unificada estimada: el modelo requiere Apple silicon con memoria unificada suficiente para alojar los 60,33 GB de pesos más el overhead de inferencia; la model card menciona el *PLE SSD offload* de oMLX, que coloca la tabla de lookups en disco para reducir el uso de memoria.
- GPU recomendadas: la build MLX está pensada para Apple silicon; para GPUs NVIDIA/AMD el autor ofrece builds BF16 (Transformers, vLLM) y GGUF (llama.cpp).
- Cabida en GPU de consumo: no disponible un dato específico para esta build; la build MLX 4-bit (35,27 GB) y la GGUF Q4_K_M (37,11 GB) son las opciones más ligeras del catálogo.
- Despliegue: mlx-vlm con soporte Qwen4 (build de Neywa-Labs, requiere `tiktoken` y `xgrammar`) y oMLX (copiando el repositorio completo y manteniendo `tokenizer-compat/`); para GGUF, llama.cpp; para BF16, Transformers y vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño de pesos | Runtime | Contexto | Licencia | Estado en la fuente |
|---|---:|---|---|---|---|
| Conductor-2665-MLX-8bit (este) | 60,33 GB | Apple silicon (MLX) | No disponible | Apache 2.0 | Publicado |
| Conductor-2665 BF16 | 113,65 GB | Transformers, vLLM | No disponible | Apache 2.0 | Publicado |
| Conductor-2665 MLX 4-bit | 35,27 GB | Apple silicon (MLX) | No disponible | Apache 2.0 | Publicado |
| Conductor-2665 GGUF Q4_K_M | 37,11 GB | llama.cpp | No disponible | Apache 2.0 | Publicado |
| Qwen4-35B-A3B (base) | No disponible | No disponible | No disponible | No disponible | Referenciado en la model card |

Alternativas fuera del catálogo de Conductor: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden a los pesos BF16; no hay mediciones específicas de esta build MLX 8-bit y la cuantización puede degradar los resultados.
- En esfuerzo `xhigh`, el modelo agota con frecuencia el límite de tokens en problemas de código (21 de 32 en Conductor), lo que provoca fallos por truncamiento.
- En LiveCodeBench Lite con el conjunto completo de pruebas difíciles, Conductor BF16 obtiene 24,68% frente al 30,52% de Qwen4 original, es decir, el fine-tune empeora en ese protocolo.
- En AIME con `xhigh`, Conductor BF16 baja a 83,33% frente al 88,33% de Qwen4, mostrando que el ajuste no es uniformemente superior.
- Los idiomas soportados no están declarados; las capacidades multilingües no pueden garantizarse.
- No se detalla la longitud de contexto máxima ni el comportamiento ante prompts muy largos.
- Riesgo de alucinación: no hay datos específicos publicados; el uso en tareas de recuperación (BrowseComp-Plus) muestra precisiones en torno al 31-35%, lejos de un uso sin verificación.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen4-35B-A3B, no disponibles en la información proporcionada.
- Requiere builds específicas de mlx-vlm con soporte Qwen4, `tiktoken` y `xgrammar`; no funciona con versiones estándar sin esas dependencias. En oMLX hay que conservar el directorio `tokenizer-compat/`.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/strangecreator/Conductor-2665-MLX-8bit
- Modelo base BF16: https://huggingface.co/strangecreator/Conductor-2665
- Build MLX 4-bit: https://huggingface.co/strangecreator/Conductor-2665-MLX-4bit
- Repositorio GGUF: https://huggingface.co/strangecreator/Conductor-2665-GGUF
- GGUF Q8_0: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/Conductor-2665-Q8_0.gguf
- GGUF Q4_K_M: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/Conductor-2665-Q4_K_M.gguf
- Proyector de visión F16: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/mmproj-Conductor-2665-F16.gguf
- Qwen4-35B-A3B (modelo base original): https://huggingface.co/Qwen/Qwen4-35B-A3B
- mlx-vlm (build con soporte Qwen4): https://github.com/Neywa-Labs/mlx-vlm
- oMLX: https://github.com/jundot/omlx
- Benchmarks y recuentos exactos: https://huggingface.co/strangecreator/Conductor-2665-MLX-8bit/blob/main/benchmarks.json
