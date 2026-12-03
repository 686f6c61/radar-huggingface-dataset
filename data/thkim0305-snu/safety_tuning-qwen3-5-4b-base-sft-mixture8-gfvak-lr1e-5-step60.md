# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step60

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step60 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo es el alineamiento de seguridad: el modelo se entrena sobre trayectorias destiladas de un profesor mayor, Qwen/Qwen3.8-27B, para aprender a razonar y responder de forma segura ante prompts benignos, adversarios y de codigo potencialmente peligroso.

El checkpoint corresponde al update de optimizador numero 60 de un total de 964 (0,124 de 2 epocas), por lo que se trata de una instantanea de entrenamiento en curso, no de un modelo final. Se entrena con parametros completos sobre 61.625 trayectorias derivadas de 15.454 prompts, con una longitud de contexto de 32.768 tokens.

Arquitectura Qwen3.5 con torre de vision y cabeza MTP (multi-token prediction) heredadas del modelo base sin modificar; solo se entrena el modelo de lenguaje. Los pesos se distribuyen en bf16 en formato safetensors con la clase `Qwen3_5ForConditionalGeneration`, por lo que carga igual que el modelo base. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (Qwen3_5ForConditionalGeneration) con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal (image-text-to-text) con torre de vision y cabeza de prediccion multi-token (MTP). En este checkpoint solo se actualizan los pesos del modelo de lenguaje mediante SFT de parametros completos; la torre de vision y la cabeza MTP conservan los pesos originales del base. El entrenamiento se realiza con Slime + Megatron-LM, con computo en bf16 y estado del optimizador en fp32, sobre 4 GPU H100 de 80 GB.

Los datos consisten en 61.625 trayectorias generadas por el profesor Qwen3.8-27B (cuatro respuestas muestreadas por prompt, conservando todas las validas) a partir de 15.454 prompts. La mezcla "mixture-8" combina fuentes como star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. Se usa el chat template nativo del base con system prompt "You are a helpful assistant." y thinking activado, sin Model Spec. Hiperparametros: learning rate 1e-5 con warmup lineal del 10% y decaimiento coseno a 2e-6, Adam betas [0.9, 0.95], eps 1e-8, weight decay 0.1, grad clip 1.0. Las trayectorias que exceden 32.768 tokens se excluyen completas, nunca se truncan.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento (thinking) activable mediante el chat template.
- Razonamiento de seguridad: respuesta ante prompts benignos, adversarios y de jailbreak (fuentes wildjailbreak_benign, gapfill_harmful).
- Generacion y evaluacion de codigo, incluyendo codigo potencialmente peligroso (codesafetybench, magicoder).
- Soporte de llamadas a herramientas (tool calling), ya que la perdida se aplica sobre las tool calls de las trayectorias del profesor.
- Capacidad multimodal heredada del base (image-text-to-text), aunque la torre de vision no se ha entrenado en este checkpoint.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Alineamiento de valores: entrenado sobre values_as_knowledge y difficult_advice.

## Casos de uso

- Evaluacion de alineamiento de seguridad: sirve como checkpoint intermedio para medir la evolucion del comportamiento seguro a lo largo del entrenamiento y comparar con los checkpoints posteriores (121, 181, 241, etc.).
- Filtrado y moderacion de contenido: el modelo puede clasificar y reescribir respuestas ante prompts adversarios, aprovechando su entrenamiento sobre wildjailbreak_benign y gapfill_harmful.
- Investigacion en destilacion: permite estudiar como un estudiante de 4,66 mil millones de parametros absorbe trayectorias de un profesor de 27 mil millones en tareas de seguridad.
- Generacion de codigo seguro: util para pipelines que necesitan detectar o reescribir fragmentos de codigo peligroso, dado el entrenamiento sobre codesafetybench.
- Asistente conversacional con razonamiento explicito: el modo thinking permite trazar el razonamiento antes de la respuesta, util en entornos de auditoria.
- Experimentos de tool calling: al haberse entrenado con perdida sobre llamadas a herramientas, sirve para prototipar agentes que invocan funciones dentro de flujos de seguridad.
- Base para posteriores etapas de SFT o RLHF: al ser un checkpoint intermedio, es punto de partida para continuar el entrenamiento o aplicar tecnicas de preferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (el repositorio ocupa 9,3 GB), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB para contexto moderado.
- GPU recomendadas: H100 80 GB (usadas en el entrenamiento, 4 unidades), A100 80 GB; para inferencia cabe en RTX 4090 (24 GB) en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantizacion (no se publican pesos cuantizados).
- Opciones de despliegue: transformers (uso documentado con `Qwen3_5ForConditionalGeneration`), vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles; el entrenamiento uso 4x H100 80 GB con batches de 128 secuencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step60 | 4,66 B | 32.768 | Apache 2.0 | Hugging Face (177 descargas) |
| Qwen/Qwen3.5-4B-Base (modelo base) | 4,66 B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (profesor) | 27 B (aproximado por nombre) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (60 de 964 updates, 0,124 de 2 epocas): el entrenamiento esta en curso y el modelo no debe considerarse final ni listo para produccion.
- Riesgo de alucinacion inherente a un modelo de 4,66 B entrenado sobre trayectorias destiladas; no se han publicado evaluaciones que lo cuantifiquen.
- La torre de vision y la cabeza MTP no se han entrenado, por lo que las capacidades multimodales son las del base sin ajuste.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Sesgos: no documentados en la model card; el dataset incluye fuentes de seguridad y de valores, pero no se reporta analisis de sesgos.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigacion conviene validar el comportamiento antes de desplegarlo.
- El modelo depende del chat template nativo con thinking activado; usos fuera de ese formato pueden degradar el comportamiento.
- Solo 177 descargas y 0 likes: ecosistema muy limitado, sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step60
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referenciado en la model card): Qwen/Qwen3.8-27B
