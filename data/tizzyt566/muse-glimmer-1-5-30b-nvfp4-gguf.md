# TizzyT566/Muse-Glimmer-1.5-30B-NVFP4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-GGUF es una conversion comunitaria a formato GGUF del checkpoint cuantizado Muse-Glimmer-1.5-30B-NVFP4 de meta-models, publicada por el usuario TizzyT566. El repositorio incluye el modelo de texto (15,69 GB), un proyector de vision en MXFP8 (1,74 GB) y un asistente opcional DFlash-2 para decodificacion especulativa (1,88 GB), con un total de 19,31 GB en disco. El modelo base tiene 27.854.794.814 parametros y es multimodal (texto e imagen).

La relevancia de esta ficha radica en que preserva las matrices ya cuantizadas en NVFP4 del checkpoint original (718 matrices cuantizadas, sin recuantizar), manteniendo las escalas de embeddings y del codificador de vision. La conversion esta pensada para un fork especifico de llama.cpp, llama-nvfp4-kv-accelerated, con soporte de KV cache en NVFP4 y decodificacion especulativa DFlash-2. La licencia es Apache-2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision); detalles internos no disponibles |
| Parametros totales | 27.854.794.814 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion del lanzador con KV cache NVFP4); el asistente DFlash-2 usa ventana deslizante de 2.048 tokens |
| Tipos de cuantizacion | NVFP4 (matrices de texto y cabecera de salida), MXFP8 (proyector de vision), FP16 (KV cache del asistente DFlash-2) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de aproximadamente 27,9 mil millones de parametros. El checkpoint original fue cuantizado con QAT (quantization-aware training) en NVFP4, segun el archivo `qat_quantization_spec.json` de meta-models, que indica que 39 capas de ventana deslizante usaron BF16 durante el entrenamiento. La conversion a GGUF repackeo el checkpoint sin recuantizar ninguna de las 718 matrices cuantizadas, moviendo conjuntamente las filas de query y key junto con sus escalas de bloque para ajustarse al layout de rotary embedding de llama.cpp.

