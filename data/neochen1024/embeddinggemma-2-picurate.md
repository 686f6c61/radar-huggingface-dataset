# NeoChen1024/embeddinggemma-2-picurate

## Resumen

`NeoChen1024/embeddinggemma-2-picurate` es una redistribución cuantizada en INT8 (esquema W8A8) del modelo multimodal de embeddings `google/embeddinggemma-2` de Google, empaquetada específicamente para el motor de inferencia nativo en CPU x86-64 `picurate-cpu`. El modelo genera representaciones vectoriales (embeddings) a partir de texto, imágenes y audio, y está pensado para ejecutarse íntegramente en CPU sin conexión, con soporte de instrucciones AVX2, AVX-512 y VNNI.

La pieza clave es la cuantización: pesos INT8 simétricos por fila y activaciones dinámicas por token, combinando SmoothQuant, plegado de normalizaciones pre-norm, recorte de pesos y GPTQ. El autor publica además una rama `fp32` de referencia para verificar la fidelidad numérica. Con 745.884.472 parámetros en los metadatos del Hub y un repositorio de 4,3 GB, el paquete `main` ocupa 1,20 GiB, lo que lo hace apto para servidores sin GPU y para despliegues en el borde.

Resulta relevante porque demuestra una vía práctica de servir embeddings multimodales de calidad en hardware commodity, con métricas de fidelidad publicadas frente a FP32 (similitud coseno media superior a 0,998 en todos los conjuntos de validación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `google/embeddinggemma-2`; familia Gemma, orientado a extracción de características) |
| Parametros totales | 745.884.472 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 W8A8: pesos INT8 simétricos por fila, activaciones dinámicas asimétricas uint8/int8; SmoothQuant + plegado pre-norm + recorte de pesos + GPTQ; rama `fp32` de referencia |
| Idiomas soportados | No disponible en los metadatos; los datos de calibración incluyen inglés, chino y japonés (en, zh, ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1,17 GiB) más `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint upstream `google/embeddinggemma-2` (revisión `f9972ac22e696a105c482202646979e33e4b5a1e`), por lo que la arquitectura subyacente corresponde al modelo original de Google, no descrita en detalle en esta ficha. La contribución de este repositorio es el proceso de cuantización: esquema `w8a8_smooth_clip_gptq_fold`, con 80 grupos pre-norm plegados y 241 grupos de suavizado explícitos. Tras aplicar GPTQ y recorte de pesos, 555.392 de 581.632 filas (95,5 %) mejoraron respecto a la cuantización ingenua.

La calibración se realizó con semilla 42 sobre conjuntos públicos: 96 imágenes de calibración y 32 de validación (`nlphuji/flickr30k`, `HuggingFaceM4/COCO`), 128 textos de calibración y 32 de validación (flickr30k, COCO y `wikimedia/wikipedia` en inglés, chino y japonés) y 96 audios de calibración y 32 de validación (`google/fleurs` en, zh, ja; `ashraq/esc50`; `openslr/librispeech_asr`). No se detalla el proceso de entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de embeddings a partir de texto, imágenes y audio (modelo multimodal de extracción de características).
- Recuperación y búsqueda semántica multimodal: representaciones comparables entre modalidades.
- Ejecución nativa en CPU x86-64 con rutas optimizadas para AVX2, AVX-512 y VNNI.
- Inferencia completamente offline: el motor lee los directorios del modelo desde disco local.
- Servidor HTTP y por socket Unix mediante `picurate-cpu serve`.
- Cuantización W8A8 con fidelidad verificada frente a FP32 (similitud coseno media de 0,9984 a 0,9995 según el conjunto de validación).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Búsqueda semántica en CPU sin GPU: indexar documentos y consultar por similitud vectorial usando el servidor HTTP de `picurate-cpu`, adecuado para entornos donde no hay acelerador disponible.
- Recuperación multimodal imagen-texto: generar embeddings de imágenes y consultas textuales con el mismo espacio vectorial para construir un buscador de catálogo visual.
- Clasificación y agrupamiento de audio: usar los embeddings de audio (calibrados con FLEURS, ESC-50 y LibriSpeech) para clustering de clips o detección de similitud acústica.
- Sistemas RAG en el borde: desplegar el modelo en un servidor pequeño o máquina de desarrollo para vectorizar corpus locales en inglés, chino o japonés sin salida a red.
- Deduplicación de contenido multimedia: comparar embeddings de imágenes y textos para detectar duplicados o near-duplicates en pipelines de datos.
- Verificación de fidelidad de cuantización: usar la rama `fp32` como referencia para auditar la deriva numérica del paquete INT8 antes de adoptarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al paquete FP32:

| Conjunto de validación | Muestras | Coseno medio | Coseno mínimo |
|---|---:|---:|---:|
| `holdout_audio` | 32 | 0,998521 | 0,992963 |
| `holdout_img_b280` | 16 | 0,999508 | 0,998947 |
| `holdout_img_b70` | 16 | 0,998432 | 0,996441 |
| `holdout_text` | 32 | 0,999542 | 0,998367 |
| `smoke_fixed` | 5 | 0,999305 | 0,998616 |

## Requisitos de hardware

- Inferencia exclusivamente en CPU x86-64; el paquete `main` ocupa 1,20 GiB en disco (repositorio completo: 4,3 GB).
- Se recomienda un procesador con AVX2 como mínimo; AVX-512 y VNNI aceleran la ruta INT8.
- No requiere VRAM de GPU: el motor `picurate-cpu` es nativo de CPU.
- Despliegue mediante el binario `picurate-cpu` (compilado desde `picurate-toolkit` o binarios de Releases), con modos `serve` (HTTP o socket Unix) y `bench`.
- No se publican cifras de latencia ni throughput; el autor incluye el comando `picurate-cpu bench` para medirlas en la CPU local.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Notas |
|---|---|---|---|---|---|
| `NeoChen1024/embeddinggemma-2-picurate` | 745.884.472 | No disponible | safetensors, W8A8 INT8 (+ rama FP32) | apache-2.0 | Motor CPU x86-64 (`picurate-cpu`), multimodal texto/imagen/audio |
| `google/embeddinggemma-2` (base) | No disponible | No disponible | No disponible | apache-2.0 | Modelo original de Google; precisión y formato no detallados aquí |
| Otras alternativas de embeddings multimodales | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al derivar de un modelo de Google, hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo de embeddings, pero la cuantización introduce deriva numérica (coseno mínimo observado de 0,992963 en audio).
- Cobertura de idiomas no declarada en los metadatos; la calibración solo cubre inglés, chino y japonés, por lo que el comportamiento en otros idiomas no está verificado.
- Longitud de contexto no disponible: no se puede garantizar el tratamiento de entradas largas.
- Dependencia fuerte del ecosistema `picurate-cpu`: no hay soporte documentado para motores estándar (vLLM, llama.cpp, TGI), lo que limita la portabilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un paquete reciente y sin adopción pública verificada.
- Licencia Apache 2.0 en pesos y metadatos; conviene revisar igualmente los términos del modelo base de Google antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/NeoChen1024/embeddinggemma-2-picurate
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Motor de inferencia (picurate-toolkit): https://github.com/NeoChen1024/picurate-toolkit
- Releases del motor: https://github.com/NeoChen1024/picurate-toolkit/releases
- Datasets de calibración: https://huggingface.co/datasets/nlphuji/flickr30k, https://huggingface.co/datasets/HuggingFaceM4/COCO, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/google/fleurs, https://huggingface.co/datasets/ashraq/esc50, https://huggingface.co/datasets/openslr/librispeech_asr
