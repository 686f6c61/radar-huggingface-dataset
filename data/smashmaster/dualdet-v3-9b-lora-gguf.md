# smashmaster/DualDet-v3-9B-LoRA-GGUF

## Resumen

DualDet-v3-9B-LoRA-GGUF es una conversión a formato GGUF del adaptador LoRA DualDet-v3-9B, un clasificador de texto orientado a la detección de contenido generado por IA. El modelo original lo desarrollan Karsten Palmer y EcoGPT sobre el backbone Qwen3.5-9B-Base de Alibaba (licencia Apache-2.0), y esta release la publica el usuario smashmaster en Hugging Face. La tarea declarada en el pipeline es `text-classification`, y el adaptador se distribuye en tres precisiones (FP32, BF16 y Q8_0 mixta) junto con cabezas de clasificación en `heads.safetensors`.

La relevancia de esta ficha es doble: por un lado, ofrece una vía para ejecutar un detector de IA sobre llama.cpp sin necesidad de un fork personalizado; por otro, el propio autor advierte explícitamente de que la conversión GGUF no valida la precisión del detector, la paridad de puntuaciones ni la calibración, y de que las puntuaciones no deben ser la única base para decisiones académicas o disciplinarias. El repositorio ocupa 0,9 GB y registra 130 descargas y 0 likes en el momento de la consulta.

El modelo no es un generador de texto: es un adaptador de clasificación que requiere el backbone Qwen3.5-9B-Base descargado por separado y un script Python (`score.py`) que aplica pooling aprendido y tres cabezas MLP sobre los estados ocultos por token. No dispone de datos publicados de benchmarks ni de idiomas soportados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-9B-Base (con Gated DeltaNet en el backbone) |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado; el adaptador pesa ~331 MiB en FP32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa `-c 2048` y trunca a 1.535 tokens de texto más EOS |
| Tipos de cuantización | FP32, BF16 y Q8_0 mixta (los adaptadores Gated DeltaNet alpha/beta se mantienen en BF16) |
| Idiomas soportados | No disponible |
| Licencia | `ecogpt-attribution` (etiquetada como `other`); el backbone Qwen3.5-9B-Base es Apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA) + `heads.safetensors` (pooling y clasificador en FP32) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango acoplado a Qwen3.5-9B-Base, un transformer con capas Gated DeltaNet en el backbone. El adaptador se aplica sobre el layout de tensores sin fusionar (*unfused*) del modelo Base, no sobre Qwen3.5-9B-Instruct ni sobre un GGUF fusionado. La cabeza de clasificación no está incluida en el GGUF: se distribuye aparte en `heads.safetensors` (~257 MiB) y preserva los tensores exactos de pooling y clasificador en FP32 en las tres precisiones del adaptador.

El pipeline de inferencia es poco convencional: se tokeniza texto crudo sin plantilla de chat, se conservan hasta 1.535 tokens de texto, se añade el token EOS del checkpoint y se consulta el endpoint nativo `/embeddings` de llama.cpp para obtener estados ocultos por token. Después, `score.py` aplica un pooling aprendido (atención, media y último token), tres cabezas MLP y la calibración upstream. Los endpoints OpenAI-style `/v1/embeddings`, los embeddings ya pooled y la generación de texto ordinaria no sirven para este propósito. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto para detección de contenido generado por IA (tarea `text-classification`).
- Puntuación a nivel de documento mediante pooling aprendido de atención, media y último token, más tres cabezas MLP.
- Calibración upstream aplicada por el script `score.py` tras las cabezas de clasificación.
- Ejecución sobre llama.cpp stock reciente con soporte de `--lora`, `--embeddings` y `--pooling none`.
- Tres precisiones de adaptador seleccionables (FP32, BF16, Q8_0 mixta) para equilibrar tamaño y fidelidad numérica.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: no es un modelo generativo.
- El script `score.py` está declarado como no probado de extremo a extremo.

## Casos de uso