La innovacion principal del ecosistema es el soporte de KV cache en NVFP4 en todas las capas y la decodificacion especulativa DFlash-2. El asistente DFlash-2 comparte embeddings de tokens y cabecera de salida con el modelo objetivo, propone hasta 15 tokens por paso y el modelo objetivo los verifica mediante muestreo probabilistico con rejection sampling. El asistente tiene cinco capas con ventana deslizante de 2.048 tokens y KV cache en FP16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento configurable (por defecto `xhigh`; tambien `low`), con etiquetas think.
- Comprension de imagenes mediante el proyector MXFP8 (pipeline image-text-to-text).
- Razonamiento matematico basico y de varios pasos (el ejemplo de la model card resuelve 17 x 23).
- Contexto muy largo de hasta 1.048.576 tokens en una sola sesion, con Flash Attention y KV cache NVFP4.
- Decodificacion especulativa opcional con DFlash-2 para acelerar la generacion.
- Compatible con endpoints (tag `endpoints_compatible`) y con el servidor `llama-server` con interfaz web local.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con una ventana de hasta 1.048.576 tokens, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola sesion sin fragmentar el contexto. Es adecuado para resumen, extraccion de entidades y preguntas sobre documentos largos.
- Descripcion y analisis de imagenes: el proyector MXFP8 permite pasar imagenes al modelo junto con prompts de texto, util para generar descripciones, extraer texto de capturas o clasificar contenido visual en flujos de trabajo locales.
- Asistente conversacional local en Windows: los lanzadores `.bat` incluidos levantan un `llama-server` con interfaz web en `127.0.0.1:8080`, pensado para uso de escritorio con GPU RTX 50-series.
- Generacion acelerada con decodificacion especulativa: en escenarios de baja latencia, el asistente DFlash-2 propone hasta 15 tokens por paso y el modelo objetivo los verifica, reduciendo el tiempo por token en hardware compatible.
- Razonamiento con esfuerzo configurable: el parametro `--reasoning-effort` permite ajustar el nivel de razonamiento (`low` o `xhigh`) segun la tarea, util para equilibrar calidad y coste computacional en pipelines automatizados.
- Procesamiento por lotes en servidor: el servidor `llama-server` expone una API HTTP compatible con endpoints, lo que permite integrar el modelo en servicios internos de generacion de texto e imagen-texto.
- Evaluacion de cuantizacion NVFP4: investigadores pueden comparar el rendimiento de matrices NVFP4 frente a versiones FP16 usando los checksums SHA-256 y el fork de llama.cpp como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de texto ocupa 15,69 GB en disco y el proyector de vision 1,74 GB (17,43 GB combinados). El asistente DFlash-2 anade 1,88 GB. La memoria en tiempo de ejecucion depende del tamano de contexto, la configuracion de cache y los buffers temporales; con 1.048.576 tokens de contexto y KV cache NVFP4 la reserva es considerable.
- GPU recomendadas: el runtime probado es un fork de llama.cpp compilado con el preset `rtx50` para SM 120a, es decir, GPUs NVIDIA RTX 50-series (Blackwell). No se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en GPUs RTX 50-series con suficiente VRAM para el modelo y el contexto; no se especifica el minimo exacto.
- Opciones de despliegue: llama.cpp (fork `llama-nvfp4-kv-accelerated`, commit `86909c6fe`), con `llama-cli` y `llama-server`. La compatibilidad con llama.cpp upstream no esta verificada. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa DFlash-2 (hasta 15 tokens propuestos por paso) esta disenada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-GGUF (este) | 27,85 B | hasta 1.048.576 tokens | GGUF (NVFP4/MXFP8) | Apache-2.0 | Requiere fork de llama.cpp; incluye asistente DFlash-2 |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | no disponible | no disponible | checkpoint original NVFP4 | no disponible | Modelo base del que deriva esta conversion |
| Edicion compatible con embeddings FP16 | no disponible | no disponible | GGUF | no disponible | Mencionada en la model card como 4,04 GB mayor (17,43 GB vs 21,47 GB aproximados) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion requiere el fork `TizzyT566/llama-nvfp4-kv-accelerated`; la compatibilidad con llama.cpp upstream no esta verificada, lo que limita el despliegue en entornos estandar.
- El lanzador de 1M de contexto reserva 1.048.576 tokens incluso para prompts cortos, con un consumo de memoria elevado.
- La configuracion de KV cache NVFP4 en todas las capas difiere de la configuracion de entrenamiento de Meta, que uso BF16 en las 39 capas de ventana deslizante; puede haber diferencias de calidad no documentadas.
- El asistente DFlash-2 usa KV cache FP16 y ventana deslizante de 2.048 tokens, lo que puede afectar la aceptacion de borradores en contextos muy largos.
- Los archivos de texto comparten nombre entre ediciones; es necesario usar los checksums SHA-256 para identificar los pesos correctos.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia Apache-2.0.
- El modelo tiene 0 likes y fue creado en diciembre de 2026; el ecosistema de usuarios y el soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/TizzyT566/Muse-Glimmer-1.5-30B-NVFP4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Fork de llama.cpp: https://github.com/TizzyT566/llama-nvfp4-kv-accelerated
- Commit del runtime probado: https://github.com/TizzyT566/llama-nvfp4-kv-accelerated/commit/86909c6fefd67378bcd69459da90e678db356e94
- Especificacion de cuantizacion QAT: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4/blob/10be8b0abc62ea899ac715f7d9ad29517b203604/qat_quantization_spec.json
- Checkpoint original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4/tree/10be8b0abc62ea899ac715f7d9ad29517b203604
- Asistente oficial NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant/tree/29586efd3008f8df8f0c6fd573ec283e3cd85e43
