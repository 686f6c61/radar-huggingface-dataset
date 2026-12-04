# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step362

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo se ha entrenado con el objetivo de mejorar el comportamiento de seguridad y la alineación del modelo base, destilando trayectorias generadas por un profesor de mayor tamaño (Qwen3.8-27B) sobre un conjunto de datos de seguridad denominado "mixture-8". Se trata de un snapshot del entrenamiento, concretamente tras 362 de 964 actualizaciones del optimizador (aproximadamente 0,751 de 2 épocas), por lo que no es un modelo final.

El checkpoint conserva la arquitectura original del modelo base Qwen3.5-4B, con 4.659.865.088 parámetros totales en formato bf16 y una longitud de contexto de entrenamiento de 32.768 tokens. Solo se ha entrenado el modelo de lenguaje; la torre de visión y la cabeza MTP permanecen con los pesos originales sin modificar. Esto implica que el modelo mantiene las capacidades multimodales del base (image-text-to-text) aunque no se hayan ajustado específicamente.

La relevancia de este checkpoint es doble: por un lado, documenta una receta de ajuste fino de seguridad con datos destilados de un profesor mayor; por otro, al ser un snapshot intermedio, permite estudiar la evolución del entrenamiento y sirve como punto de partida para experimentos de alineación. Su licencia Apache 2.0 facilita su uso y modificación, aunque al ser un modelo en progreso no se recomienda para producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), con torre de visión y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction), del que se ha ajustado únicamente el modelo de lenguaje. El entrenamiento se realizó con Slime + Megatron-LM, en precisión bf16 con estado del optimizador en fp32, sobre 4 GPU H100 de 80 GB. Se trata de un SFT de parámetros completos sobre trayectorias generadas por un profesor (Qwen3.8-27B), con pérdida calculada sobre el razonamiento, la respuesta final y las llamadas a herramientas.

El conjunto de datos "mixture-8" consta de 61.625 trayectorias provenientes de 15.454 prompts, con 2 épocas y 482 actualizaciones de 128 secuencias cada una. Las fuentes incluyen star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). El profesor generó cuatro respuestas muestreadas por prompt, conservándose todas las válidas. La tasa de aprendizaje fue de 1e-5 con warmup lineal del 10% y decaimiento coseno hasta 2e-6, Adam con betas [0,9, 0,95], weight decay 0,1 y grad clip 1,0. Las trayectorias más largas de 32.768 tokens se excluyeron completas, nunca se truncaron. El prompt del estudiante usa la plantilla nativa del base con system "You are a helpful assistant." y thinking activado.

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking activado por defecto.
- Capacidades multimodales heredadas del base (image-text-to-text), aunque la torre de visión no se ha ajustado.
- Soporte de tool calling / function calling, ya que la pérdida de entrenamiento incluye las llamadas a herramientas.
- Razonamiento multi-paso y agentes, entrenado sobre trayectorias que incluyen razonamiento explícito.
- Comportamiento de seguridad y rechazo de peticiones dañinas, objetivo principal del ajuste.
- Capacidades de código, gracias a la inclusión de datasets como magicoder y codesafetybench.
- Capacidades multilingües: no disponibles (no documentadas en la model card).

## Casos de uso

- Investigación en alineación y seguridad: el checkpoint permite estudiar cómo evoluciona el comportamiento de rechazo y la utilidad a lo largo del entrenamiento, comparando snapshots en distintos pasos (60, 121, 181, etc.).
- Evaluación de destilación de profesores: sirve para analizar la calidad de las trayectorias destiladas de Qwen3.8-27B y su efecto en un estudiante de 4B.
- Punto de partida para ajuste fino adicional: al estar en bf16 y con licencia Apache 2.0, puede continuarse el entrenamiento o aplicarse DPO/RLHF sobre él.
- Generación de código asistida: el modelo ha visto datos de magicoder y codesafetybench, por lo que puede emplearse en tareas de generación y revisión de código con consideraciones de seguridad.
- Moderación y filtrado de contenido: puede utilizarse como componente en pipelines de clasificación de peticiones dañinas, dado su entrenamiento con gapfill_harmful y wildjailbreak_benign.
- Experimentos con tool calling: al incluir llamadas a herramientas en la pérdida, es adecuado para prototipos de agentes que invocan funciones externas.
- Evaluación comparativa de checkpoints intermedios: útil para estudiar el trade-off entre seguridad y capacidad a lo largo del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 16-24 GB para contexto largo.
- GPU recomendadas: H100 80 GB (usada en entrenamiento), A100 40/80 GB; para inferencia, RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16; en GPUs de 16 GB requeriría cuantización (no documentada oficialmente).
- Opciones de despliegue: transformers (librería indicada), potencialmente vLLM, TGI o llama.cpp si se generan cuantizaciones; no se documentan recetas oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66 B | 32.768 | Apache 2.0 | Snapshot intermedio |
| Qwen/Qwen3.5-4B-Base | 4,66 B (aprox.) | no disponible | Apache 2.0 | Modelo base final |
| Qwen3.8-27B (profesor) | 27 B (aprox.) | no disponible | no disponible | Profesor usado para destilación |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (362 de 964 actualizaciones), no un modelo final; su calidad y alineación pueden ser inferiores a las de un modelo completamente entrenado.
- La torre de visión y la cabeza MTP no se han ajustado, por lo que las capacidades multimodales no reflejan el objetivo de seguridad del ajuste.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas.
- Sesgos conocidos: no documentados, pero heredados del modelo base y de los datos del profesor.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Aunque la licencia es Apache 2.0, el uso comercial de un snapshot intermedio no evaluado conlleva riesgos de calidad y seguridad.
- El entrenamiento excluyó trayectorias de más de 32.768 tokens, lo que puede limitar el rendimiento en contextos muy largos.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de mejora en seguridad o utilidad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step362
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
