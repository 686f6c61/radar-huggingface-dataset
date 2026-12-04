# SusanHill/zils-mini-vk1

## Resumen

zils-mini-vk1 es un ajuste fino mediante LoRA del modelo Valen-Team/Valen-Decision-1.5-4B, que a su vez es un fine-tune de Qwen/Qwen3.5-4B. Lo publica el usuario SusanHill bajo licencia Apache-2.0 y está orientado a tareas de decisión: clasificación, razonamiento de opción múltiple, detección de emoción e ironía y enrutamiento de consultas. Con 4.539.265.536 parámetros (aproximadamente 4,54 mil millones), se sitúa en la franja de modelos compactos desplegables en una sola GPU de consumo.

El modelo se entrena sobre ítems de decisión del split de entrenamiento público que cubren tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), tareas de artes (emoción, ironía, sarcasmo, sentimiento), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperación (20 Newsgroups, Banking77, QNLI, CLINC). Es relevante ahora porque empaqueta en un único checkpoint de ~4,5B una mezcla amplia de tareas de clasificación y decisión, lo que simplifica el despliegue frente a mantener varios clasificadores especializados.

La ficha se basa en los metadatos de Hugging Face y en la model card del autor. No hay información publicada sobre benchmarks, idiomas soportados ni detalles del proceso de entrenamiento más allá de la lista de datasets, por lo que esos apartados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B vía Valen-Decision-1.5-4B); tag `qwen3_5` con `custom_code` |
| Parámetros totales | 4.539.265.536 (~4,54B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no anunciadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,5B parámetros, a través del checkpoint intermedio Valen-Team/Valen-Decision-1.5-4B. El ajuste se realiza con LoRA sobre los ítems de decisión del split de entrenamiento público, según indica la model card. El tag `custom_code` en Hugging Face implica que la carga requiere `trust_remote_code=True` y que el repositorio incluye código propio de modelado, probablemente para la cabecera de decisión o el formateo de tareas.

Los datos de entrenamiento, tal como los enumera el autor, abarcan tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), tareas de artes (emoción, ironía, sarcasmo, sentimiento), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperación (20 Newsgroups, Banking77, QNLI, CLINC). No se especifican el número de tokens, la composición exacta ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación y decisión sobre opciones múltiples: entrenado explícitamente con SIQA, PIQA, CSQA, MNLI, ANLI, RTE y STS-B.
- Tool calling y function calling: incluye datos de Glaive, por lo que puede emitir llamadas a herramientas estructuradas.
- Razonamiento aritmético y de sentido común: cubierto por GSM8K y BIG-bench en el conjunto de entrenamiento.
- Análisis de sentimiento y detección de emoción, ironía y sarcasmo: tareas de "artes" incluidas en el entrenamiento.
- Enrutamiento y clasificación de intenciones: datos de Banking77 y CLINC, típicos de asistentes conversacionales.
- Recuperación y clasificación de documentos: 20 Newsgroups y QNLI.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Enrutamiento de consultas en un asistente conversacional: el modelo puede clasificar la intención del usuario en categorías predefinidas (estilo Banking77 o CLINC) antes de derivar a un flujo o a un modelo mayor, con un coste de inferencia bajo gracias a sus ~4,5B parámetros.
- Clasificación de tickets de soporte: asignar categoría, sentimiento y urgencia en una sola pasada, aprovechando los datos de sentimiento y clasificación de lenguaje incluidos en el entrenamiento.
- Detección de ironía y sarcasmo en moderación de comunidades: útil para filtrar o etiquetar comentarios en foros y redes, tarea cubierta explícitamente por el corpus de "artes".
- Tool calling en pipelines de agentes: el modelo puede decidir qué herramienta invocar y con qué argumentos (datos de Glaive), integrándose como router de herramientas en un sistema multiagente.
- Razonamiento de opción múltiple en evaluación automática: responder preguntas de SIQA, PIQA o CSQA en pipelines de generación de datos sintéticos o validación de otros modelos.
- Clasificación de documentos y noticias: etiquetar textos largos por tema (20 Newsgroups) o determinar si un documento responde a una consulta (QNLI) en sistemas de búsqueda.
- Verificación de pares de frases: usar STS-B y RTE para tareas de similitud semántica e inferencia textual en motores de deduplicación o FAQ matching.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 9 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 12-16 GB según longitud de contexto.
- Cuantización a 8 bits: ~4,5-5 GB de pesos, desplegable en GPUs de 8 GB.
- Cuantización a 4 bits: ~2,5-3 GB de pesos, viable en GPUs de consumo de 6-8 GB.
- GPUs recomendadas: A100 40/80 GB o H100 para despliegue en bf16 con lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16 con contexto moderado; RTX 4060 Ti 16 GB o RTX 4070 para cuantización 8/4 bits.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más usando cuantización; en bf16 requiere al menos 12-16 GB.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF (no anunciadas); al requerir `custom_code`, conviene validar la compatibilidad con cada runtime antes de producción.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-vk1 | ~4,54B | no disponible | Apache-2.0 | Hugging Face (23 descargas) | Fine-tune LoRA de decisión sobre Valen-Decision-1.5-4B |
| Valen-Team/Valen-Decision-1.5-4B | ~4B | no disponible | Apache-2.0 | Hugging Face | Modelo base directo; sin el ajuste LoRA de zils |
| Qwen/Qwen3.5-4B | ~4B | no disponible | Apache-2.0 | Hugging Face | Modelo fundacional original; capacidades generales sin especializar en decisión |

No se dispone de datos de rendimiento comparado (benchmarks) para establecer una comparación cuantitativa entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datasets públicos (Glaive, BIG-bench, 20 Newsgroups, etc.) puede heredar sesgos de esos corpus.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en tareas de clasificación el riesgo se manifiesta como etiquetas incorrectas con alta confianza.
- Limitaciones de contexto e idioma: no se especifican la ventana de contexto ni los idiomas soportados, lo que impide garantizar su comportamiento fuera del inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento y del modelo base (Qwen3.5-4B y Valen-Decision-1.5-4B son Apache-2.0 según los metadatos).
- `custom_code`: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar antes de desplegar en producción.
- Madurez: 23 descargas y 0 likes en el momento de la consulta; sin benchmarks publicados ni validación externa, no es recomendable como componente crítico sin evaluación propia.
- Fecha de creación en los metadatos (2026-12-01): comprobar la vigencia y posibles actualizaciones del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-mini-vk1
- Modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Modelo fundacional: https://huggingface.co/Qwen/Qwen3.5-4B
