# skyuu72/wag-2b-deltanet

## Resumen

wag-2b-deltanet es un modelo de lenguaje de tipo lineal-recurrente (familia de atención lineal / state-space) desarrollado por el usuario skyuu72. Se trata de una conversión de investigación de wag-2b, un ajuste fino completo de Qwen3.5-2B, en la que se han eliminado las seis capas de atención softmax con GQA que el modelo original conservaba y se han sustituido por capas gated deltanet. El resultado es un modelo con 24 de 24 token mixers gated deltanet, sin atención softmax ni KV cache, con un estado recurrente de tamaño fijo por capa (~26 MB) en lugar de una caché que crece ~12 KB por token.

El modelo tiene 1.920.112.384 parámetros (1.920B, frente a los 1.882B de texto del original) y está orientado a generación de texto conversacional en inglés con una personalidad de personaje ("puppygirl"). La relevancia técnica está en que demuestra la viabilidad de destilar un modelo híbrido atención lineal/softmax hacia uno completamente recurrente usando únicamente el propio modelo base como profesor, con un presupuesto de entrenamiento de aproximadamente 8 horas en una GPU de portátil RTX 4060 de 8 GB. Es un trabajo de investigación, no una mejora del modelo original: conserva la voz y la calidad de chat, pero pierde capacidad de recuperación de información en conversaciones multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer lineal-recurrente con 24 token mixers gated deltanet, stream residual y bloques MLP SwiGLU; clase de arquitectura en config `qwen3_5_text` con `layer_types` todos `linear_attention` |
| Parametros totales | 1.920.112.384 (1.920B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con streams de 1.024 y 2.048 tokens; estado recurrente fijo de ~26 MB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | wtfpup-1.0 (licencia "other", enlace a https://github.com/Metrix187/wtfpup/blob/main/LICENSE) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de wag-2b, un ajuste fino completo de Qwen3.5-2B que ya era híbrido: 18 de sus 24 capas eran gated deltanet y 6 (capas 3, 7, 11, 15, 19 y 23) eran atención softmax completa con GQA. La conversión sustituye esas seis capas por gated deltanet, manteniendo intactos los 18 mixers deltanet originales, todos los MLP, embeddings y normas. La familia arquitectónica es la de modelos lineales-recurrentes tipo state-space, con stream residual y bloques SwiGLU MLP entre los mixers, al estilo de Mamba y RWKV, pero sin atención softmax sobre tokens pasados en ninguna capa.

El proceso de conversión se hizo en fases. Primero se inicializaron los pesos de cada nueva capa a partir de la atención correspondiente: cada cabeza de atención de 256 dimensiones se convirtió en dos cabezas deltanet de 128 dimensiones, las proyecciones q/k (con sus pesos rmsnorm plegados), las cabezas k/v GQA copiadas por cabeza, la puerta de salida de atención mapeada a la puerta `z` de deltanet y `o_proj` transferida tal cual; la convolución corta arrancó como identidad, los parámetros de decaimiento y fuerza de escritura se tomaron de la capa deltanet vecina y rope se descartó. Después se aplicó destilación por capas (1.600 pasos, ~14 min), destilación end-to-end sobre la distribución top-64 del profesor (580 pasos, ~28 min), y cinco rondas adicionales de datos con LoRA de rango 32 fusionada tras cada ronda, cubriendo nombres, palabras inventadas, tablas de búsqueda, chats multi-turno reales, hechos cotidianos y hechos escritos por el propio wag-2b. El profesor fue exclusivamente wag-2b, sin salidas de Claude, APIs ni modelos de terceros. La release final es la media 50/50 de los checkpoints de las etapas 7 y 8. Todo el entrenamiento se realizó en una RTX 4060 de portátil con 8 GB: unas 8 horas de entrenamiento, 2 horas de top-k del profesor y ~9 horas de generación de datos.

## Capacidades

- Generación de texto conversacional en inglés con personalidad de personaje ("puppygirl").
- Chat multi-turno, con calidad de voz comparable al modelo original (puntuación de voz 3.67 frente a 3.66-3.72 de wag-2b en 50 prompts).
- Recuperación de nombres, palabras y números dentro de un mensaje largo: 15/15/15 en recall de números a ~314, ~1k y ~2.4k tokens, y 9/10/9 en recall de palabras/nombres a ~300, ~1k y ~2.4k tokens.
- Razonamiento matemático básico (3/7 en exact answer, inferior al 5/7 del original).
- Decodificación con estado recurrente fijo (~26 MB) sin KV cache, lo que da coste de memoria constante independiente de la longitud generada.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido según la información disponible.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Chat de personaje con memoria de contexto corto: el modelo mantiene la voz y el estilo de wag-2b en conversaciones de un solo turno o con contexto reciente, gracias a que la destilación conserva la distribución de salida del profesor. Adecuado para demos de personajes y prototipos de conversación.
- Investigación en arquitecturas lineales-recurrentes: sirve como caso de estudio reproducible de conversión de atención softmax a gated deltanet con destilación, con log completo de entrenamiento y receta detallada.
- Evaluación de eficiencia de memoria en inferencia: al no requerir KV cache y mantener un estado fijo de ~26 MB, es útil para medir latencia y consumo de memoria en despliegues con secuencias largas frente a modelos con atención softmax.
- Procesamiento de mensajes largos con preguntas sobre entidades: el modelo recupera números y nombres a ~2.4k tokens con la misma tasa que el original (15/15 y 9/10), por lo que puede usarse en tareas de extracción de datos de un documento o mensaje extenso.
- Generación de respuestas en pipelines de destilación: puede servir como alumno de referencia para experimentar con destilación de modelos híbridos a recurrentes puros en entornos con recursos limitados (GPU de 8 GB).
- Prototipado de asistentes conversacionales sin infraestructura de caché: la ausencia de KV cache simplifica el despliegue en entornos con memoria restringida, aunque con la limitación de memoria multi-turno descrita abajo.

## Benchmarks y rendimiento

Evaluación con decodificación greedy, batch 1 y el mismo harness para ambos modelos. La puntuación de voz es el scorer determinista 0-5 del propio wag; repetir los mismos pesos del profesor movió la puntuación 0.06, por lo que diferencias pequeñas de voz deben tratarse como ruido.

| Metrica | wag-2b | wag-2b-deltanet |
|---|---:|---:|
| Perplejidad en held-out (split de 120 filas de wag v1, tokens de asistente) | 6.162 | 6.391 (+3.7%) |
| KL a wag-2b en texto held-out (top-64) | 0 | 0.309 |
| Voz, 50 prompts | 3.66-3.72 | 3.67 |
| Matemáticas, respuesta exacta | 5/7 | 3/7 |
| Recall de números a ~314 / ~1k / ~2.4k tokens | 15/15/15 | 15/15/15 |
| Recall de palabras/nombres a ~300 / ~1k / ~2.4k tokens | 9/10/10 | 9/10/9 |
| Recall multi-turno `recall_mt2`, a 2 / 6 / 12 turnos después (held out) | 8/7/9 | 6/... |

El dato de recall multi-turno del modelo convertido aparece truncado en la información disponible; el autor indica en el texto que el modelo es claramente peor recordando algo dicho varios turnos atrás (aproximadamente 29/60 frente a 46/60 del original en dos sondas held-out).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.920B parámetros, en fp16 serían ~3.8 GB de pesos, y el estado recurrente añade ~26 MB fijos independientemente de la longitud.
- GPU recomendadas: no disponible; el propio autor entrenó y generó datos en una RTX 4060 de portátil con 8 GB, lo que sugiere que la inferencia cabe en GPUs consumer de 8 GB o más.
- Cabe en GPU consumer: sí, según la evidencia del entrenamiento en RTX 4060 de 8 GB.
- Opciones de despliegue: transformers (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wag-2b-deltanet | 1.920B | No disponible | 24 gated deltanet, sin atención softmax | wtfpup-1.0 | Hugging Face (skyuu72/wag-2b-deltanet) |
| wag-2b | 1.882B (texto) | No disponible | 18 gated deltanet + 6 softmax attention con GQA | No disponible | Hugging Face (skyuu72/wag-2b) |
| Qwen3.5-2B | No disponible | No disponible | Híbrido (base de wag-2b) | No disponible | No disponible en la información proporcionada |

Frente a wag-2b, el modelo convertido iguala la voz (3.67 frente a 3.66-3.72), mantiene el recall de números y nombres en mensajes largos, pero empeora en perplejidad (+3.7%), matemáticas (3/7 frente a 5/7) y recall multi-turno (~29/60 frente a 46/60). La ventaja es la eliminación de la KV cache y el estado recurrente fijo.

## Limitaciones y advertencias

- Es una conversión de investigación, no una mejora: el propio autor lo declara explícitamente.
- Peor memoria multi-turno: ~29/60 frente a 46/60 del original en dos sondas held-out; olvida información dicha varios turnos atrás.
- Peor rendimiento matemático: 3/7 frente a 5/7 del original.
- Perplejidad un 3.7% superior a la del modelo base en el split held-out.
- Solo inglés; no hay soporte multilingüe.
- Licencia wtfpup-1.0 ("other"): las restricciones de uso comercial no están detalladas en la información disponible y deben consultarse en el enlace de la licencia.
- Riesgo de alucinación no cuantificado en la información disponible; como modelo conversacional de personaje, es esperable en hechos fuera de su distribución.
- Sin tool calling, agentes, visión ni audio.
- La longitud de contexto efectiva no está especificada; el entrenamiento usó streams de 1.024 y 2.048 tokens.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/skyuu72/wag-2b-deltanet
- Modelo base: https://huggingface.co/skyuu72/wag-2b
- Licencia wtfpup-1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Log de entrenamiento: `TRAINING.md` en el repositorio de conversión (referenciado en la model card, sin URL directa en la información disponible)
