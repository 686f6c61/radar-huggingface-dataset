# UmyeonSean/gemma4-e4b-guard

## Resumen

gemma4-e4b-guard es un adaptador LoRA de tipo guardrail desarrollado por el usuario UmyeonSean sobre el modelo base google/gemma-4-E4B-it. No es un modelo generativo de propósito general, sino un clasificador binario de tipo "juez sí/no": recibe un texto de entrada junto con una pregunta y unos criterios, y responde con el token `yes` o `no` como primer token. El llamador calcula la probabilidad normalizada P(yes) / (P(yes) + P(no)) para obtener una puntuación de cumplimiento de los criterios, lo que permite umbralizar decisiones de moderación o validación.

El repositorio empaqueta tres pares de adaptadores LoRA (short y long según la longitud de entrada) entrenados sobre tres bases distintas: una versión FP8 del modelo original, una versión AWQ INT4 y una versión QAT W4A16. Incluye además la base FP8 ya cuantizada, lo que explica el tamaño del repositorio (16,4 GB). La licencia es Apache 2.0, la misma que el modelo base.

Su relevancia radica en que ofrece un mecanismo de guardrail ligero y desacoplado del modelo principal, servible con vLLM mediante `--enable-lora`, con calibración explícita (scale 1,3333 y bias 0,52) y separación por longitud de contexto para mejorar la precisión en entradas cortas y largas. Es un componente de infraestructura más que un modelo de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 E4B; base cuantizada FP8_DYNAMIC, AWQ INT4 o QAT W4A16 |
| Parametros totales | no disponible (depende del modelo base; el repo pesa 16,4 GB incluyendo base FP8) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se ofrecen variantes short para <500 tokens y long para entradas mayores) |
| Tipos de cuantizacion | FP8 per-channel (pesos) y FP8 per-token dinámico (activaciones); AWQ INT4; QAT W4A16; adaptadores LoRA entrenados en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT y base FP8 en compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango máximo 16 sobre Gemma 4 E4B. La base FP8 se generó a partir de google/gemma-4-E4B-it (revisión 4ecc2ba63bcac23ba4a767fc87025b1450f84c9c) con llm-compressor 0.15.0 bajo el esquema FP8_DYNAMIC: pesos en FP8 por canal, activaciones en FP8 por token con escala dinámica. `lm_head`, la torre de visión y la torre de audio no se cuantizan. El tokenizador y la plantilla de chat se copian sin cambios de la revisión original.

Se entrenaron tres pares de adaptadores con la misma receta (datos, hiperparámetros y semilla), cada uno sobre una base distinta: AWQ INT4 (cyankiwi/gemma-4-E4B-it-AWQ-INT4, revisión b1e7ee0a), FP8 propia y QAT W4A16 (google/gemma-4-E4B-it-qat-w4a16-ct, revisión 6cd26aaa). En todos los casos los pesos se dequantizaron a bf16 para el entrenamiento y se mantienen dos variantes por base: `j6-short` para entradas de menos de 500 tokens y `j6-long` para entradas más largas. La innovación principal es la calibración de la decisión (scale 1,3333 y bias 0,52 en `prompt.json`) y el marcado del texto evaluado con los tokens `<unused0>` y `<unused1>` (IDs 6 y 7), que deben añadirse a `added_tokens` en `tokenizer.json` o construirse directamente por IDs.

## Capacidades

