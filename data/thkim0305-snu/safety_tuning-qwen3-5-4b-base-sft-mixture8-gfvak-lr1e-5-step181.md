# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step181

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step181 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo se entrena con el objetivo de mejorar el comportamiento de seguridad (safety tuning) mediante la destilacion de trayectorias generadas por un modelo profesor de mayor tamano (Qwen3.8-27B). El checkpoint capturado corresponde al update 181 de un total de 964 actualizaciones del optimizador, es decir, aproximadamente el 37,6% de 2 epocas de entrenamiento. No es un modelo final: el entrenamiento seguia en curso en el momento de la exportacion.

Arquitectura basada en transformer multimodal de la familia Qwen3.5, con 4.659.865.088 parametros totales (aproximadamente 4,66 mil millones). Incluye torre de vision y cabeza MTP (multi-token prediction) heredadas sin modificar del modelo base; solo se entreno el modelo de lenguaje. El contexto de entrenamiento fue de 32.768 tokens, con pesos en bf16 y licencia Apache 2.0.

Su relevancia es doble: por un lado, documenta una receta reproducible de safety tuning mediante SFT sobre trayectorias destiladas de un profesor mayor; por otro, al ser un checkpoint intermedio, permite estudiar la evolucion del comportamiento de seguridad a lo largo del entrenamiento (hay checkpoints en los updates 60, 121, 181, 241, 301, 362, 422, 482, 542, 603, 663, 723, 783, 844, 904 y 964).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 (aprox. 4,66 B) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), un transformer multimodal con torre de vision y cabeza de prediccion multi-token (MTP). En este checkpoint solo se entrena el modelo de lenguaje: la torre de vision y la cabeza MTP conservan los pesos originales del base, de modo que el checkpoint se carga exactamente igual que el modelo base. Los pesos se exportaron desde un checkpoint Megatron `torch_dist` (`iter_0000180`) mediante la herramienta `safety_tuning.hf_export`, con re-fusion de las proyecciones GDN, mapeo de nombres de Slime para Qwen3.5 y copia de los pesos de vision/MTP del base con dtypes coincidentes con el indice original.

El entrenamiento consistio en SFT de parametros completos sobre trayectorias de un profesor (Qwen3.8-27B, snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las validas. La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. Se usaron 61.625 trayectorias procedentes de 15.454 prompts, con 2 epocas y 482 actualizaciones de 128 secuencias por epoca. El prompt del estudiante emplea la plantilla nativa de chat del Base con system "You are a helpful assistant." y thinking activado, sin Model Spec. El framework fue Slime + Megatron-LM, con computo en bf16 y estado del optimizador en fp32. Hiperparametros: learning rate pico 1e-5, warmup lineal del 10%, decaimiento coseno hasta 2e-6, Adam con betas [0.9, 0.95] y eps 1e-8, weight decay 0.1 y grad clip 1.0. Las trayectorias que superaban los 32.768 tokens se excluyeron completas, nunca se truncaron.

La mezcla de datos "mixture-8" incluye diez fuentes: star1_gp3 (3.998 trayectorias), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). El run se ejecuto en 4x H100 80GB (GPUs 4-7 de keti_h100_0) y el conjunto de entrenamiento se describe como "no-AgentAlign mixture + STAR-41K new + gap-fill + values-as-knowledge".

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat nativa y modo thinking activable.
- Razonamiento explicito mediante etiquetas think, entrenado sobre trayectorias que incluyen el razonamiento del profesor.
- Llamadas a herramientas (tool calling / function calling): la perdida se aplica sobre las llamadas a herramientas, por lo que el modelo esta entrenado para emitirlas.
- Capacidad multimodal image-text-to-text heredada del base (torre de vision sin entrenar en este checkpoint).
- Comportamiento orientado a seguridad: rechazo de peticiones daninas y respuestas benignas en escenarios de jailbreak, gracias a las fuentes gapfill_harmful, wildjailbreak_benign y values_as_knowledge.
- Generacion de codigo, con datos de magicoder y codesafetybench en la mezcla.
- Prediccion multi-token (MTP) disponible en la arquitectura, aunque la cabeza no se entreno en este checkpoint.
- Capacidades multilingues: no disponible (los idiomas no se documentan en la model card).

## Casos de uso

