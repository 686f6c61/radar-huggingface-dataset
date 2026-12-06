# Yauntyours/Qwen4-35B-A3B-Q4E

## Resumen

Qwen4-35B-A3B-Q4E es un checkpoint cuantizado del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba Cloud, y empaquetado por el usuario independiente Yauntyours para el motor de inferencia q4eng, escrito en C++/CUDA. Se trata de una cuantización nativa del motor, derivada de la release oficial en FP8, pensada para ejecutarse en entornos con 16 GB de VRAM y 32 GB de RAM, lo que permite desplegar un modelo MoE de gran tamano en hardware de consumo. El checkpoint no es cargable con `transformers`: requiere el motor q4eng para su ejecución.

La arquitectura subyacente es un transformer híbrido con mezcla de expertos (MoE) de 40 capas, organizadas en 10 bloques de 3 capas Gated DeltaNet más 1 capa de atención completa, con 4 vías de hyper-connections, inyección de n-gramas PLE en la capa 1 y una torre de visión de 27 capas. El modelo soporta entrada imagen-texto, lo que lo sitúa en la categoría de modelos multimodales con capacidad de razonamiento sobre imágenes.

La relevancia de este checkpoint reside en su estrategia de cuantización mixta: pesos lineales en INT8 por fila con bloques simétricos de 256 elementos (W8A16 en decodificación, W8A8 INT8 en prefill), expertos enrutados en INT4 empaquetados por pares de filas (256 expertos más 1 compartido, top-8), tabla PLE de n-gramas en FP8 paginada bajo demanda (20,48 GB) y embeddings, normas, convoluciones y visión en BF16 residentes en VRAM. El resultado es un paquete de aproximadamente 38 GB que cabe en una GPU de consumo de 16 GB gracias al streaming LRU de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas = 10 × (3 × Gated DeltaNet + 1 × full attention), hidden 2048, 4-way hyper-connections, PLE n-gram injection en capa 1, torre de visión de 27 capas |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, MoE top-8 de 256 expertos + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 per-row (lineales, bloques simétricos de 256 elementos), INT4 row-pair packed (expertos enrutados), FP8 (tabla PLE n-gram), BF16 (embeddings, normas, conv, visión) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | binario propietario Q4E (`core.bin`, `experts.bin`, `ngram.bin`, `meta.json`); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas Gated DeltaNet (un tipo de atención lineal con estado recurrente) con capas de atención completa en una proporción de 3:1, organizadas en 10 bloques de 4 capas. La dimensión oculta es 2048 y se aplican 4 vías de hyper-connections. La inyección de n-gramas PLE (probablemente "Positional Lexical Embedding" o similar) en la capa 1 constituye una innovación destacable, con una tabla de 20,48 GB en FP8 que se pagina bajo demanda. El modelo incorpora además una torre de visión de 27 capas para entrada imagen-texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El checkpoint Q4E es una cuantización del release oficial FP8, no un reentrenamiento: los pesos se transforman a precisiones mixtas según el componente. La cuantización de expertos en INT4 con empaquetado por pares de filas y stride fijo de 1.576.960 bytes permite el streaming LRU desde RAM/almacenamiento, lo que habilita la ejecución en GPUs con VRAM limitada.

## Capacidades

