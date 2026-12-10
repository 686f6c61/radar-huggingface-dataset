# tencent/WeMM-Embedding-4B-GGUF

## Resumen

WeMM-Embedding-4B-GGUF es la versión cuantizada en formato GGUF del modelo de embeddings multimodales WeMM-Embedding-4B de Tencent. Se trata de un encoder basado en la arquitectura Qwen3.5 que acepta texto, imágenes, vídeos y documentos visuales renderizados como imagen, ya sea de forma individual o en entradas intercaladas, y devuelve un embedding de 2.560 dimensiones normalizado en L2. El paquete GGUF incluye el modelo de lenguaje cuantizado (Q4_K_M, Q6_K o Q8_0), la torre visual en BF16 y el proyector visual en F16, junto con el código de inferencia en Python y C++ nativo.

El modelo está pensado para tareas de recuperación y búsqueda multimodal (retrieval, RAG multimodal, búsqueda semántica sobre vídeo e imagen), no para generación de texto. Su principal atractivo es que permite ejecutar un encoder multimodal de 4.200 millones de parámetros en hardware de consumo mediante llama.cpp, manteniendo una alineación numérica muy alta con la referencia BF16 original. Soporta Matryoshka Representation Learning (MRL), lo que permite truncar el embedding a 64, 128, 256, 512 o 1.024 dimensiones sin reentrenar.

La relevancia actual radica en la escasez de encoders multimodales abiertos que cubran texto, imagen y vídeo de forma conjunta y que además puedan desplegarse localmente con cuantización. La licencia declarada es Apache 2.0 según la model card, aunque el campo de licencia del repositorio aparece como "other", lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder basado en Qwen3.5, con torre visual y proyector multimodal |
| Parametros totales | 4.205.131.776 (dato de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor de `context` en el ejemplo de Python del runtime) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (capas de lenguaje); BF16 (torre visual y normalizacion); F16 (proyector visual) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 (segun la model card); el campo `license` del repo indica "other" |
| Formato de pesos | GGUF (lenguaje y proyector), safetensors (torre visual BF16) |
| Dimension del embedding | 2.560 (MRL: 64, 128, 256, 512, 1024, 2560) |
| Pooling | LAST pooling sobre el token `` |
| Tamano del repo | 18,7 GB |

## Arquitectura y entrenamiento

El modelo es un encoder multimodal construido sobre Qwen3.5. La pila de lenguaje procesa los tokens textuales y las proyecciones visuales, mientras que una torre visual independiente (en BF16) extrae características de imágenes, vídeos y documentos renderizados. Un proyector multimodal (F16 en la variante GGUF) alinea el espacio visual con el del lenguaje. La salida se obtiene tomando el estado oculto del token `` final, aplicando pooling LAST y normalizando en L2.

El proceso de cuantización del paquete GGUF es selectivo: cuantiza las capas FFN del lenguaje, pero mantiene en BF16 la atención, las proyecciones GDN y la tabla de tokens, y omite la cabeza generativa de salida. Cada GGUF de lenguaje incluye el vocabulario BPE y los metadatos de pooling LAST. El runtime combina el frontend Python (procesador original de Hugging Face y torre visual BF16) con un worker de llama.cpp que ejecuta las capas de lenguaje cuantizadas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no aparecen en la model card ni en los resultados de búsqueda. La innovación técnica destacable es la combinación de MRL con cuantización GGUF selectiva y un runner nativo en C++ sin dependencias de Python.

## Capacidades

- Generación de embeddings de texto, imagen, vídeo y documentos visuales renderizados como imagen.
- Acepta entradas intercaladas (texto + imagen + vídeo) en un mismo mensaje, respetando el orden.
- Embeddings Matryoshka (MRL) truncables a 64, 128, 256, 512, 1024 y 2560 dimensiones.
- Pooling LAST con normalización L2 sobre el token ``.
- Soporte de inferencia en CPU y GPU (CUDA mediante `-DGGML_CUDA=ON` y `--gpu-layers`).
- Runner nativo en C++ sin dependencias de Python, además del frontend Python.
- Procesamiento por lotes: el runner nativo acepta un array JSON de peticiones y devuelve resultados en orden.
- Idiomas: chino e inglés.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales.

## Casos de uso

