# Nitral-AI/Inkling-2-Mini-20B-A3B-Uncensored

## Resumen

Inkling-2-Mini-20B-A3B-Uncensored es una variante podada del modelo multimodal Inkling 2 Mini Uncensored, desarrollada por Nitral-AI mediante la técnica REAP (expert pruning) de Unsloth. El modelo original procede de Thinking Machines y se distribuye bajo licencia Apache 2.0. Esta versión reduce el número de expertos enrutados de 128 a 96 por capa en las 24 capas del backbone lingüístico, manteniendo 8 expertos activos por token, lo que rebaja el total de parámetros de aproximadamente 26,39B a 20,27B (incluyendo el codificador visual).

La arquitectura es un transformer de mezcla de expertos (MoE) con decodificador "looped": las 12 capas centrales reutilizan sus pesos a lo largo de tres pasadas, mientras que las 12 capas externas operan en una sola pasada. El checkpoint se exporta en BF16 e incluye los pesos del codificador visual y la proyección, por lo que soporta tareas image-text-to-text además de generación de texto. La poda elimina 6,12B de parámetros de expertos enrutados (equivalentes a 12,23 GB en BF16).

La relevancia de esta ficha radica en que combina tres tendencias actuales: modelos MoE eficientes con pocos parámetros activos por token (estimados en 3,40B para el backbone lingüístico), poda de expertos para reducir huella en disco y memoria, y un ajuste "uncensored" que elimina restricciones de contenido. El modelo conserva el límite posicional upstream de 1.048.576 tokens, aunque la longitud práctica depende del runtime y la memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con decodificador looped (12 capas centrales con 3 pasadas, 12 externas con 1 pasada) + codificador visual |
| Parametros totales | 20.269.347.840 (20,27B, incluyendo visión) |
| Parametros activos | ~3,40B por token generado (estimación del backbone lingüístico, top-8 expertos enrutados) |
| Longitud de contexto | 1.048.576 tokens (límite posicional upstream; longitud práctica sujeta a runtime y memoria) |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, nueve shards indexados, 40,54 GB en disco) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 24 capas en el backbone lingüístico. Cada capa contiene 96 expertos enrutados (tras la poda) y 8 expertos seleccionados por token, sin expertos compartidos. Las 12 capas centrales emplean un esquema "looped" en el que los pesos se reutilizan en tres pasadas y el enrutamiento puede seleccionar expertos distintos en cada visita; las 12 capas externas operan en una sola pasada. El checkpoint incluye el codificador visual y los pesos de proyección, lo que habilita la pipeline image-text-to-text.

El proceso de poda se realizó con la implementación REAP de Unsloth, adaptada localmente para el decodificador looped de Inkling. La calibración utilizó 512 muestras del dataset Open PerfectBlend. Las 12 capas centrales aportaron puntuaciones de las tres pasadas y las 12 externas de su única pasada. Se podó cada banco físico de expertos una sola vez, eliminando 32 expertos por capa, y se fijó el top-k final de enrutamiento en 16 (manteniendo top-8 en la práctica según la model card). No se documentan en la información disponible detalles sobre el volumen de tokens de preentrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés.
- Comprensión de imágenes y texto combinados (image-text-to-text) gracias al codificador visual incluido.
- Razonamiento multi-paso mediante el decodificador looped, que reutiliza las capas centrales en tres pasadas.
- Mezcla de expertos con enrutamiento dinámico (top-8 sobre 96 expertos por capa).
- Ajuste "uncensored": el modelo base está entrenado para reducir rechazos de contenido.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede procesar entradas de imagen y texto en la misma conversación, adecuado para interfaces de chat que reciben capturas, diagramas o fotos junto a preguntas en inglés.
- Análisis de documentos con imágenes: al aceptar image-text-to-text, puede extraer información de gráficos o tablas escaneadas y responder preguntas sobre ellos en un solo pipeline.
- Generación de contenido sin filtros editoriales: el ajuste uncensored lo hace apto para entornos de investigación creativa o redacción donde se requiere ausencia de rechazos automáticos, siempre con revisión humana.
- Prototipado de agentes con contexto largo: el límite posicional de 1.048.576 tokens permite mantener conversaciones o documentos extensos en memoria, útil para resúmenes de corpus largos.
- Investigación sobre poda de expertos: sirve como caso de estudio reproducible de la técnica REAP aplicada a un decodificador looped, con calibración documentada sobre Open PerfectBlend.
- Despliegue en infraestructura con memoria limitada: con 20,27B de parámetros totales y ~3,40B activos por token, el coste computacional por token es menor que el de un modelo denso equivalente, lo que facilita servir el modelo en GPUs de gama alta consumer o profesional.
- Evaluación comparativa de modelos uncensored: útil para benchmarks internos de calidad y seguridad frente a otras variantes del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados comparativos de calidad, precisión en contexto largo, precisión visual y throughput están pendientes para esta release.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint en disco ocupa 40,54 GB, por lo que se necesitan al menos ~42-45 GB de VRAM para cargarlo completo sin cuantizar, incluyendo overhead de activaciones y KV cache.
- VRAM en cuantización de 8 bits: estimación de ~22-25 GB (no confirmada por el autor).
- VRAM en cuantización de 4 bits: estimación de ~12-14 GB (no confirmada por el autor).
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16 sin compromisos; A100 40GB o L40S 48GB para BF16 ajustado; RTX 4090 24GB o RTX 5090 para cuantización 8/4 bits.
- Cabe en GPU consumer: sí, en RTX 4090/5090 con cuantización 4 u 8 bits; en BF16 no cabe en GPUs consumer de 24GB.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving en producción; llama.cpp/Ollama requerirían conversión a GGUF, no publicada en la información disponible.
- Latencia y throughput: no disponibles; la model card los marca como pendientes.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-20B-A3B-Uncensored | 20,27B (con visión) | ~3,40B | 1.048.576 | Apache 2.0 | Variante podada con REAP, 96 expertos/capa |
| Inkling 2 Mini Uncensored (base) | ~26,39B (con visión) | No disponible | 1.048.576 | Apache 2.0 | Checkpoint original sin poda, 128 expertos/capa |
| Inkling-2-Mini (Thinking Machines upstream) | No disponible | No disponible | No disponible | No disponible | Modelo upstream de referencia |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se documentan capacidades multilingües.
- El ajuste "uncensored" implica ausencia de filtros de contenido, lo que requiere supervisión humana en producción y puede generar contenido sensible o inapropiado.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para esta release.
- La poda de expertos y el cambio de top-k pueden alterar el comportamiento de generación respecto al modelo base; la model card advierte explícitamente de este efecto.
- La longitud de contexto práctica puede ser muy inferior a los 1.048.576 tokens declarados, dependiendo del runtime y la memoria disponible.
- El checkpoint en BF16 ocupa 40,54 GB, lo que limita su despliegue a hardware profesional o a versiones cuantizadas no publicadas por el autor.
- No se documentan resultados de benchmarks, por lo que no es posible validar la calidad comparativa frente al modelo base ni frente a alternativas.
- El modelo se publicó en diciembre de 2026 con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia comunitaria de uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Nitral-AI/Inkling-2-Mini-20B-A3B-Uncensored
- Modelo base: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo upstream (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Ficheros del checkpoint base: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored/tree/main
- Dataset de calibración (Open PerfectBlend): https://huggingface.co/datasets/mlabonne/open-perfectblend