- Generación de texto y razonamiento multietapa, con arquitectura MoE que activa aproximadamente 3B parámetros por token.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de visión de 27 capas.
- Soporte de tool calling y function calling, con reutilización de prefijo KV para cargas de trabajo multiturno, según la model card.
- Capacidades multilingües limitadas a inglés y chino.
- Razonamiento agéntico y multiturno, favorecido por la reutilización de prefijo KV.
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible, aunque es esperable en un modelo de esta familia; se indica como no verificado.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistencia multimodal en local: el modelo puede procesar imágenes y texto en una GPU de consumo de 16 GB, adecuado para prototipado de aplicaciones de visión-lenguaje sin depender de la nube.
- Agentes con tool calling en producción: la reutilización de prefijo KV para cargas multiturno y la API compatible con OpenAI del motor q4eng facilitan integrar el modelo en pipelines de agentes que invocan funciones externas.
- Despliegue en estaciones de trabajo con VRAM limitada: con 16 GB de VRAM y 32 GB de RAM, el streaming LRU de expertos permite servir el modelo en equipos que no podrían alojar los 35B parámetros completos.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer información de capturas, formularios o diagramas combinados con texto en inglés o chino.
- Experimentación e investigación en cuantización: el formato Q4E con precisiones mixtas (INT8, INT4, FP8, BF16) sirve como banco de pruebas para estudiar el impacto de cada esquema en calidad y latencia.
- Servicio de chat multilingüe inglés-chino: para aplicaciones dirigidas a esos dos mercados, con contexto multiturno y reutilización de prefijo.
- Inferencia de baja latencia en RTX 5060 Ti: con decodificación de aproximadamente 29,8 tok/s y prefill de 750 tok/s en prompts de 2.793 tokens, es viable para asistentes interactivos en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de rendimiento del motor en una RTX 5060 Ti de 16 GB con caché de expertos de 8 GB:

| Metrica | Valor | Hardware |
|---|---|---|
| Decodificacion | ~29,8 tok/s | RTX 5060 Ti 16 GB, cache de expertos 8 GB |
| Prefill | ~750 tok/s (prompt de 2.793 tokens) | RTX 5060 Ti 16 GB, cache de expertos 8 GB |
| Reutilizacion de prefijo KV | Si, para cargas multiturno con tool calling | — |

## Requisitos de hardware

- VRAM estimada: 16 GB objetivo según la model card; los tensores no expertos (INT8 lineales, BF16 embeddings/normas/conv/visión) residen en VRAM, mientras que los expertos INT4 y la tabla PLE FP8 se paginan bajo demanda.
- RAM: 32 GB objetivo; la tabla PLE de n-gramas ocupa 20,48 GB y los expertos 16,15 GB, por lo que se requiere almacenamiento y RAM suficientes para el streaming.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida reportada); se espera compatibilidad con otras GPU de 16 GB o más, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: sí, al menos en RTX 5060 Ti 16 GB con caché de expertos de 8 GB.
- Opciones de despliegue: exclusivamente el motor q4eng (servidor `q4serve` con API compatible con OpenAI); no es cargable con `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación ~29,8 tok/s y prefill ~750 tok/s en el hardware medido; no se dispone de datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4E (este) | 35B totales, ~3B activos | no disponible | apache-2.0 | Q4E, solo q4eng | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | apache-2.0 | safetensors, transformers | Hugging Face oficial |
| Qwen4-35B-A3B-FP8 | 35B totales, ~3B activos | no disponible | apache-2.0 | FP8, safetensors | Hugging Face oficial |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada. La comparativa se limita a las variantes del propio modelo base.

## Limitaciones y advertencias

- No es cargable con `transformers`: requiere el motor q4eng y su compilación con CMake; esto limita la portabilidad y excluye ecosistemas como vLLM, llama.cpp u Ollama.
- Idiomas limitados a inglés y chino: no se declara soporte para castellano ni otros idiomas.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar la configuración upstream.
- Riesgo de alucinación: inherente a los modelos generativos; no se reportan evaluaciones de fidelidad en la información disponible.
- Sesgos conocidos: no se documentan en la model card; se desconoce la composición del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el checkpoint se distribuye "AS IS" sin garantías; además, el uso de marcas "Qwen" y "Qwen4" está restringido a describir origen y compatibilidad.
- Dependencia de caché de expertos: el rendimiento depende del tamano de la caché LRU (8 GB en la medición reportada); cachés menores degradarán el throughput.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; conviene verificar los checksums SHA256 antes de su uso en producción.
- La cuantización INT4 de expertos y FP8 de la tabla PLE puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones comparativas.

## Enlaces

- Checkpoint Q4E: https://huggingface.co/Yauntyours/Qwen4-35B-A3B-Q4E
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor q4eng: https://github.com/yauntyour/q4eng
- Checksums: https://huggingface.co/Yauntyours/Qwen4-35B-A3B-Q4E/blob/main/SHA256SUMS
