# theycallmenerdyy/Eidos-Medium-Dense

## Resumen

Eidos-Medium-Dense es una edición en BF16 puro del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `theycallmenerdyy` en Hugging Face. Se trata de un checkpoint derivado (finetune/edición de pesos) que conserva la arquitectura Muse-Glimmer-1.5, el tokenizador, la plantilla de chat y la configuración de generación del modelo base, pero con todos los tensores almacenados en `bfloat16` sin cuantización.

El modelo tiene 28.470.393.664 parámetros (frente a los 29.776.626.688 del base, una reducción de ~1,046x) y ocupa 56,95 GB en disco en 16 shards de safetensors. Su pipeline es `image-text-to-text`, por lo que está orientado a tareas de conversación multimodal con entrada de imagen y texto.

Es relevante porque ofrece una versión ligeramente comprimida del base manteniendo casi todo su rendimiento en las pruebas publicadas por el autor (30/32 frente a 31/32 en la batería QA), con licencia Apache 2.0 y pesos abiertos. La reducción de tamaño (~2,6 GB) y de parámetros (~1,3 B) puede facilitar el despliegue en entornos con memoria GPU ajustada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse-Glimmer-1.5 (según model card; detalles internos no disponibles) |
| Parametros totales | 28.470.393.664 (28,47 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo (sin cuantizacion); no se documentan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 16 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Muse-Glimmer-1.5 del modelo base `meta-models/Muse-Glimmer-1.5-30B`. La model card no detalla si se trata de un transformer denso, MoE o híbrido; únicamente indica que se conservan arquitectura, tokenizador, plantilla de chat y configuración de generación del base. El checkpoint se carga mediante `trust_remote_code=True` con el archivo `modeling_eidos_medium.py` incluido en el repositorio.

No se documenta el proceso de entrenamiento original del base (número de tokens, composición del dataset, uso de RLHF/DPO) ni el procedimiento exacto de compresión aplicado para pasar de 29,78 B a 28,47 B parámetros. La model card solo reporta métricas comparativas de perplejidad y QA entre el base nativo y esta edición. Se conserva `generation_config.json` del modelo base, con `do_sample=True`, `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline `image-text-to-text`).
- Procesamiento multimodal imagen-texto según el pipeline declarado, aunque la model card no detalla tareas concretas de visión.
- Modo de razonamiento configurable mediante `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`); el modelo emite una traza de razonamiento antes de la respuesta final.
- Razonamiento matemático y generación de código, evaluados en la batería QA del autor (Python y Math).
- Respuestas factuales evaluadas con 12 prompts (12/12 en el scorecard).
- No se documenta soporte explícito de tool calling, function calling ni uso agéntico multi-paso, aunque la model card recomienda `high` o `xhigh` para tareas de código y agentes.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional multimodal: el modelo acepta entradas de imagen y texto y puede gestionar diálogos multi-turno mediante la plantilla de chat incluida, siendo adecuado para interfaces de preguntas y respuestas sobre imágenes.
- Generación de código asistida: con `reasoning_effort` en `high` o `xhigh`, el modelo produce trazas de razonamiento antes del código, útil en asistentes de programación que requieren explicación del proceso.
- Resolución de problemas matemáticos con traza: el modo de razonamiento permite obtener la cadena de pasos intermedios, útil en herramientas educativas o de verificación.
- Evaluación comparativa de checkpoints: al ser una edición del base con métricas publicadas, sirve como referencia para estudiar el impacto de la compresión de pesos en perplejidad y QA.
- Despliegue en entornos con memoria GPU limitada: al ocupar 56,95 GB frente a 59,55 GB del base, ofrece una alternativa algo más ligera para inferencia en GPUs de 80 GB.
- Investigación sobre cuantización y compresión: el repositorio incluye `eidos_scorecard.json` con resumen de parámetros, tamaño, PPL y resultados QA, útil como caso de estudio reproducible.
- Fine-tuning posterior: al estar en BF16 puro con licencia Apache 2.0, puede servir de punto de partida para ajuste fino en tareas específicas.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificación greedy, `reasoning_effort="low"`, límites de tokens nuevos: 128 para Factual con 12 prompts, 224 para Python con 10 prompts, 320 para Math con 10 prompts; un prompt se considera superado solo si la respuesta es correcta y sin bucle de repetición):

| Modelo | Parametros | Tamano BF16 | Cosmo PPL | Code+Math PPL | Chat-Val PPL | Factual /12 | Python /10 | Math /10 | Total /32 | Loops /32 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Native Muse-Glimmer-1.5-30B | 29,777 B | 59,55 GB | 7,75 | 3,80 | 14,31 | 12/12 | 10/10 | 9/10 | 31/32 | 0/32 |
| Eidos-Medium-Dense | 28,470 B | 56,95 GB | 8,18 | 3,96 | 15,33 | 12/12 | 10/10 | 8/10 | 30/32 | 0/32 |

La edición Eidos-Medium-Dense empeora ligeramente la perplejidad en las tres métricas (Cosmo, Code+Math y Chat-Val) y pierde 1 punto en Math (8/10 frente a 9/10), manteniendo Factual y Python al máximo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~57 GB solo para pesos en BF16, más la caché KV; en la práctica se recomienda disponer de al menos 64-80 GB para evitar offloading.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU. En GPUs consumer (RTX 4090 con 24 GB) no cabe completo; requeriría offloading a CPU mediante `device_map="auto"`, con rendimiento muy degradado según la propia model card.
- Opciones de despliegue: `transformers>=5.15.0` con `accelerate` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el formato es safetensors BF16, no GGUF).
- Latencia y throughput: no disponibles. La model card advierte que el offloading a CPU funciona pero es lento.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano BF16 | Licencia | Contexto | Total QA /32 | Disponibilidad |
|---|---:|---:|---|---|---:|---|
| Muse-Glimmer-1.5-30B (base) | 29,78 B | 59,55 GB | no disponible en la info | no disponible | 31/32 | Hugging Face (`meta-models`) |
| Eidos-Medium-Dense | 28,47 B | 56,95 GB | Apache 2.0 | no disponible | 30/32 | Hugging Face (`theycallmenerdyy`) |

No se dispone de información sobre otros modelos comparables de la misma categoría (multimodales imagen-texto de ~30 B) en la información proporcionada.

## Limitaciones y advertencias

- La edición introduce una degradación medible frente al base: PPL más alta en Cosmo, Code+Math y Chat-Val, y un punto menos en Math (8/10 frente a 9/10).
- El modelo emite trazas de razonamiento antes de la respuesta final; en producción hay que filtrar o gestionar esa salida.
- Requiere `trust_remote_code=True` y `transformers>=5.15.0`, lo que implica ejecutar código del repositorio y añade riesgo de seguridad y dependencia de versiones.
- La model card no documenta sesgos conocidos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad multilingüe o para contextos largos.
- Riesgo de alucinación: no evaluado explícitamente; los benchmarks publicados son de escala reducida (32 prompts en total) y no cubren dominios amplios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B`, no disponible en la información proporcionada.
- No se documenta soporte de cuantización (GGUF, AWQ, GPTQ), por lo que no hay una vía oficial para reducir el consumo de memoria a 24 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/theycallmenerdyy/Eidos-Medium-Dense
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
