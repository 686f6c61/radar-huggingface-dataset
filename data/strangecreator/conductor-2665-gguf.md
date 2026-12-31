# strangecreator/Conductor-2665-GGUF

## Resumen
Conductor-2665 es un ajuste fino directo de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el usuario strangecreator. El modelo emplea una técnica de ajuste denominada "preference-based activation steering" (direccionamiento de activaciones basado en preferencias), orientada a mejorar el rendimiento en razonamiento, matemáticas y programación sin reentrenar los pesos originales desde cero. Los pesos completos suman 55.518.065.792 parámetros (aproximadamente 55,5 mil millones).

Esta ficha corresponde a la versión cuantizada en formato GGUF del modelo, publicada para su ejecución con llama.cpp en hardware de consumo y servidores. Incluye dos cuantizaciones (Q8_0 y Q4_K_M) y un proyector de visión F16 para tareas image-text-to-text, ya que el modelo base Qwen4-35B-A3B es multimodal. La licencia es Apache 2.0 y el repositorio ocupa 97,5 GB, con más de 2.600 descargas en los primeros días desde su publicación el 28 de diciembre de 2026.

Su relevancia radica en que ofrece una alternativa cuantizada de un modelo MoE multimodal de gran tamaño con soporte de razonamiento multi-nivel ("effort" configurable), comparable en latencia a modelos densos mucho más pequeños gracias a la activación parcial de expertos, y con mejoras medidas frente al modelo original en varios benchmarks de matemáticas y recuperación de información.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4-35B-A3B, con activación steering aplicado en capas 14–27 |
| Parámetros totales | 55.518.065.792 (≈ 55,5 mil millones) |
| Parámetros activos | no disponible (la model card indica "35B-A3B" en el nombre del base, pero no se confirma el número exacto de parámetros activos) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 8192`; no se especifica el máximo) |
| Tipos de cuantización | GGUF Q8_0 y Q4_K_M; también existen MLX 8-bit, MLX 4-bit y BF16 en otros repositorios |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión F16 en GGUF separado |
| Repositorio base | strangecreator/Conductor-2665 (BF16) |
| Tamaño del repositorio | 97,5 GB |
| Proyector de visión | mmproj-Conductor-2665-F16.gguf (0,90 GB) |

## Arquitectura y entrenamiento
El modelo se basa en Qwen4-35B-A3B, una arquitectura MoE multimodal (pipeline image-text-to-text) que combina un codificador visual con un modelo de lenguaje de mezcla de expertos. Sobre esta base, strangecreator aplica un ajuste fino mediante "preference-based activation steering": en lugar de reentrenar todos los pesos, se modifican las activaciones internas en las capas 14 a 27 (según la imagen de portada del repositorio) para alinear el comportamiento del modelo con preferencias humanas medidas en tareas de razonamiento y código.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni del uso de RLHF o DPO clásicos; el método de steering por preferencias sustituye o complementa estos enfoques. El modelo original Qwen4-35B-A3B incorpora un modo de razonamiento configurable por niveles de esfuerzo ("off", "low", "high", "xhigh"), que el ajuste preserva y sobre el cual se han medido las mejoras.

## Capacidades
- Generación de texto conversacional y razonamiento multi-nivel, con control del esfuerzo de razonamiento mediante configuración (`off`, `low`, `high`, `xhigh`).
- Resolución de problemas matemáticos complejos (AIME 2024 y 2025) con mejoras sustanciales respecto al modelo base.
- Generación de código Python y resolución de problemas de programación de competición (LiveCodeBench Lite).
- Capacidades multimodales de imagen a texto (image-text-to-text), mediante el proyector `mmproj-Conductor-2665-F16.gguf`.
- Recuperación de información y búsqueda multi-turno (evaluado en BrowseComp-Plus con 6 rondas de BM25 sobre más de 100.000 documentos).
- Soporte de tool calling y function calling (presencia del check de recuperación BFCL en los benchmarks de la model card).
- Capacidades de agente y razonamiento multi-paso (el modo de esfuerzo alto permite cadenas de razonamiento extensas, hasta 32.768 tokens de `max_tokens`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- **Atención al cliente multimodal**: el modelo puede recibir imágenes (capturas de pantalla, fotos de productos) junto con texto de consulta gracias al proyector de visión, y mantener conversaciones multi-turno con un contexto de al menos 8.192 tokens (valor usado en el ejemplo oficial).
- **Resolución de problemas matemáticos en producción educativa**: para generar soluciones paso a paso de problemas competitivos (nivel AIME) con el modo de esfuerzo `low` o `high`, donde Conductor obtiene entre 88 % y 90 % de precisión en AIME, lo que lo hace adecuado para tutores automáticos y corrección asistida.
- **Generación de código Python en pipelines de CI/CD**: el modelo resuelve problemas de programación con soluciones que deben pasar todos los tests (protocolo LiveCodeBench), por lo que puede integrarse como generador de parches o candidatos de prueba en herramientas de revisión automática de código.
- **Sistemas de búsqueda y agentes RAG**: en tareas de recuperación multi-turno sobre corpus locales (6 rondas de BM25), obtiene resultados superiores al base en BrowseComp-Plus (35,25 % frente a 33,09 % en esfuerzo `low`), lo que lo hace viable como agente de búsqueda documental con tool calling.
- **Ejecución local en estaciones de trabajo de consumo**: la cuantización Q4_K_M (37,11 GB) permite ejecutar un modelo de 55,5 B parámetros MoE en una única GPU de 48 GB o en un Mac con Apple Silicon vía MLX (versión 4-bit de 35,27 GB), sin necesidad de clústeres.
- **Despliegue en servidores con llama.cpp o vLLM**: la versión Q8_0 (59,51 GB) proporciona casi pérdida cero de precisión y puede servirse con llama.cpp o, en el caso del BF16, con vLLM en CUDA, lo que facilita entornos de inferencia de baja latencia con mayor precisión que Q4.
- **Análisis de documentos con imágenes**: al ser un modelo image-text-to-text, puede procesar facturas, formularios escaneados o diagramas técnicos y responder preguntas sobre su contenido en una sesión conversacional.

## Benchmarks y rendimiento

La model card proporciona resultados comparando Qwen4 (modelo original) y Conductor-2665 en BF16, con una única generación greedy por pregunta y `max_tokens` de 32.768 en matemáticas y código, y 6.144 en búsqueda.

### Matemáticas y programación (effort variable)

| Benchmark | Protocolo | Ítems | Espfuerzo | Qwen4 | Conductor BF16 |
|---|---|---:|---|---:|---:|
| AIME 2024+2025 | Integer · 30/año | 60 | off | 55,00 % | 63,33 % |
| AIME 2024+2025 | Integer · 30/año | 60 | low | 83,33 % | 88,33 % |
| AIME 2024+2025 | Integer · 30/año | 60 | high | 88,33 % | 90,00 % |
| AIME 2024+2025 | Integer · 30/año | 60 | xhigh | 88,33 % | 83,33 % |
| LiveCodeBench Lite | Hard sample · Python pass@1 | 32 | off | 9,38 % | 12,50 % |
| LiveCodeBench Lite | Hard sample · Python pass@1 | 32 | low | 25,00 % | 28,12 % |
| LiveCodeBench Lite | Hard sample · Python pass@1 | 32 | high | 21,88 % | 25,00 % |
| LiveCodeBench Lite | Hard sample · Python pass@1 | 32 | xhigh | 18,75 % | 25,00 % |
| LiveCodeBench Lite | All hard test5–6 · Python pass@1 | 154 | low | 30,52 % | 24,68 % |

Observación: en LiveCodeBench con todos los problemas duros (154 ítems), Conductor queda por debajo del base (24,68 % frente a 30,52 %), lo que indica que la mejora no es uniforme.

### Búsqueda y memoria

| Benchmark | Protocolo | Ítems | Esfuerzo | Qwen4 | Conductor BF16 |
|---|---|---:|---|---:|---:|
| BrowseComp-Plus | Shard 1 · BM25 · 6 rondas | 139 | off | 31,65 % | 34,53 % |
| BrowseComp-Plus | Shard 1 · BM25 · 6 rondas | 139 | low | 33,09 % | 35,25 % |

Datos adicionales de la model card: a esfuerzo `xhigh`, Qwen4 finalizó 59 de 139 respuestas y Conductor 68; las respuestas sin terminar cuentan como fallo.

No se han publicado resultados de la cuantización GGUF Q8_0 o Q4_K_M en los datos proporcionados; los números de la tabla corresponden a pesos BF16.

## Requisitos de hardware
- **VRAM estimada**: Q4_K_M requiere aproximadamente 37,11 GB de tamaño de pesos, por lo que necesita al menos 40–48 GB de VRAM; Q8_0 ocupa 59,51 GB, por lo que se necesitan 64 GB o más; el proyector de visión añade 0,90 GB.
- **GPU recomendadas**: para Q8_0, GPU con 80 GB (A100, H100) o configuraciones multi-GPU; para Q4_K_M, A100 40 GB no alcanza, se recomienda A100 80 GB, A6000 48 GB o RTX 6000 Ada 48 GB; en Apple Silicon, las versiones MLX (8-bit: 60,33 GB; 4-bit: 35,27 GB) funcionan en equipos con 64–128 GB de memoria unificada.
- **¿Cabe en GPU de consumo?**: la cuantización Q4_K_M (37,11 GB) no cabe en tarjetas de 24 GB como la RTX 4090 ni en la RTX 3090; requiere al menos 48 GB (por ejemplo, RTX 6000 Ada) o descarga parcial a CPU. No se dispone de cuantizaciones de menor tamaño (Q2, Q3) en el repositorio.
- **Opciones de despliegue**: llama.cpp (requiere build con soporte de Qwen4, concreto el commit indicado en la model card), vLLM en CUDA para los pesos BF16, MLX para Apple Silicon y transformers para el modelo base BF16.
- **Latencia y throughput**: no disponibles en la información proporcionada. El ejemplo oficial lanza llama-cli con `-c 8192`; no se documentan valores de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conductor-2665-GGUF | 55,5 B (MoE) | no disponible | Mejoras menores frente a Qwen4 en AIME y BrowseComp; retroceso en LiveCodeBench completo | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | no disponible (nombre sugiere 35 B con ~3 B activos) | no disponible | Referencia de comparación; mejor en LiveCodeBench completo (30,52 % vs 24,68 %) | no disponible en los datos | pesos originales en Hugging Face |
| Conductor-2665 (BF16) | 55,5 B (MoE) | no disponible | Igual a los resultados de la tabla BF16 (63,33 % en AIME off, 90,00 % en high) | Apache 2.0 | safetensors/Transformers y vLLM |
| Conductor-2665-MLX 4-bit | 55,5 B (MoE) | no disponible | 35,27 GB de pesos; sin benchmarks publicados | Apache 2.0 | Apple Silicon |

No se han proporcionado datos de otros modelos de la misma categoría (por ejemplo, Mixtral, DeepSeek u otros MoE de ~50 B) para construir una comparativa externa; los únicos modelos comparables documentados son las variantes del propio Conductor y su base Qwen4.

## Limitaciones y advertencias
- **Mejora no uniforme**: en LiveCodeBench con el conjunto completo de problemas duros (154 ítems), Conductor rinde peor que Qwen4 (24,68 % frente a 30,52 %), y en AIME con esfuerzo `xhigh` también retrocede (83,33 % frente a 88,33 %). No conviene asumir que el ajuste mejora todas las tareas.
- **Estrechamiento de la distribución**: el ajuste por steering puede inducir alucinaciones o degradar tareas fuera del dominio entrenado; solo se han publicado benchmarks de matemáticas, código y búsqueda.
- **Riesgo de alucinación**: como en todos los modelos de este tamaño sin datos de calibración, especialmente en modos de razonamiento extenso (xhigh) donde el modelo agota el límite de tokens (23 de 32 y 21 de 32 problemas sin finalizar en el conjunto de 32 problemas de código).
- **Contexto no documentado**: la longitud máxima de contexto no se indica; el ejemplo usa 8.192 tokens, y usarlo más allá de ese valor no está validado por el autor.
- **Idiomas no documentados**: no se especifican los idiomas soportados, por lo que el uso en castellano no está garantizado.
- **Requisitos de hardware elevados**: incluso Q4_K_M exige más de 37 GB de pesos, lo que excluye GPU de consumo de 24 GB y requiere Apple Silicon de gran capacidad o GPU profesional.
- **Dependencia de una build concreta de llama.cpp**: la model card remite a un commit específico con soporte de Qwen4; versiones estándar de llama.cpp pueden no cargar los pesos correctamente.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia no especificada en los datos, cuya compatibilidad debería verificarse antes de producción.
- **Repositorio reciente**: publicado el 28 de diciembre de 2026 con solo 1 "like" y 2.640 descargas; no existe validación independiente de terceros.

## Enlaces
- Modelo GGUF en Hugging Face: https://huggingface.co/strangecreator/Conductor-2665-GGUF
- Modelo base BF16: https://huggingface.co/strangecreator/Conductor-2665
- Versión MLX 8-bit: https://huggingface.co/strangecreator/Conductor-2665-MLX-8bit
- Versión MLX 4-bit: https://huggingface.co/strangecreator/Conductor-2665-MLX-4bit
- Archivo Q8_0: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/Conductor-2665-Q8_0.gguf
- Archivo Q4_K_M: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/Conductor-2665-Q4_K_M.gguf
- Proyector de visión F16: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/mmproj-Conductor-2665-F16.gguf
- Qwen4-35B-A3B (upstream): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/tree/e87e6459b5c1c7cb0e4262b47b70b84c98eb032c
- Datos de benchmarks exactos (JSON): https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/benchmarks.json
- Dataset AIME 2024: https://huggingface.co/datasets/HuggingFaceH4/aime_2024
- Dataset AIME 2025: https://huggingface.co/datasets/math-ai/aime25
- Dataset LiveCodeBench Lite: https://huggingface.co/datasets/livecodebench/code_generation_lite/tree/0fe84c3912ea0c4d4a78037083943e8f0c4dd505
- Dataset BrowseComp-Plus: https://huggingface.co/datasets/Tevatron/browsecomp-plus/tree/144cff8e35b5eaef7e526346aa60774a9deb941f
- Corpus de BrowseComp-Plus: https://huggingface.co/datasets/Tevatron/browsecomp-plus-corpus/tree/b27b02bc3e45511b8b82a13e6f90ce761df726f6
- Juez Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