- Investigacion sobre safety tuning: comparar este checkpoint intermedio (update 181) con los demas snapshots de la serie (60, 121, 241, ..., 964) para trazar como evoluciona la tasa de rechazo y la utilidad a lo largo del entrenamiento.
- Evaluacion de destilacion de trayectorias: analizar en que medida un estudiante de 4,66 B reproduce el comportamiento de seguridad de un profesor de 27 B, usando la mezcla documentada como referencia reproducible.
- Filtrado y moderacion de contenido: desplegar el modelo como clasificador generativo de peticiones potencialmente daninas en un pipeline de moderacion, apoyandose en su entrenamiento con gapfill_harmful y difficult_advice.
- Generacion de codigo asistida con conciencia de seguridad: integrar el modelo en un IDE o pipeline de CI/CD para sugerir parches y, a la vez, senalar practicas inseguras, gracias a los datos de codesafetybench y magicoder.
- Agentes con tool calling en entornos controlados: prototipar agentes multi-paso que emiten llamadas a funciones, ya que la perdida cubre explicitamente las tool calls.
- Analisis de robustez frente a jailbreaks: usar wildjailbreak_benign y star_benign_v2 como base para estudiar la resistencia del modelo a prompts adversarios antes de un despliegue real.
- Base para posteriores ajustes: al estar bajo Apache 2.0 y cargarse como el base, sirve como punto de partida para RLHF/DPO o para SFT especifico de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para los pesos (el repo ocupa 9,3 GB), mas overhead de activaciones y cache KV; en la practica, unos 12-16 GB para contextos moderados.
- Cuantizacion: la model card no publica variantes GGUF ni cuantizadas; habria que generarlas a partir de los safetensors bf16 (por ejemplo, con llama.cpp o GPTQ/AWQ) para reducir VRAM.
- GPU recomendadas: H100 80GB o A100 80GB para entrenamiento y evaluacion a contexto completo (32.768 tokens); para inferencia, A100 40GB, L40S o RTX 4090 24GB son suficientes en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) en bf16; en GPUs de 16 GB requeriria cuantizacion a 8 bits o inferior.
- Opciones de despliegue: transformers (referencia de la model card), vLLM y TGI para servir en produccion; llama.cpp/Ollama tras conversion a GGUF. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se ejecuto en 4x H100 80GB, pero no se documentan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step181 (este) | 4,66 B | 32.768 | Apache 2.0 | Checkpoint intermedio de safety SFT, multimodal, con tool calling |
| Qwen/Qwen3.5-4B-Base | 4,66 B (aprox.) | no disponible | Apache 2.0 | Modelo base sin safety tuning; referencia directa de este checkpoint |
| Qwen/Qwen3.8-27B (profesor) | 27 B (aprox.) | no disponible | no disponible | Profesor usado para destilar las trayectorias; mayor capacidad pero mucho mayor coste de inferencia |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con alternativas de la misma categoria; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 181 de 964 updates (37,6% de 2 epocas). El comportamiento de seguridad y la calidad general pueden ser inestables y no representan el modelo final.
- La torre de vision y la cabeza MTP no se entrenaron; las capacidades multimodales son las del base sin ajuste y pueden no alinearse con el nuevo comportamiento de seguridad.
- Riesgo de alucinacion inherente a los modelos generativos; el SFT sobre trayectorias de un profesor puede transferir errores del profesor al estudiante.
- Sesgos: no se documenta ninguna evaluacion de sesgos; la mezcla incluye datos de seguridad y valores, pero no se reportan metricas de sesgo demografico o cultural.
- Idiomas: no se especifican los idiomas soportados; el entrenamiento se realizo con la plantilla de chat del base y datos mayoritariamente en ingles (fuentes como wildjailbreak, magicoder), por lo que el rendimiento en castellano no esta garantizado.
- Contexto limitado a 32.768 tokens; las trayectorias mas largas se descartaron, lo que puede dejar fuera casos de razonamiento extenso.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigacion sin evaluacion de seguridad publicada, no se recomienda su despliegue en produccion sin una evaluacion de red-teaming propia.
- El nombre del repositorio incluye identificadores de run (`gfvak`, `lr1e-5-step181`) que dificultan su trazabilidad fuera del proyecto original; conviene consultar los demas checkpoints de la serie para elegir el mas adecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step181
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/thkim0305-SNU
- Profesor (Qwen3.8-27B): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o repositorio del proyecto: no disponible
