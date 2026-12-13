# philbert440/rh-embed-1-GGUF

## Resumen

rh-embed-1-GGUF es la colección de cuantizaciones en formato GGUF del modelo de embeddings philbert440/rh-embed-1, un embedder multimodal (texto y visión) de 752 millones de parámetros desarrollado por philbert440 y publicado bajo licencia Apache-2.0. Su función es convertir texto, fragmentos de código e imágenes en vectores densos normalizados para tareas de recuperación semántica, búsqueda y memoria de agentes. La versión GGUF permite ejecutar el modelo con llama.cpp en CPU, GPU y dispositivos de gama baja, algo relevante para desplegar sistemas RAG sin depender de infraestructura de datacenter.

El modelo emplea representaciones Matryoshka, de modo que un único vector de 1024 dimensiones puede truncarse a 512 dimensiones con pérdida mínima de calidad, lo que reduce el coste de almacenamiento e índice en bases vectoriales. Incluye además un proyector multimodal separado (mmproj) que añade capacidad de visión manteniendo congelados los pesos de texto, de forma que la cuantización del modelo principal no altera los embeddings textuales.

La relevancia de esta publicación está en la verificación de paridad coseno frente a la referencia PyTorch en FP32 para cada nivel de cuantización, con métricas publicadas por el autor, y en la disponibilidad de variantes desde FP16 hasta Q4_K_M en un rango de 1,52 GB a 535 MB, lo que facilita su integración en pipelines de recuperación con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) para embeddings; detalles internos no disponibles |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuración de ejemplo en llama-server con `-c 16384`) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M; proyector multimodal en F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 y variantes MLX 8-bit y 4-bit |
| Dimensiones de embedding | 1024 (truncable a 512 vía Matryoshka) |
| Pooling | last |
| Normalización | L2 (`--embd-normalize 2`) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del transformer (número de capas, cabezas de atención, dimensión oculta ni composición del dataset de entrenamiento). Lo que sí se documenta es que se trata de un modelo multimodal que combina un codificador de texto con un proyector de visión independiente (`rh-embed-1-mmproj-f16.gguf`, 205 MB), diseñado para producir embeddings conjuntos de texto e imagen. El proyector se mantiene en FP16 y congelado respecto al texto, de modo que la cuantización del modelo principal no introduce deriva en los embeddings textuales (drift documentado de 0,00000000).

El modelo incorpora representaciones Matryoshka, una técnica de entrenamiento que ordena la información en las primeras dimensiones del vector para permitir truncamientos progresivos (1024 → 512) sin reentrenamiento. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF, DPO o ajuste por pares contrastivos; el autor tampoco publica detalles sobre la función de pérdida ni sobre el proceso de alineación con instrucciones ("instructed queries").

## Capacidades

- Generación de embeddings de texto para recuperación semántica, búsqueda y clustering.
- Embeddings multimodales: procesa imágenes mediante el proyector mmproj y las proyecta al mismo espacio vectorial que el texto.
- Embeddings Matryoshka truncables a 512 dimensiones con paridad coseno superior a 0,986 incluso en Q4_K_M.
- Soporte de consultas con instrucción ("instructed queries") orientadas a memoria de agentes y recuperación de código.
- Codificación de fragmentos de código y pasajes de memoria de ingeniería, según la verificación del autor.
- Compatibilidad con endpoints (`endpoints_compatible`) para servir como API de embeddings.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar manuales y artículos en una base vectorial usando los vectores de 512 dimensiones para reducir el índice a la mitad con pérdida mínima, y consultar con lenguaje natural.
- Memoria de agentes: almacenar interacciones y observaciones pasadas como embeddings y recuperarlas por similitud en cada paso del agente, aprovechando el soporte de consultas con instrucción.
- Recuperación aumentada (RAG) en producción: desplegar el modelo con llama-server en modo embeddings (`--embeddings --pooling last`) y servirlo como microservicio con `-np 8` para concurrencia.
- Búsqueda de código en repositorios: indexar funciones y fragmentos y recuperar por descripción semántica; el autor verifica la preservación de pares top-1 en fragmentos de código.
- Búsqueda visual en catálogos: usar el proyector multimodal para indexar imágenes de producto y recuperarlas por texto o por imagen similar.
- Despliegue en edge o portátil: usar Q4_K_M (535 MB) en dispositivos con poca RAM para un motor de búsqueda local sin conexión.
- Deduplicación y clustering de documentos: calcular embeddings de grandes corpus y agrupar por similitud coseno para eliminar duplicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, MTEB, etc.) en la información disponible. El autor sí publica métricas de paridad coseno frente a la referencia PyTorch FP32 y latencias medidas en una V100:

