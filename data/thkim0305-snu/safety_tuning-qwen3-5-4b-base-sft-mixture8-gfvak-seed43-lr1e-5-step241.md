# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step241

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step241 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo se ha entrenado sobre un conjunto de datos de seguridad denominado "mixture-8", compuesto por 61.625 trayectorias destiladas del modelo profesor Qwen/Qwen3.8-27B. El objetivo es dotar a un modelo de 4B parámetros de comportamientos alineados con la seguridad y el razonamiento multi-paso, incluyendo llamadas a herramientas.

El checkpoint corresponde al paso 241 de 964 actualizaciones del optimizador, es decir, la mitad de la primera época de un entrenamiento planificado a 2 épocas. Por tanto, no es un modelo final sino una instantánea de un proceso en curso. Los pesos se exportan en bf16 con el formato `Qwen3_5ForConditionalGeneration`, manteniendo intactos la torre de visión y la cabeza MTP del modelo base; solo se ha entrenado el modelo de lenguaje.

Su relevancia radica en que documenta una receta completa de SFT de seguridad sobre una arquitectura Qwen3.5 con contexto de 32.768 tokens, usando Slime y Megatron-LM, y en que ofrece un punto de partida reproducible para investigadores interesados en alineamiento de seguridad en modelos pequeños con capacidades multimodales heredadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3_5ForConditionalGeneration), con torre de visión y cabeza MTP heredadas del base |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction), aunque en este ajuste solo se entrena el modelo de lenguaje; la torre de visión y la cabeza MTP conservan los pesos originales del base. El entrenamiento es SFT de parámetros completos sobre trayectorias generadas por un profesor (Qwen/Qwen3.8-27B), con pérdida calculada sobre el razonamiento, la respuesta final y las llamadas a herramientas. Se usa la plantilla de chat nativa del base con system prompt "You are a helpful assistant." y modo thinking activado, sin Model Spec adicional.

La receta emplea Slime + Megatron-LM con cómputo bf16 y estado del optimizador en fp32. El conjunto mixture-8 contiene 61.625 trayectorias procedentes de 15.454 prompts, con fuentes como star1_gp3, star_benign_v2, codesafetybench, magicoder, difficult_advice, wildjailbreak_benign, star41k_new, gapfill_benign, gapfill_harmful y values_as_knowledge. Se planificaron 2 épocas con 482 actualizaciones de 128 secuencias cada una; el checkpoint publicado corresponde a la actualización 241 (0,5 épocas). Hiperparámetros: learning rate pico 1e-5 con warmup lineal del 10% y decaimiento coseno hasta 2e-6, Adam con betas [0,9; 0,95], eps 1e-8, weight decay 0,1 y grad clip 1,0. Las trayectorias que excedían los 32.768 tokens se excluyeron por completo, nunca se truncaron.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat nativa.
- Razonamiento explícito en modo thinking (etiquetas think) heredado del base y reforzado por las trayectorias del profesor.
- Llamadas a herramientas (tool calls) incluidas en la pérdida de entrenamiento.
- Razonamiento multi-paso y capacidad de agente, derivada de las trayectorias de destilación.
- Capacidades de imagen a texto heredadas de la torre de visión del base (no reentrenada en este checkpoint).
- Comportamientos orientados a seguridad: el conjunto de datos incluye fuentes benignas y harmfulness (gapfill_harmful, wildjailbreak_benign, difficult_advice).
- Capacidades multilingües: no disponible (no se documentan idiomas).

## Casos de uso

- Investigación en alineamiento de seguridad: sirve como checkpoint intermedio para estudiar la evolución de comportamientos seguros a lo largo del entrenamiento, comparando con los checkpoints de las actualizaciones 60, 121, 181, 301, etc.
- Evaluación de destilación de profesor a alumno: permite medir cuánto de Qwen3.8-27B se transfiere a un modelo de 4,66B en tareas de seguridad y razonamiento, con contexto de 32.768 tokens.
- Generación de código con conciencia de seguridad: el conjunto incluye codesafetybench y magicoder, por lo que el modelo puede emplearse en pipelines de revisión de código que requieran señalar prácticas inseguras.
- Asistente conversacional con tool calling: la pérdida cubre llamadas a herramientas, lo que permite integrarlo en flujos de agente que consulten APIs externas.
- Análisis de imágenes con texto: al conservar la torre de visión del base, puede procesar entradas image-text-to-text en tareas de descripción o extracción de información.
- Base para posteriores ajustes (RLHF/DPO): al ser un checkpoint intermedio con licencia Apache 2.0, puede usarse como inicialización para etapas posteriores de alineamiento.
- Estudio de robustez ante prompts adversarios: las fuentes wildjailbreak_benign y difficult_advice permiten evaluar la resistencia a jailbreaks en un modelo de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos (4,66B parámetros x 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 16-24 GB para inferencia con contexto largo.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB de pesos; en 4 bits, alrededor de 3 GB (las cuantizaciones no están publicadas, habría que generarlas).
- GPU recomendadas: el entrenamiento se realizó en 4x H100 80GB; para inferencia basta una RTX 4090 (24 GB) en bf16 con contexto moderado, o una RTX 3090/4080 con cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en bf16; en 8 GB solo con cuantización agresiva.
- Opciones de despliegue: transformers (dtype bfloat16, device_map auto), vLLM, TGI, llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Hugging Face | Checkpoint intermedio de SFT de seguridad |
| Qwen/Qwen3.5-4B-Base | 4,66B (aprox.) | no disponible | Apache 2.0 | Hugging Face | Modelo base sin ajuste de seguridad |
| Qwen/Qwen3.8-27B | 27B (aprox.) | no disponible | no disponible | Hugging Face | Profesor usado para destilar trayectorias |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 241 de 964, 0,5 de 2 épocas): el entrenamiento no ha finalizado y el modelo no debe tratarse como versión final.
- Solo se ha entrenado el modelo de lenguaje; la torre de visión y la cabeza MTP conservan pesos del base, por lo que las capacidades multimodales no se han reforzado en este ajuste.
- Riesgo de alucinación inherente a modelos de 4B y a la destilación de trayectorias; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos conocidos: no documentados; el conjunto de datos incluye fuentes de seguridad y benignas, pero no se detalla la composición demográfica o lingüística.
- Idiomas soportados no disponibles; el uso en producción multilingüe requeriría validación adicional.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-4B-Base conviene revisar la licencia del modelo base y sus condiciones.
- Contexto limitado a 32.768 tokens; las trayectorias más largas se excluyeron del entrenamiento, lo que puede reducir el rendimiento en tareas de contexto muy extenso.
- No hay datos publicados de benchmarks, latencia ni throughput; cualquier despliegue en producción debería acompañarse de una evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step241
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