- Detección de trabajos académicos generados por IA: el modelo puntúa un documento completo (hasta 1.535 tokens de texto) y devuelve una puntuación calibrada que puede servir como señal complementaria en revisión humana, nunca como única base de una decisión disciplinaria según el propio autor.
- Moderación de contenido en plataformas: integrado en un pipeline que envía texto a llama-server con `--embeddings --pooling none` y aplica `score.py` para obtener una puntuación por documento, útil para priorizar revisiones manuales.
- Auditoría de contenidos editoriales: clasificación de artículos o entradas de blog antes de su publicación para marcar posibles textos generados por IA, usando el adaptador Q8_0 mixto (~94 MiB) en entornos con VRAM limitada.
- Investigación en detección de IA: el repositorio incluye `convert.py` y checksums para reproducibilidad, lo que permite replicar la conversión y comparar la paridad de puntuaciones entre precisiones FP32, BF16 y Q8_0.
- Evaluación de calibración de detectores: al exponer las tres precisiones del adaptador y las cabezas en FP32, el modelo permite estudiar cómo afecta la cuantización del LoRA a la puntuación final.
- Despliegue en entornos con llama.cpp: al no requerir un fork personalizado, se puede levantar un `llama-server` local con el backbone Qwen3.5-9B-Base en Q4_K_M y el adaptador BF16, y consumir las puntuaciones desde un servicio interno.
- Filtrado previo en pipelines de datos: clasificar grandes lotes de documentos para separar contenido sospechoso de contenido humano antes de entrenar otros modelos, siempre con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor advierte explícitamente de que esta release GGUF no valida la precisión del detector, la paridad de puntuaciones ni la calibración.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador ocupa entre ~94 MiB (Q8_0 mixta) y ~331 MiB (FP32), y `heads.safetensors` ~257 MiB; el backbone Qwen3.5-9B-Base en Q4_K_M añade el grueso del consumo, pero no se ha publicado una cifra de VRAM verificada.
- GPU recomendadas: no disponible. El ejemplo de la model card usa llama.cpp con `-c 2048 -b 1536 -ub 1536 -np 1`, parámetros compatibles con GPU de consumo, pero no se especifica un modelo concreto.
- Cabe en GPU de consumo: no confirmado en la información disponible; el backbone de 9B en Q4_K_M es del orden de varios GB, por lo que encajaría en GPUs de 8-12 GB si el resto del pipeline lo permite, pero esto es una estimación no verificada.
- Opciones de despliegue: llama.cpp stock reciente (`llama-server` con `--lora`, `--embeddings`, `--pooling none`), más el script Python `score.py` con `requirements.txt`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (detección de texto generado por IA) con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El autor declara que la conversión GGUF no es un aval ni evidencia de que el modelo subyacente sea bueno, y que no se valida la precisión del detector, la paridad de puntuaciones ni la calibración.
- Las puntuaciones del detector no son prueba de autoría y no deben ser la única base para decisiones académicas o disciplinarias.
- `score.py` está declarado como no probado de extremo a extremo.
- El adaptador solo es compatible con el layout de tensores sin fusionar de Qwen3.5-9B-Base; no funciona con Qwen3.5-9B-Instruct ni con un GGUF fusionado.
- El pipeline requiere el endpoint nativo `/embeddings` de llama.cpp con `--pooling none`; los endpoints OpenAI-style `/v1/embeddings`, los embeddings ya pooled y la generación de texto ordinaria no producen las entradas necesarias.
- La licencia `ecogpt-attribution` (etiquetada como `other`) impone obligaciones de atribución; no se detallan aquí las restricciones completas de uso comercial, que deben consultarse en el archivo `LICENSE`.
- No se han publicado idiomas soportados, sesgos conocidos ni datos de alucinación (el modelo no genera texto, por lo que la alucinación no aplica como tal, pero sí el riesgo de falsos positivos y falsos negativos en la clasificación).
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/smashmaster/DualDet-v3-9B-LoRA-GGUF
- Modelo original DualDet-v3-9B (EcoGPT): https://huggingface.co/ecogpt/dualdet-v3-9b
- Checkpoint EcoGPT fijado: https://huggingface.co/ecogpt/dualdet-v3-9b/tree/6dcbd4103af63df7f14a3d9e655ee3a311fdf222
- Modelo base Qwen3.5-9B-Base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Config del base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/config.json
- GGUF de ejemplo Qwen3.5-9B-Base Q4_K_M: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF/blob/6dece8a05d479b46ebab04c902e3a144ee968fc9/Qwen3.5-9B-Base-Q4_K_M.gguf
- Documentación del endpoint `/embeddings` de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md#post-embeddings-non-openai-compatible-embeddings-api
- EcoGPT: https://ecogpt.com