- Búsqueda semántica multimodal: indexar un corpus de imágenes, vídeos y textos con embeddings de 2.560 dimensiones y recuperar por similitud coseno; el soporte de entradas intercaladas permite consultas como "imagen + texto descriptivo".
- RAG multimodal: usar el embedding de documentos visuales (PDF renderizados, capturas, diapositivas) como paso de recuperación antes de pasar el contexto a un LLM generativo.
- Detección de duplicados y near-duplicates en vídeo: comparar embeddings truncados a 256 dimensiones para un filtrado rápido y barato, y refinar con la dimensión completa.
- Clasificación y clustering de contenido visual: agrupar imágenes o fotogramas por similitud semántica sin entrenar un clasificador específico.
- Moderación de contenido asistida: generar embeddings de imágenes y vídeos para comparar contra un conjunto de referencia de contenido no deseado.
- Búsqueda en aplicaciones de vídeo bajo demanda: indexar fotogramas y descripciones para búsqueda por lenguaje natural en catálogos de vídeo.
- Despliegue en edge o en máquinas sin GPU: la variante Q4_K_M con llama.cpp en CPU permite generar embeddings multimodales en entornos sin acelerador.
- Sistemas de recomendación: representar ítems multimodales (imagen de producto, vídeo promocional, ficha de texto) en un espacio común para calcular similitud usuario-ítem.

## Benchmarks y rendimiento

La model card incluye una evaluación de alineación entre la variante GGUF y la referencia HF BF16, pero la tabla está truncada en la información disponible y no se muestran los valores numéricos de coseno. Los datos cualitativos disponibles son:

| Metrica | Resultado |
|---|---|
| Coincidencia de token IDs y posiciones RoPE multimodales | 6/6 entradas (texto, imagen, vídeo) |
| Coseno medio (embedding completo) | no disponible (tabla truncada) |
| Coseno mínimo (embedding completo) | no disponible (tabla truncada) |
| Coseno mínimo en dimensiones MRL | no disponible (tabla truncada) |
| Benchmarks estandar (MMLU, HumanEval, etc.) | no aplicables (modelo de embeddings, no generativo) |

No se han publicado resultados de benchmarks de recuperación (MTEB, MMEB u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante Q4_K_M es la más ligera del paquete; el repositorio completo ocupa 18,7 GB, pero solo se carga una variante de lenguaje a la vez más la torre visual BF16 y el proyector F16.
- GPU recomendadas: A100 o H100 para máximo throughput; RTX 4090 (24 GB) para las variantes Q6_K y Q8_0 con offload completo de capas (`--gpu-layers 99`); RTX 3090 o RTX 4080 para Q4_K_M.
- GPU de consumo: sí, cabe en GPUs consumer de 16-24 GB con las variantes Q4_K_M y Q6_K; la torre visual en BF16 añade consumo adicional.
- CPU: el runner nativo funciona sin GPU; se recomienda FFmpeg instalado para vídeo local.
- Opciones de despliegue: llama.cpp (runner nativo `wemm-native-embed` y worker `wemm-gguf-embed`), frontend Python incluido en `runtime/`, con CMake y compilador C++17. No se menciona soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-4B-GGUF | 4,2 B | 8.192 | texto, imagen, vídeo | Apache 2.0 (a verificar) | GGUF + safetensors |
| WeMM-Embedding-4B (BF16) | 4,2 B | 8.192 | texto, imagen, vídeo | Apache 2.0 (a verificar) | safetensors |
| Alternativas multimodales abiertas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros encoders multimodales en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Solo soporta chino e inglés; el rendimiento en otros idiomas no está documentado.
- No es un modelo generativo: no puede producir texto, solo embeddings.
- Riesgo de alucinación no aplicable directamente, pero sí riesgo de embeddings poco representativos en dominios fuera de la distribución de entrenamiento (no documentada).
- La licencia aparece como "other" en el campo del repositorio y como "apache-2.0" en la model card; es imprescindible verificar el archivo LICENSE antes de uso comercial.
- El contexto de 8.192 tokens limita la longitud de vídeos y documentos procesables en una sola pasada; los vídeos largos requerirán segmentación.
- La evaluación de alineación GGUF vs BF16 se basa en solo 6 entradas fijas, lo que es una muestra reducida.
- El runtime requiere compilación con CMake y compilador C++17; no es un despliegue plug-and-play.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-4B-GGUF
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Embedding-4B
- Revisión BF16 de referencia: https://huggingface.co/tencent/WeMM-Embedding-4B/tree/41a4fafdd26252ddff05c025413af7e61e26f08e
- Colección WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Informe técnico (arXiv): https://arxiv.org/abs/2608.24053
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Descarga de FFmpeg: https://ffmpeg.org/download.html
