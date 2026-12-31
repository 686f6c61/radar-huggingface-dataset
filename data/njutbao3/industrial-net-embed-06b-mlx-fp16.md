# njutbao3/industrial-net-embed-06b-mlx-fp16

## Resumen

Industrial Network Embedding 0.6B — MLX FP16 es un modelo de embeddings especializado en documentación técnica de redes industriales, desarrollado por el usuario njutbao3 y disponible en Hugging Face con licencia Apache-2.0. Se trata de un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-Embedding-0.6B, orientado a recuperación de información y búsqueda semántica en dominios de networking industrial, con soporte bilingüe chino-inglés y capacidades específicas de recuperación cruzada ZH→EN. La arquitectura base es de tipo transformer con embedding de 1024 dimensiones (MRL: 1024, 512 y 256).

El modelo se ha entrenado sobre un corpus 100% público compuesto por datasheets y documentación oficial de fabricantes como Moxa, Hirschmann, Westermo, Kyland, 3onedata y MRD, combinado con datasets públicos de recuperación general (C-MTEB/DuRetrieval y sentence-transformers/natural-questions). Se distribuye en formato MLX FP16 sin pérdida, con un vocabulario podado de 151.643 a 50.176 tokens, y está pensado para ejecución en Apple Silicon.

Su relevancia radica en la especialización vertical: frente al modelo base Qwen3-Embedding-0.6B, mejora de forma sustancial las métricas de recuperación en consultas de redes industriales (por ejemplo, R@1 en chino pasa de 0,2920 a 0,6018; en inglés de 0,2050 a 0,6087), lo que lo hace directamente aplicable a sistemas RAG y motores de búsqueda técnica en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-Embedding-0.6B) |
| Parametros totales | No disponible (modelo base de 0,6B; el modelo card no declara el recuento explícito) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; la implementación de ejemplo trunca a 320 tokens |
| Tipos de cuantizacion | FP16 (publicado); existe variante cuantizada 8-bit `g=64` publicada como `njutbao3/industrial-net-embed-06b-mlx-8bit` (~500,28 MiB) |
| Idiomas soportados | Chino (zh), inglés (en), y recuperación cruzada ZH→EN |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, fp16) |
| Dimensiones de embedding | 1024 (MRL: 1024, 512, 256) |
| Vocabulario | 50.176 tokens (podado desde 151.643, -66,91%) |
| Pooling | Left-padding + add_eos_token + LAST token pooling + normalización L2 |
| Tamano del repositorio | ~939,90 MiB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-0.6B, un transformer encoder con embedding de 1024 dimensiones y soporte de Matryoshka Representation Learning (MRL) en dimensiones 1024, 512 y 256. Sobre esta base se ha realizado un ajuste fino supervisado combinado con destilación offline (soft-score distillation) desde `mlx-community/Qwen3-Embedding-4B-4bit-DWQ`, usando 2.400 pares prioritarios de consultas en chino, recuperación cruzada y pares de competidores.

El corpus de entrenamiento es 100% público: 3.400 documentos auditados (24,18 millones de caracteres; 2.057 en inglés, 1.343 en chino, 0 en ruso), con una mezcla final de 7.200 pares (5.400 de dominio, incluyendo 2.299 pares de competidores y 503 pares paralelos Moxa ZH↔EN, más 1.800 pares generales de Hugging Face, un 25,0%). La proporción de consultas en chino en el entrenamiento es del 73,7%.

Una innovación destacable es la poda de vocabulario Byte-Level BPE de 151.643 a 50.176 tokens (-66,91%, con 45.068 merges conservados), verificada con `unk_hits=0`, `roundtrip_fail=0` y una ratio de fertilidad de 1,0792x. Los 26 tokens especiales/añadidos se remapearon correctamente (por ejemplo, `<|endoftext|>` a 50150 y `<|im_end|>` a 50152) sin IDs fuera de rango. El modelo emplea una instrucción de prefijo de consulta específica para tareas de redes industriales.

## Capacidades

- Generación de embeddings de texto para extracción de características (`feature-extraction`), orientada a recuperación de información y búsqueda semántica.
- Búsqueda semántica bilingüe chino-inglés y recuperación cruzada ZH→EN sobre documentación técnica.
- Recuperación sobre datasheets, especificaciones técnicas y documentación oficial de fabricantes de redes industriales.
- Soporte de Matryoshka Representation Learning (MRL) para embeddings reducidos a 512 y 256 dimensiones.
- No soporta tool calling, function calling ni agentes: es un modelo de embeddings, no generativo.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada a chino e inglés (el corpus de entrenamiento no incluye ruso ni otros idiomas).
- Diseñado para ejecución en Apple Silicon mediante la librería MLX.

## Casos de uso

- **Búsqueda técnica en catálogos de fabricantes**: indexar datasheets de Moxa, Hirschmann, Kyland o Westermo y recuperar el producto más relevante ante una consulta como "switch PoE+ para ferrocarril EN 50155". El modelo supera al base en R@1 de 0,2920 a 0,6018 en chino.
- **Sistemas RAG sobre documentación industrial**: generar embeddings de manuales y fichas técnicas para alimentar un pipeline de generación aumentada por recuperación en asistentes de ingeniería.
- **Soporte técnico bilingüe**: permitir que una consulta en chino recupere documentación en inglés (recuperación cruzada ZH→EN), útil en equipos con documentación mixta.
- **Deduplicación y clustering de documentos técnicos**: agrupar datasheets y manuales por similitud semántica para mantener ordenado un repositorio documental.
- **Motor de recomendación de productos de red**: ordenar productos por similitud semántica a las especificaciones que busca un ingeniero (por ejemplo, temperatura de operación, conectores M12, certificaciones ferroviarias).
- **Evaluación de competidores**: los pares de competidores incluidos en entrenamiento permiten comparar especificaciones entre fabricantes para análisis de mercado.
- **Indexación multilingüe con embeddings compactos**: usar variantes MRL de 512 o 256 dimensiones para reducir memoria y latencia en búsqueda a gran escala.

