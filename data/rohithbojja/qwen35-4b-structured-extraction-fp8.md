# rohithbojja/qwen35-4b-structured-extraction-fp8

## Resumen

El modelo `rohithbojja/qwen35-4b-structured-extraction-fp8` es un fine-tune de Qwen3.5 orientado a la extracción estructurada de información: recibe un contexto, una pregunta y un JSON Schema, y devuelve un único objeto JSON compacto que respeta ese esquema. Lo desarrolla el usuario de Hugging Face rohithbojja como participante en el Interfaze System-1 Extraction Challenge (Bengaluru, diciembre de 2026) y se evalúa sobre el Structured Output Benchmark (SOB) con el prompt y el scorer oficiales del propio benchmark.

Aunque el nombre del repositorio indica "4B", el dato real de los safetensors es de 4.659.865.088 parámetros, y la model card lo sitúa como la variante 4B de una familia (2B, 4B, 9B; bf16 y block-FP8) construida sobre `Qwen/Qwen3.5-9B` con arquitectura oficial `Qwen3_5ForConditionalGeneration`. El modelo opera en modo no razonamiento ("thinking off"), produce unos 60 tokens de salida por registro y está entrenado para secuencias de hasta 70.000 tokens, con comprobaciones needle-in-haystack hasta 245.000 tokens.

Su relevancia práctica está en el rendimiento y la velocidad: sobre las 5.000 filas de texto del split `test` de SOB alcanza una Value Accuracy de 0,8541 con validez JSON de 0,9972 y 27,2 registros por segundo en una H100 compartida, por encima del 0,825 de GPT-5.4 en la leaderboard pública de SOB. La licencia Apache-2.0 y el formato FP8 lo hacen directamente desplegable en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5ForConditionalGeneration` (Qwen3.5), con proyecciones Gated-DeltaNet; fine-tune LoRA fusionado en los pesos base |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Entrenado hasta 70.000 tokens; verificado en needle-in-haystack hasta 245.000 tokens; `max_model_len` 262.144 |
| Tipos de cuantizacion | block-FP8 (esta variante); existe variante bf16 en la familia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` con la arquitectura oficial `Qwen3_5ForConditionalGeneration` y pesos fusionados, sin adaptador separado. El ajuste se hizo con LoRA de rango 64 y alpha 128 aplicado sobre las proyecciones de atención, MLP y Gated-DeltaNet de todas las capas, con la pérdida calculada únicamente sobre el JSON objetivo, learning rate 2e-4 en la etapa 1 y 5e-5 en la etapa 2, y posterior fusión en los pesos base. La plantilla de chat `chat_template.jinja` incluida está parcheada para que el prompt no razonamiento sea el comportamiento por defecto, de modo que un cliente chat-completions estándar recibe JSON limpio con o sin `response_format`.

Los datos de entrenamiento son exclusivamente públicos y sintéticos derivados de ellos: 19.665 filas de texto de SOB (`interfaze-ai/sob`, MIT) en la etapa 1; en la etapa 2, 155 filas de imagen (OCR markdown) con aumento por poda de esquema, 79 filas de audio (transcripciones de reuniones) sobremuestreadas, 240 filas sintéticas needle-in-haystack de 6k a 65k tokens y 1.500 filas de replay de la etapa 1. Se excluyeron las filas de `test` y cualquier fila de entrenamiento que compartiera fuente HotpotQA o contexto con ellas. Imágenes y audio llegan al modelo como texto (OCR y ASR), nunca como píxeles u ondas.

## Capacidades

- Extracción estructurada: dado contexto, pregunta y JSON Schema, genera un objeto JSON compacto (`separators=(",",":")`) que sigue el esquema.
- Modo no razonamiento por defecto: aproximadamente 60 tokens de salida por registro, sin bloque de razonamiento (etiquetas think desactivadas).
- Contexto largo: entrenado hasta 70k tokens y evaluado en needle-in-haystack hasta 245k.
- Robustez de prompt: la Value Accuracy varía menos de 1 punto entre el system prompt oficial, uno genérico y ninguno.
- Salida compatible con `response_format` `json_object` y `json_schema` estricto en vLLM.
- Entrada multimodal representada como texto: filas de imagen vía OCR markdown y de audio vía transcripción ASR.
- No se documentan tool calling, function calling ni capacidades de agente multi-paso.
- Multilingüe: solo inglés.

## Casos de uso

- Extracción de campos en pipelines documentales: con contexto OCR en markdown y un JSON Schema de factura o contrato, el modelo devuelve el objeto estructurado listo para ingestión en base de datos, con validez JSON del 99,7 %.
- Enriquecimiento de registros a escala: a 27,2 registros por segundo en una H100, procesa lotes de miles de documentos con coste de salida bajo (unos 60 tokens por registro).
- Respuestas sobre corpus largos: gracias al entrenamiento hasta 70k tokens y la verificación a 128k, puede localizar y extraer datos concretos de contratos o expedientes extensos.
- Normalización de transcripciones de reuniones: convierte transcripciones ASR en JSON con acciones, asistentes y fechas, aunque con la cautela de la debilidad documentada en audio.
- Servicio de API con salida garantizada: desplegado con `vllm serve` y `response_format` estricto, actúa como endpoint de extracción para aplicaciones que exigen JSON válido por contrato.
- Evaluación y benchmarking interno: sirve como referencia rápida para comparar pipelines de structured output contra SOB con el scorer oficial.
- Preprocesado para agentes: alimenta a un sistema mayor con datos estructurados extraídos de texto libre antes de pasarlos a un LLM de razonamiento.