- Clasificación binaria sí/no guiada por criterios: responde `yes` o `no` como primer token y expone la probabilidad normalizada para umbralizar.
- Evaluación de cumplimiento de políticas o criterios arbitrarios definidos en el prompt (guardrail configurable sin reentrenamiento).
- Dos modos de longitud: `j6-short` para entradas de menos de 500 tokens y `j6-long` para entradas más largas.
- Compatibilidad con tres bases cuantizadas distintas, seleccionables según el hardware disponible.
- Servicio mediante vLLM con múltiples adaptadores LoRA cargados simultáneamente (`--max-loras 2`, `--max-lora-rank 16`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible, aunque la base Gemma 4 E4B-it incluya torres de visión y audio no cuantizadas.

## Casos de uso

- Moderación de contenido en producción: el modelo actúa como juez binario sobre cada mensaje de usuario frente a una política escrita en el prompt; la probabilidad normalizada permite fijar umbrales conservadores o permisivos según el riesgo.
- Filtrado de salidas de un LLM principal: se evalúa la respuesta generada contra criterios de seguridad o de estilo antes de mostrarla, con la variante `j6-long` para respuestas largas.
- Validación de entradas en pipelines RAG: comprobar si una consulta cumple criterios de admisibilidad (idioma, temática, intento de inyección de prompt) antes de recuperar documentos.
- Clasificación de tickets de soporte: decidir mediante preguntas de criterio si un ticket requiere escalado, contiene datos personales o entra en una categoría concreta.
- Control de calidad de datasets: puntuar pares pregunta/respuesta frente a rúbricas y descartar los que no las cumplen, aprovechando que el adaptador es ligero y se sirve junto al modelo principal.
- Guardrail en despliegues con hardware limitado: en GPUs Ampere (A100, A10G) se usa la base QAT W4A16 con `lora/qat-w4a16`, y en Ada/Hopper (L40S, L4, H100) la base FP8 con `lora/fp8`, manteniendo el mismo prompt y calibración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 16,4 GB e incluye la base FP8, por lo que la inferencia con base FP8 requiere al menos ese orden de magnitud más overhead de vLLM y caché KV.
- GPU con tensor cores FP8 (Ada o Hopper: L40S, L4, H100): usar `base/gemma-4-E4B-it-FP8/` con `lora/fp8/`.
- GPU sin tensor cores FP8 (Ampere: A100, A10G): usar `google/gemma-4-E4B-it-qat-w4a16-ct` con `lora/qat-w4a16/`.
- Existe además una ruta AWQ INT4 (`lora/awq-int4/`) sobre cyankiwi/gemma-4-E4B-it-AWQ-INT4.
- Despliegue recomendado: vLLM con `--enable-lora --max-lora-rank 16 --max-loras 2` y dos módulos LoRA (`guard-short` y `guard-long`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| gemma4-e4b-guard | LoRA guardrail sobre Gemma 4 E4B | no disponible | no disponible | Apache 2.0 | Juez sí/no con calibración; tres bases cuantizadas |
| google/gemma-4-E4B-it | Modelo base instruct | no disponible | no disponible | Apache 2.0 (Gemma) | Generativo multimodal; el guardrail se construye sobre él |
| cyankiwi/gemma-4-E4B-it-AWQ-INT4 | Base cuantizada AWQ INT4 | no disponible | no disponible | no disponible | Usada para entrenar la variante `lora/awq-int4` |
| google/gemma-4-E4B-it-qat-w4a16-ct | Base cuantizada QAT W4A16 | no disponible | no disponible | no disponible | Usada para la variante `lora/qat-w4a16` en GPUs Ampere |

No se dispone de datos de benchmarks para establecer una comparación de rendimiento con clasificadores de guardrail alternativos.

## Limitaciones y advertencias

- Los adaptadores LoRA están ligados a la base con la que se entrenaron: usar cada `lora//` únicamente con su base correspondiente.
- El prompt depende de los tokens `<unused0>` y `<unused1>` (IDs 6 y 7); si no se añaden a `added_tokens` en `tokenizer.json` o no se construye el prompt por IDs, el texto se fragmenta y la clasificación se degrada.
- Es imprescindible escapar las cadenas `<unused0>` y `<unused1>` en la entrada del usuario para evitar manipulaciones del marcado.
- La decisión se basa en la probabilidad del primer token; no hay validación publicada de calibración ni de tasas de falsos positivos y negativos.
- No se documentan idiomas soportados ni evaluación multilingüe.
- El modelo está pensado como clasificador binario, no como generador de texto libre; su uso fuera de ese patrón no está validado.
- Riesgo de alucinación y sesgos heredados del modelo base Gemma 4 E4B, no evaluados en esta ficha.
- La licencia Apache 2.0 se declara igual que la del base, pero conviene verificar las condiciones de uso de Gemma 4 para despliegues comerciales.
- Las variantes en `archive/` no se mantienen y no deberían usarse en producción.
- Solo 6 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/UmyeonSean/gemma4-e4b-guard
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Base AWQ INT4: https://huggingface.co/cyankiwi/gemma-4-E4B-it-AWQ-INT4
- Base QAT W4A16: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- llm-compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
- PEFT: https://github.com/huggingface/peft
