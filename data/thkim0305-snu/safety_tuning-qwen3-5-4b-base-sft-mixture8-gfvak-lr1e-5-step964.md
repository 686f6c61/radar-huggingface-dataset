# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step964

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step964 es un checkpoint de ajuste fino supervisado (SFT) de Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo parte del snapshot `1001bb4d826a` del modelo base y ha sido entrenado durante 964 actualizaciones del optimizador (2 épocas completas) sobre un conjunto de seguridad denominado "mixture-8", destilado a partir de Qwen/Qwen3.8-27B como profesor. Se trata del checkpoint final de la ejecución.

El modelo conserva la arquitectura multimodal del base: es un `Qwen3_5ForConditionalGeneration` con torre de visión y cabeza MTP intactas (solo se entrenó el modelo de lenguaje). Con 4.659.865.088 parámetros totales, un contexto de entrenamiento de 32.768 tokens y pesos en bf16, se posiciona como un modelo de 4B orientado a generación de texto con sesgo hacia comportamientos seguros, útil para experimentación en alineación y evaluación de robustez.

Su relevancia radica en que documenta de forma muy detallada la receta de entrenamiento (datos, hiperparámetros, checkpoints intermedios) y en que emplea un pipeline Megatron-LM + Slime con exportación a formato Hugging Face, lo que facilita reproducir o auditar el proceso. No obstante, es un artefacto de investigación, no un modelo de producción pulido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (torre de visión + modelo de lenguaje + cabeza MTP) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal basado en Qwen3.5-4B-Base. La torre de visión y la cabeza MTP (multi-token prediction) se mantienen con los pesos originales del base; únicamente se ajustó el modelo de lenguaje mediante SFT de parámetros completos sobre trayectorias generadas por un profesor (Qwen/Qwen3.8-27B, cuatro respuestas muestreadas por prompt). La pérdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas.

El entrenamiento se realizó con Slime + Megatron-LM en bf16 con estado del optimizador en fp32, sobre 4x H100 80GB. Se usaron 61.625 trayectorias provenientes de 15.454 prompts, con 2 épocas de 482 actualizaciones de 128 secuencias cada una. Hiperparámetros: learning rate pico 1e-5 con warmup lineal del 10 % y decaimiento coseno hasta 2e-6, Adam betas [0.9, 0.95], eps 1e-8, weight decay 0.1 y grad clip 1.0. Las trayectorias más largas que 32.768 tokens se excluyeron por completo, nunca se truncaron. La exportación a Hugging Face se hizo con `safety_tuning.hf_export`, re-fusionando proyecciones GDN y copiando los pesos de visión y MTP del base.

## Capacidades

- Generación de texto conversacional con plantilla de chat nativa del base y modo thinking activable (`enable_thinking=True`).
- Razonamiento multi-paso: el entrenamiento incluye pérdida sobre las trazas de razonamiento del profesor.
- Llamadas a herramientas (tool calls): la pérdida cubre explícitamente las llamadas a herramientas presentes en las trayectorias.
- Capacidad multimodal heredada del base (entrada image-text-to-text), aunque la torre de visión no fue entrenada.
- Comportamiento orientado a seguridad: el conjunto de datos incluye fuentes como wildjailbreak_benign, gapfill_harmful, codesafetybench y difficult_advice.
- Generación de código: el dataset incluye magicoder y codesafetybench.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Investigación en alineación y seguridad: el checkpoint permite estudiar cómo el SFT sobre trayectorias destiladas de un profesor modifica la tasa de rechazo y la calidad de las respuestas ante prompts dañinos, comparando con el base.
- Evaluación de robustez frente a jailbreaks: al haberse entrenado con wildjailbreak_benign y gapfill_harmful, sirve como sujeto de pruebas en baterías de red-teaming para medir la eficacia del ajuste.
- Generación de código con conciencia de seguridad: útil en pipelines internos donde se quiere contrastar la salida de un modelo ajustado en codesafetybench frente a un modelo no ajustado.
- Asistente conversacional de laboratorio: con 32.768 tokens de contexto y plantilla de chat, puede gestionar diálogos multi-turno en entornos de evaluación controlados.
- Destilación y comparación de profesores: al estar destilado de Qwen3.8-27B, permite analizar la fidelidad de la destilación en un modelo de 4B frente al profesor.
- Reproducción de recetas de entrenamiento: la model card documenta checkpoints intermedios (16 en total) e hiperparámetros, lo que facilita estudios de dinámica de entrenamiento y ablaciones.
- Base para posteriores etapas de alineación (DPO/RLHF): al ser un SFT intermedio, puede usarse como punto de partida en pipelines de preferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos (4,66B parámetros x 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 16-24 GB para contextos largos.
- GPU recomendadas: el entrenamiento se hizo en 4x H100 80GB; para inferencia basta una GPU con 24 GB o más (A100 40GB, L40S, RTX 4090 24GB).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB requeriría cuantización, no publicada oficialmente.
- Opciones de despliegue: transformers (según la model card), y previsiblemente vLLM, TGI o llama.cpp tras conversión, aunque no se documentan integraciones oficiales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | apache-2.0 | SFT de seguridad destilado de Qwen3.8-27B |
| Qwen/Qwen3.5-4B-Base | ~4B | no disponible | apache-2.0 | Modelo base sin ajuste de seguridad |
| Qwen/Qwen3.8-27B | ~27B | no disponible | no disponible | Profesor usado para generar las trayectorias |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación sin evaluación publicada; no hay garantías de calidad en producción.
- Riesgo de alucinación inherente a los modelos de 4B y no cuantificado en esta ficha.
- La torre de visión no fue entrenada: las capacidades multimodales son las del base y no se han validado tras el ajuste.
- El ajuste de seguridad puede producir rechazos excesivos (over-refusal) en prompts benignos, dado el peso de fuentes como gapfill_harmful y difficult_advice.
- Sesgos: no documentados; hereda los del modelo base y los del profesor Qwen3.8-27B.
- Idiomas soportados no especificados; el comportamiento multilingüe no está validado.
- Licencia apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y del profesor.
- El contexto de entrenamiento es de 32.768 tokens; no se garantiza un comportamiento correcto más allá de esa longitud.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step964
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referenciado en la model card): Qwen/Qwen3.8-27B (snapshot `1d4bf0f2ff60`)