## Benchmarks y rendimiento

Resultados sobre las 5.000 filas de texto del split `test` de SOB, con prompt y scorer oficiales, sin razonamiento, en vLLM 0.17.0 con `max_model_len` 8192:

| Modelo | Value Accuracy | Validez JSON | Overall (media de 7 metricas) | Registros/s (1 H100 compartida) |
|---|---|---|---|---|
| Este modelo (4B, block-FP8) | 0,8541 (IC 95 %: 0,846-0,862) | 0,9972 | 0,8982 | 27,2 |
| Variante 4B, bf16 | 0,8551 (0,848-0,863) | 0,9980 | 0,8993 | 24,6 |
| Variante 9B, bf16 | 0,8656 (0,859-0,872) | 0,9986 | 0,9055 | 16,4 |
| GPT-5.4 (leaderboard publica, SOB completo) | 0,825 | no disponible | no disponible | no disponible |

Por modalidad (filas de desarrollo reservadas, 54 de imagen y 36 de audio, intervalos amplios) en la variante 9B: Value Accuracy 0,643 en imagen y 0,274 en audio. Contexto largo (needle-in-haystack, 100 filas por longitud): 0,834 a 8k, 0,863 a 32k y 0,797 a 128k tokens. Con `response_format` `json_object` o `json_schema` estricto la Value Accuracy no cambia en las primeras 200 filas de test (validez JSON 1,000). La decodificación estructurada mantiene la precisión pero reduce la velocidad un 11 % aproximadamente.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5,8 GB en block-FP8, por lo que la inferencia cabe en torno a 6-8 GB de VRAM con overhead de runtime; la variante bf16 requiere aproximadamente el doble.
- GPU recomendadas: H100 o A100 para throughput alto (27,2 registros/s en una H100 compartida con FP8); L40S o A10G para servicio moderado.
- GPU de consumo: sí cabe en RTX 4090 (24 GB) e incluso en tarjetas de 8-12 GB con FP8, aunque el rendimiento real depende del backend.
- Despliegue: vLLM 0.17.0 es el backend validado (`vllm serve ... --max-model-len 8192`); también es compatible con transformers. No se documenta soporte en llama.cpp u Ollama para esta variante.
- Latencia y throughput: unos 60 tokens de salida por registro; 27,2 registros/s en FP8 frente a 24,6 en bf16 y 16,4 en la variante 9B bf16.
- Contexto de servicio: la configuración validada usa `max_model_len` 8192; el modelo soporta hasta 262.144, con mayor coste de memoria KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Value Accuracy SOB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (4B, block-FP8) | 4,66 B | 262.144 (entrenado a 70k) | 0,8541 | Apache-2.0 | Hugging Face |
| Variante 4B, bf16 | 4,66 B | 262.144 | 0,8551 | Apache-2.0 | Hugging Face |
| Variante 9B, bf16 | 9 B (aprox.) | 262.144 | 0,8656 | Apache-2.0 | Hugging Face |
| GPT-5.4 | no disponible | no disponible | 0,825 | propietaria | API |

La comparación se limita a la propia familia y a GPT-5.4 según la leaderboard pública de SOB; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de anotación: entrenado con las convenciones de etiquetado de SOB, con spans cortos (por ejemplo, nombres de ítem sin sufijo de unidad), lo que puede discrepar de otros benchmarks.
- Respuestas abstractivas largas (resúmenes de reuniones, muchas listas) pueden superar el límite de 2.048 tokens de salida o terminar con un corchete mal cerrado en el JSON compacto; una respuesta truncada o malformada no es JSON válido.
- Modalidad de audio débil: en las filas de desarrollo, 7 de 36 inválidas en la variante 9B y 3 de 36 en la 4B.
- Los campos de rationale en texto libre no pueden coincidir exactamente con la cadena de referencia; ningún modelo puntúa en ellos con igualdad estricta.
- Las muestras por modalidad son pequeñas (54 de imagen, 36 de audio): los números por modalidad son indicativos.
- Solo inglés; no se documenta soporte multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero conviene validar el comportamiento en el dominio propio por el sesgo de convenciones de SOB.
- Riesgo de alucinación no cuantificado en la información disponible; la validez JSON no garantiza corrección semántica de los valores extraídos.
- No se documentan capacidades de tool calling ni de agente, por lo que no debe asumirse su uso en esos flujos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohithbojja/qwen35-4b-structured-extraction-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
- Repositorio del harness SOB (referenciado en la model card): https://github.com/JigsawStack/sob
