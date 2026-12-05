# plantwaterer/eshbartur

## Resumen

`eshbartur` es un modelo de decisión de 4.205.751.296 parámetros (4,21B) desarrollado por el usuario plantwaterer, obtenido mediante un fine-tuning supervisado de `Qwen/Qwen3.5-4B` (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, licencia Apache-2.0). El autor elimina el codificador de visión y la cabeza MTP del modelo base para conservar únicamente el backbone de texto `Qwen3_5ForCausalLM`. El objetivo no es generar texto libre, sino puntuar de forma nativa preguntas de tipo `choice`, `noul` y `score` del llamado Decision Index, con hasta 255 opciones por pregunta y en un único forward pass sin decodificación de tokens.

La innovación principal reside en su esquema de inferencia: las 8 capas de atención completa atienden de forma bidireccional sobre el prompt (máscara 4D no causal), mientras que las 24 capas recurrentes Gated DeltaNet permanecen causales. Para compensar esta asimetría, los prompts de hasta 2.048 tokens se presentan dos veces mediante el mecanismo RE2 (Read-Twice), de modo que las capas DeltaNet vean el contexto completo en la segunda pasada. La respuesta se extrae de un readout lineal calibrado de 255 vías en fp32 con temperatura `T = 1.40` ya plegada en los pesos.

