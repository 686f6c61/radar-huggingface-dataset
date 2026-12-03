# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step723

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step723 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: se destila el comportamiento de un profesor de mayor tamano (Qwen/Qwen3.8-27B) sobre trayectorias que cubren razonamiento, respuesta final y llamadas a herramientas, con especial enfasis en rechazo de peticiones daninas y cumplimiento de politicas de seguridad.

El checkpoint corresponde al update 723 de 964 (1,5 de 2 epocas), por lo que se trata de una instantanea de un entrenamiento en curso y no de un modelo final. El modelo conserva la arquitectura multimodal de Qwen3.5 (torre de vision y cabeza MTP intactas, solo se entreno el modelo de lenguaje), con 4.659.865.088 parametros totales y pesos en bf16.

Su relevancia practica es doble: por un lado, permite estudiar la evolucion del alineamiento de seguridad a lo largo del entrenamiento mediante los 16 checkpoints publicados; por otro, sirve como base para experimentos de safety tuning sobre un modelo de 4B con licencia Apache 2.0 y contexto de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base y mantiene su arquitectura completa: un modelo de lenguaje transformer con proyecciones GDN re-fusionadas en la exportacion, torre de vision sin modificar y cabeza MTP (multi-token prediction) con los pesos originales del base. Solo se actualizaron los parametros del modelo de lenguaje mediante SFT de parametros completos sobre trayectorias generadas por un profesor.

El entrenamiento se realizo con Slime + Megatron-LM en 4x H100 80GB, con computo bf16 y estado del optimizador en fp32. El dataset "mixture-8" consta de 61.625 trayectorias procedentes de 15.454 prompts, con 2 epocas de 482 updates de 128 secuencias cada una. Las fuentes incluyen star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). El profesor fue Qwen/Qwen3.8-27B, con cuatro respuestas muestreadas por prompt y conservacion de todas las validas. La perdida se calculo sobre el razonamiento, la respuesta final y las llamadas a herramientas. Se uso learning rate pico de 1e-05 con warmup lineal del 10% y decaimiento coseno hasta 2e-06, Adam con betas [0,9; 0,95], eps 1e-08, weight decay 0,1 y grad clip 1,0. Las trayectorias que excedian los 32.768 tokens se excluyeron completas, nunca se truncaron.

## Capacidades

- Generacion de texto conversacional con plantilla de chat nativa y modo thinking activable.
- Razonamiento multi-paso, con perdida supervisada explicitamente sobre la cadena de razonamiento.
- Llamadas a herramientas (tool calling / function calling), entrenadas como parte de las trayectorias.
- Comportamiento alineado en seguridad: rechazo de peticiones daninas y respuestas benignas ante prompts de doble uso.
- Capacidad multimodal heredada del base (image-text-to-text), aunque la torre de vision no fue entrenada en este SFT.
- Soporte de contexto largo de hasta 32.768 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de safety tuning: comparar este checkpoint intermedio con los otros 15 publicados (updates 60 a 964) para medir como evoluciona la tasa de rechazo y la utilidad a lo largo del entrenamiento.
- Filtrado de contenido en pipelines de generacion: usar el modelo como clasificador generativo o generador de rechazos ante prompts daninos en un sistema de moderacion, aprovechando su entrenamiento sobre gapfill_harmful y wildjailbreak_benign.
- Generacion de codigo con conciencia de seguridad: el dataset incluye codesafetybench y magicoder, por lo que el modelo puede integrarse en asistentes de codigo que deban evitar sugerencias inseguras y llamar a herramientas de analisis.
- Investigacion sobre destilacion de profesores grandes: el checkpoint permite estudiar como se transfiere el comportamiento de un modelo de 27B a uno de 4B en tareas de alineamiento.
- Base para posteriores etapas de alineamiento: al ser un checkpoint intermedio con licencia Apache 2.0, sirve como punto de partida para DPO, RLHF u otras tecnicas sobre un modelo de 4B.
- Experimentos de contexto largo: con 32.768 tokens de ventana puede procesar conversaciones multi-turno extensas o documentos largos en tareas de evaluacion de seguridad.
- Despliegue en entornos con recursos limitados: sus 4,66B de parametros permiten inferencia en una sola GPU consumer de gama alta con cuantizacion, aunque no se publican pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-24 GB para contexto largo.
- GPU recomendadas: el entrenamiento se realizo en 4x H100 80GB; para inferencia basta una H100, A100 40GB o similar.
- GPU consumer: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 12-16 GB seria necesaria cuantizacion, no publicada en el repo.
- Opciones de despliegue: transformers (probado por el autor con `device_map="auto"`); vLLM, llama.cpp, Ollama o TGI no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Checkpoint intermedio de SFT de seguridad, multimodal heredado |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | Apache 2.0 | Modelo base sin alinear; referencia directa de partida |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | Profesor usado para destilar las trayectorias; mucho mayor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (update 723 de 964, 1,5 de 2 epocas): no es un modelo final y su comportamiento puede ser inestable o incompleto.
- Solo se entreno el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos del base, por lo que las capacidades multimodales no estan alineadas.
- Riesgo de alucinacion inherente a un modelo de 4B destilado; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; el entrenamiento se realizo con plantilla de chat del base y system prompt en ingles.
- El dataset incluye fuentes de contenido danino (gapfill_harmful, wildjailbreak_benign), lo que puede introducir comportamientos residuales no deseados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni evaluaciones de produccion; conviene validar el modelo en el dominio de despliegue.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step723
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/thkim0305-SNU
- Profesor (Qwen3.8-27B): no disponible como enlace verificado en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
