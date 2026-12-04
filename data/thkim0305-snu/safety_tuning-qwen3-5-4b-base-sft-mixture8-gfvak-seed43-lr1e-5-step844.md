# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step844

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. Se trata de un experimento de alineación de seguridad en el que se destila el comportamiento de un profesor mucho mayor (Qwen/Qwen3.8-27B) sobre un modelo compacto de 4B parámetros, utilizando trayectorias de razonamiento, respuesta final y llamadas a herramientas.

El checkpoint corresponde a la actualización 844 de 964 previstas (1,75 de 2 épocas), por lo que es una instantánea de un entrenamiento todavía en curso y no un modelo final. El conjunto de datos "mixture-8" combina fuentes de seguridad (star1_gp3, star_benign_v2, codesafetybench, wildjailbreak_benign, gapfill_benign, gapfill_harmful, difficult_advice, values_as_knowledge) junto con datos de código (magicoder), sumando 61.625 trayectorias procedentes de 15.454 prompts.

La relevancia de esta ficha es doble: por un lado documenta una receta reproducible de safety tuning con Slime + Megatron-LM sobre una arquitectura Qwen3.5 multimodal; por otro, al ser un snapshot intermedio con licencia Apache 2.0, sirve como referencia para investigadores que quieran evaluar la evolución de la alineación de seguridad a lo largo del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de visión y cabeza MTP |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction). En este checkpoint solo se ha entrenado el modelo de lenguaje: la torre de visión y la cabeza MTP conservan los pesos originales del base, de modo que el checkpoint se carga exactamente igual que el modelo base. Los pesos se exportaron desde Megatron torch_dist (iteración 843) mediante la herramienta `safety_tuning.hf_export`, con refusión de las proyecciones GDN, mapeo de nombres Slime Qwen3.5 y dtypes alineados con el índice del base.

El entrenamiento es un SFT de parámetros completos sobre trayectorias generadas por el profesor Qwen3.8-27B (cuatro muestras por prompt, conservando todas las respuestas válidas). La pérdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. Se usó el framework Slime + Megatron-LM con cómputo en bf16 y estado del optimizador en fp32, learning rate pico de 1e-5 con warmup lineal del 10 % y decaimiento coseno hasta 2e-6, Adam con betas [0,9; 0,95], eps 1e-8, weight decay 0,1 y grad clip 1,0. El contexto de entrenamiento es de 32.768 tokens y las trayectorias más largas se descartaron enteras, nunca se truncaron. El run se ejecutó sobre 4 GPU H100 de 80 GB con semilla 43.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat nativa del base y modo thinking activado.
- Razonamiento paso a paso (trayectorias de razonamiento incluidas en la pérdida de entrenamiento).
- Llamadas a herramientas (tool calling / function calling), ya que la pérdida cubre explícitamente las tool calls.
- Generación de código, con datos de Magicoder y CodesafetyBench en el mixture.
- Comportamiento orientado a seguridad: rechazo de peticiones dañinas y manejo de jailbreaks benignos (wildjailbreak_benign, gapfill_harmful, difficult_advice).
- Capacidad multimodal heredada del base (image-text-to-text), aunque la torre de visión no fue entrenada en este checkpoint.
- Capacidades multilingües: no disponibles (no se documentan idiomas).

## Casos de uso

- Investigación en alineación de seguridad: evaluar cómo evoluciona la tasa de rechazo y la utilidad a lo largo de los checkpoints intermedios (60, 121, ..., 964) para estudiar curvas de safety tuning.
- Destilación de modelos grandes a pequeños: usar este checkpoint como referencia de un pipeline de destilación desde un profesor de 27B a un estudiante de 4B con pérdida sobre razonamiento y tool calls.
- Evaluación de robustez frente a jailbreaks: el mixture incluye wildjailbreak_benign y gapfill_harmful, lo que permite medir la resistencia del modelo en entornos controlados de red teaming.
- Generación de código con sesgo de seguridad: integrar el modelo en pipelines de revisión de código donde se priorice evitar sugerencias inseguras (datos de codesafetybench y magicoder).
- Asistente conversacional con razonamiento y herramientas: prototipar agentes que necesiten pensar antes de responder y emitir llamadas a funciones, aprovechando el contexto de 32K tokens.
- Baseline para comparativas de SFT: servir como punto de partida reproducible (semilla 43, hiperparámetros documentados) en estudios sobre recetas de safety tuning con Slime + Megatron.
- Evaluación de modelos multimodales heredados: comprobar el comportamiento de la torre de visión intacta del base en tareas image-text-to-text, aunque no haya sido entrenada en este run.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (4,66B × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16-24 GB para contexto largo.
- VRAM estimada en cuantización de 8 bits: ~4,7 GB de pesos; en 4 bits: ~2,3 GB de pesos (aunque no se publican pesos cuantizados oficiales).
- GPU recomendadas: el run de entrenamiento usó 4× H100 80 GB; para inferencia basta una GPU con 24 GB o más (RTX 4090, A10G, L40S, A100 40 GB).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB probablemente requiera cuantización.
- Opciones de despliegue: transformers (carga nativa documentada), vLLM y TGI si soportan la arquitectura Qwen3.5; llama.cpp/Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Snapshot intermedio de SFT, safety tuning, multimodal heredado |
| Qwen/Qwen3.5-4B-Base | ~4B | no disponible | Apache 2.0 | Modelo base sin alinear; referencia directa de este checkpoint |
| Qwen/Qwen3.8-27B (profesor) | 27B | no disponible | no disponible | Profesor usado para destilar trayectorias; mucho mayor |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint intermedio (844 de 964 actualizaciones, 1,75 de 2 épocas): el entrenamiento sigue en curso y no debe tratarse como modelo final.
- Solo se entrenó el modelo de lenguaje; la torre de visión y la cabeza MTP conservan los pesos del base y no están alineadas con el objetivo de seguridad.
- Riesgo de alucinación inherente a modelos de 4B destilados de un profesor mayor; no se documentan evaluaciones de fidelidad.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Sesgos conocidos: no disponibles, pero hereda los del modelo base y del profesor.
- Licencia Apache 2.0 permite uso comercial, pero al ser un snapshot experimental no se recomienda su uso en producción sin evaluación previa.
- El contexto está limitado a 32.768 tokens y las trayectorias más largas se descartaron durante el entrenamiento, lo que puede sesgar el comportamiento en contextos muy extensos.
- El nombre del repositorio incluye "gfvak" y "Mixture8", que no se explican en la model card; conviene revisar la provenance del run antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step844
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (Qwen3.8-27B): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