El modelo es relevante para pipelines de evaluación estructurada y clasificación multicriterio donde se necesita una salida probabilística calibrada por opción, no una secuencia generada. Su licencia Apache-2.0 y su huella de VRAM (13,3 GB medidos en RTX PRO 6000) lo hacen desplegable en GPUs de consumo de gama alta y en entornos de servidor con 16 GB o más. El repositorio ocupa 8,4 GB e incluye los pesos merged en bf16, el readout calibrado y un motor autónomo (`eshbartur.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 8 capas de atención completa (bidireccional en inferencia) + 24 capas Gated DeltaNet recurrentes causales; backbone `Qwen3_5ForCausalLM` |
| Parametros totales | 4.205.751.296 (4,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `max_len = 65.536` tokens; RE2 aplicado a prompts de hasta 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos bf16 merged) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model-*.safetensors`, bf16, 2 shards, 8,41 GB) + `readout.safetensors` (fp32, weight `[255, 2560]`, bias `[255]`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` en su variante puramente textual. La arquitectura combina 8 capas de atención completa con 24 capas Gated DeltaNet (atención lineal recurrente). En inferencia, las capas de atención completa operan con `is_causal=False` mediante la `AttentionMaskInterface` nativa de `transformers` (máscara booleana 4D de claves con padding a la derecha para lotes multi-pregunta), mientras que las capas DeltaNet siguen siendo causales. El esquema RE2 duplica el prompt (hasta 2.048 tokens) separándolo con un puente de relectura para que las capas recurrentes cubran el contexto completo en la segunda pasada. El layout del prompt es de duplicación cero: system prompt, turno de usuario conciso (`Question:` + `Context:` opcional + `Options:`) y terminación en `Answer: (`. Las peticiones multi-pregunta se ordenan por longitud y se puntúan en lotes con padding a la derecha (máximo 8 preguntas y 12.288 tokens con padding por lote).

El entrenamiento consistió en un fine-tuning LoRA de rango 32 (`alpha=64`) sobre las 248 matrices lineales, más un readout lineal fp32 de 255 vías inicializado desde las filas del `lm_head` del modelo base. El conjunto de entrenamiento contiene 445.594 preguntas de decisión bajo 334 etiquetas de origen (322 fuentes distintas): 436.899 de tipo `choice`, 8.438 `noul` nativas y 257 `score` nativas, incluyendo 27.122 filas multi-pregunta procedentes de 13.561 peticiones. La pérdida es una divergencia KL ponderada (entropía cruzada con etiquetas suaves; peso del profesor 1,0, peso del gold 0,0, sin label smoothing) contra las probabilidades de salida de `MachinePulseAI/karpo-decision-31B` (revisión `d69cdd57eab23271cbe65236ca8a00d80d7bb8c7`), ejecutado en el repositorio `machinepulse-ai/karpo-decision` (commit `a6fa38bf4e8de9dbdb9491fb461b9b320a2e2118`, vista `joint`, `T=1`) los días 15 y 16 de noviembre de 2026 (340.926 filas conservadas el día 15 y 104.668 el día 16). No se usaron pesos de `karpo-decision-31B` para inicializar, fusionar ni distribuir este modelo.

## Capacidades

- Puntuación nativa de preguntas de decisión en tres modalidades del Decision Index: `choice` (probabilidades softmax sobre las `k` opciones), `noul` (probabilidad verdadera calibrada) y `score` (valor esperado y probabilidades por nivel).
- Hasta 255 opciones por pregunta en un único forward pass, sin decodificación de tokens ni filtrado de opciones.
- Puntuación por lotes de múltiples preguntas (hasta 8 por lote y 12.288 tokens con padding), ordenadas por longitud para minimizar el padding.
- Contexto largo de hasta 65.536 tokens sin truncación.
- Clasificación y evaluación multicriterio con salida probabilística calibrada (temperatura `T = 1.40` plegada en el readout).
- Capacidad de procesar contexto documental junto a la pregunta (`Context:` opcional) en el mismo prompt.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; el modelo emite una única puntuación por pregunta, no cadenas de razonamiento.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales: modo de relectura RE2 para prompts de hasta 2.048 tokens; atención bidireccional en las capas completas.

## Casos de uso

- Evaluación de sentimiento financiero: el motor acepta un documento (`Context:`) y una pregunta `choice` con criterios como `pos`/`neg`/`neu`, devolviendo probabilidades calibradas por clase. Adecuado por su calibración de temperatura y su capacidad de puntuar sin generar texto.
- Moderación de contenido con múltiples criterios: se puede plantear una pregunta `choice` con hasta 255 opciones para clasificar categorías de riesgo y obtener la distribución completa de probabilidades en una sola pasada.
- Encuestas y estudios con escalas: la modalidad `score` devuelve el valor esperado y las probabilidades por nivel, lo que permite agregar respuestas simuladas o anotar ítems Likert de forma consistente.
- Enrutamiento de tickets de soporte: una pregunta `choice` con las categorías del sistema de ticketing y el texto del ticket como contexto permite obtener la categoría más probable y su confianza para el enrutado automático.
- Anotación asisitida de datasets: el modelo puede preetiquetar grandes volúmenes de preguntas de opción múltiple con probabilidades por opción, útiles para muestreo activo o verificación humana posterior.
- Evaluación de modelos y benchmarks de decisión: al implementar el Decision Index de forma nativa, sirve como motor de referencia para comparar respuestas de otros modelos o para puntuar preguntas de evaluación estandarizadas.
- Clasificación documental por lotes: con el procesamiento por lotes de hasta 8 preguntas y 12.288 tokens, se pueden clasificar lotes de documentos con contexto largo en una sola llamada al motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de latencia y VRAM: pico de 12.725 MiB (13,3 GB) en RTX PRO 6000 y 14.957 MiB (15,7 GB) en H200 durante el benchmark público de latencia de 1.000 filas.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,3 GB de pico medidos en RTX PRO 6000 y 15,7 GB en H200 con pesos bf16 (8,41 GB) y el readout fp32.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell y NVIDIA H200 probadas de extremo a extremo; cualquier GPU con 16 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en modelos de 16 GB o más (por ejemplo, gama RTX 4080/4090/5080/5090 y equivalentes), siempre que se disponga de soporte CUDA 13.0.
- Opciones de despliegue: el repositorio incluye un motor propio (`eshbartur.py`) ejecutable con `uv` (`uv run --frozen python -m decision_index run --engine eshbartur:Engine`). Requiere Linux x86_64, Python 3.12, PyTorch 2.14.1 CUDA 13.0, `transformers==5.23.0`, `flash-linear-attention==0.5.2` y `decision-index @ 9eb2dbe2`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de latencia por petición más allá del benchmark de 1.000 filas; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eshbartur | 4,21B | 65.536 | Puntuación de decisión (choice/noul/score) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Generación de texto multimodal | Apache-2.0 | Hugging Face |
| MachinePulseAI/karpo-decision-31B (profesor) | 31B | no disponible | Puntuación de decisión | MachinePulse Community License | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada. La comparación se limita a parámetros, contexto declarado, tarea y licencia.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en puntuación de preguntas de decisión; no es un modelo de generación de texto libre ni de razonamiento multi-paso.
- El entrenamiento se basa en destilación del profesor `karpo-decision-31B` con peso del gold a 0,0: el modelo reproduce la distribución del profesor, incluyendo sus sesgos y errores.
- La historia de licencias del profesor es relevante: la revisión `d69cdd57` se descargó el 15 de noviembre bajo la MachinePulse Community License (efectiva el 12 de noviembre de 2026), cuya sección 8(f) establece condiciones sobre modelos entrenados solo con sus salidas. Conviene revisar dicha cláusula antes de un uso comercial, aunque los pesos publicados se declaran Apache-2.0.
- Riesgo de alucinación: no disponible como métrica; al ser un modelo de clasificación, el riesgo se manifiesta como asignación de probabilidad alta a opciones incorrectas.
- Sesgos conocidos: no disponible; dependen de la composición del dataset de 445.594 preguntas y del profesor.
- Limitaciones de idioma: no se declaran idiomas soportados; el tokenizador y la plantilla de chat son los de Qwen3.5-4B, pero no hay validación multilingüe documentada.
- Restricciones de licencia: Apache-2.0 para pesos y código, con la salvedad de la licencia del profesor descrita arriba.
- Requisitos de entorno estrictos: Linux x86_64, `uv`, PyTorch 2.14.1 CUDA 13.0 y `transformers==5.23.0`; no hay soporte documentado para otros runtimes.
- Límite de 255 opciones por pregunta y de 65.536 tokens; los prompts de más de 2.048 tokens no se benefician del esquema RE2.
- Solo se publican pesos bf16; no hay cuantizaciones oficiales, lo que limita el despliegue en GPUs por debajo de 16 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plantwaterer/eshbartur
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Profesor: https://huggingface.co/MachinePulseAI/karpo-decision-31B/tree/d69cdd57eab23271cbe65236ca8a00d80d7bb8c7
- Repositorio del pipeline del profesor: https://github.com/machinepulse-ai/karpo-decision
- Decision Index: https://github.com/apolinario/decision-index