| Cuantizacion | Tamano | Coseno 1024d (media / mín.) | Coseno 512d (media / mín.) | Latencia p50 (V100) |
|---|---|---|---|---|
| F16 | 1,52 GB | 1,000000 / 1,000000 | 1,000000 / 1,000000 | 9,30 ms (108,2 QPS) |
| Q8_0 | 812 MB | 0,999851 / 0,999802 | 0,999866 / 0,999797 | 14,73 ms |
| Q6_K | 630 MB | 0,998769 / 0,998072 | 0,998883 / 0,998157 | no disponible |
| Q5_K_M | 581 MB | 0,997189 / 0,996709 | 0,997555 / 0,996945 | no disponible |
| Q4_K_M | 535 MB | 0,989775 / 0,984630 | 0,990726 / 0,986193 | no disponible |

El autor indica que los tres pares top-1 de recuperación se preservan en todos los niveles de cuantización.

## Requisitos de hardware

- VRAM/RAM estimada: entre 535 MB (Q4_K_M) y 1,52 GB (F16) para los pesos; añadir unos 205 MB del proyector multimodal si se usa visión.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q8_0 con `-ngl 99`; el autor reporta mediciones en V100. Para mayor throughput, A100 o H100.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares; también funciona en CPU pura con llama.cpp.
- Despliegue: llama.cpp (`llama-server` con `--embeddings --pooling last`), llama-embedding; variantes MLX para Apple Silicon (8-bit y 4-bit); el modelo base en BF16 es compatible con SentenceTransformers.
- Throughput de referencia: 108,2 QPS en F16 sobre V100 con `-np 8`; 14,73 ms p50 en Q8_0.
- Contexto de servicio: el ejemplo del autor usa `-c 16384 -ub 4096 -b 4096`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con otros embedders (por ejemplo, familias BGE, E5 o GTE). La siguiente tabla recoge solo los datos verificables del propio modelo:

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| rh-embed-1-GGUF | 752 M | 16.384 | Sí (texto + visión) | Apache-2.0 | GGUF, safetensors, MLX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo exclusivamente en inglés según la model card; el rendimiento en castellano u otros idiomas no está verificado.
- No es un modelo generativo: no puede usarse para chat, razonamiento ni generación de código, solo para producir embeddings.
- El proyector multimodal está congelado y en F16; no se documenta su calidad en tareas de recuperación imagen-texto más allá de la paridad de texto.
- La cuantización Q4_K_M introduce una caída de paridad coseno de hasta 0,015 (mínimo 0,9846 en 1024d), aceptable para búsqueda aproximada pero no para aplicaciones que exijan similitud exacta.
- Riesgo de sesgos y alucinaciones en recuperación: al ser un embedder, los sesgos del corpus de entrenamiento se reflejan en los vecinos recuperados; no se documenta la composición del dataset.
- No se publican detalles de entrenamiento (tokens, dataset, método de alineación), lo que dificulta auditar el modelo.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la procedencia del modelo base y de los datos, no detallada.
- El repositorio tiene 0 likes y 844 descargas en el momento de la consulta; el proyecto es reciente (creado el 10 de diciembre de 2026) y con poca validación externa.
- El contexto de 16.384 tokens es la configuración de ejemplo del servidor, no necesariamente el máximo entrenado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/philbert440/rh-embed-1-GGUF
- Modelo base BF16 / SentenceTransformers: https://huggingface.co/philbert440/rh-embed-1
- Variante MLX 8-bit: https://huggingface.co/philbert440/rh-embed-1-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/philbert440/rh-embed-1-MLX-4bit
- Playground y documentación: https://rivethub.ai/rh-embed-1.html
- Space de demostración en CPU: https://huggingface.co/spaces/philbert440/rh-embed-1
- llama.cpp: https://github.com/ggml-org/llama.cpp