## Benchmarks y rendimiento

Evaluación retenida en 4 vías (zh=113, en=161, zh2en=90, all=364, con un corpus de 2.412 fragmentos):

| Modelo | ZH R@1 | ZH R@5 | ZH MRR@10 | EN R@1 | EN R@5 | EN MRR@10 | ZH→EN R@1 | ZH→EN R@5 | ZH→EN MRR@10 | ALL R@1 | ALL R@5 | ALL MRR@10 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Base Qwen3-Embedding-0.6B | 0,2920 | 0,5575 | 0,4048 | 0,2050 | 0,5093 | 0,3415 | 0,1333 | 0,3444 | 0,2232 | 0,2143 | 0,4835 | 0,3319 |
| Fine-tuned HF FP16 (Pruned 50K) | 0,6018 | 0,7965 | 0,6833 | 0,6087 | 0,8944 | 0,7345 | 0,1889 | 0,2667 | 0,2362 | 0,5027 | 0,7088 | 0,5954 |
| MLX FP16 (Pruned 50K) | 0,6018 | 0,7965 | 0,6833 | 0,6087 | 0,8944 | 0,7345 | 0,1889 | 0,2667 | 0,2362 | 0,5027 | 0,7088 | 0,5954 |
| MLX 8-bit g=64 (Pruned 50K) | 0,5929 | 0,7965 | 0,6745 | 0,6087 | 0,8944 | 0,7340 | 0,1889 | 0,2556 | 0,2351 | 0,5000 | 0,7060 | 0,5922 |

Los resultados MLX FP16 son idénticos a los de la versión HF FP16. La variante 8-bit mantiene una similitud coseno de 0,999734 respecto a FP16.

## Requisitos de hardware

- **VRAM/tamaño**: la versión FP16 ocupa ~939,90 MiB en disco; la variante 8-bit `g=64` ocupa ~500,28 MiB. Los requisitos de memoria unificada en Apple Silicon serían del orden de 1 GiB para FP16 y ~0,5 GiB para 8-bit.
- **GPU recomendadas**: el modelo está exportado en MLX, por lo que el entorno objetivo son Apple Silicon (chips M1/M2/M3/M4 con memoria unificada). No se distribuyen pesos para CUDA, por lo que su uso en GPU NVIDIA no está documentado en la información disponible.
- **GPU consumer**: cabe holgadamente en cualquier Mac con Apple Silicon; en el espacio consumer de Apple, incluso los modelos de gama base (8 GB de memoria unificada) son suficientes.
- **Opciones de despliegue**: MLX (`mlx`, `mlx_lm`) para Apple Silicon. La model card solo documenta el flujo con MLX; no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ALL R@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-Embedding-0.6B (base) | 0,6B | No disponible | 0,2143 | Apache-2.0 | Hugging Face |
| Industrial Network Embedding 0.6B MLX FP16 | 0,6B (base) | No disponible (ejemplo a 320 tokens) | 0,5027 | Apache-2.0 | Hugging Face (MLX) |
| Qwen3-Embedding-4B (modelo teacher, DWQ 4-bit) | 4B | No disponible | No disponible | No disponible | mlx-community |

El modelo especializado multiplica por más de 2,3 veces el R@1 global del base (0,2143 → 0,5027) en el dominio evaluado. No se han encontrado en la información disponible otros modelos de embeddings específicos de redes industriales para comparar directamente.

## Limitaciones y advertencias

- **Idiomas limitados**: solo entrenado y evaluado en chino e inglés (0 documentos en ruso). El rendimiento en otros idiomas no está garantizado.
- **Rendimiento en recuperación cruzada ZH→EN limitado**: aunque mejora frente al base, el R@1 de ZH→EN es de solo 0,1889 (frente a 0,1333 del base), muy por debajo de las métricas monolingües.
- **Sin contexto documentado**: la model card no especifica la longitud máxima de contexto; la implementación de ejemplo trunca a 320 tokens, por lo que fragmentos más largos requerirán chunking.
- **Modelo no generativo**: no produce texto ni razonamiento; su uso se limita a extracción de características y búsqueda semántica.
- **Riesgo de alucinación de similitud**: como cualquier modelo de embeddings, puede producir altas puntuaciones de similitud entre documentos no relevantes, especialmente fuera del dominio de entrenamiento.
- **Sesgos de dominio**: altamente sesgado al dominio de redes industriales; en consultas generales fuera de ese dominio probablemente rinda peor que el modelo base.
- **Dependencia de MLX**: los pesos publicados son MLX; no hay conversión documentada a otros frameworks (PyTorch/CUDA/ONNX), lo que limita el despliegue en entornos no Apple.
- **Licencia**: Apache-2.0, heredada del modelo base, permite uso comercial con atribución. Se recomienda revisar la licencia del modelo base Qwen3-Embedding-0.6B.
- **Repositorio de nicho**: 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/njutbao3/industrial-net-embed-06b-mlx-fp16
- Variante 8-bit: `njutbao3/industrial-net-embed-06b-mlx-8bit` (disponible en el mismo perfil de Hugging Face)
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo teacher (DWQ 4-bit): `mlx-community/Qwen3-Embedding-4B-4bit-DWQ`
- Datasets de entrenamiento citados: `C-MTEB/DuRetrieval`, `sentence-transformers/natural-questions`
- Fuentes documentales citadas: `www.moxa.com`, `www.moxa.com.cn`, `www.doc.hirschmann.com`, `www.kyland.com.cn`, `www.kyland.com`
