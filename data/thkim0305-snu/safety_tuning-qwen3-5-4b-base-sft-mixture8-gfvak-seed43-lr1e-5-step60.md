# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step60

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step60 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: se destila el comportamiento de un profesor de mayor tamano (Qwen/Qwen3.8-27B) sobre un conjunto de datos de seguridad denominado "mixture-8", compuesto por trayectorias que cubren razonamiento, respuesta final y llamadas a herramientas. El checkpoint corresponde al paso 60 de 964 actualizaciones del optimizador (0,124 de 2 epocas), por lo que se trata de una instantanea de un entrenamiento en curso y no de un modelo final.

El modelo conserva la arquitectura completa del base: un transformer multimodal con torre de vision y cabeza MTP (multi-token prediction), aunque solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP mantienen los pesos originales intactos. Los pesos se distribuyen en bf16 con el formato `Qwen3_5ForConditionalGeneration` de Hugging Face, de modo que el checkpoint se carga exactamente igual que el modelo base. El total de parametros reales registrados en safetensors es de 4.659.865.088 (aproximadamente 4,66 mil millones).

Su relevancia es fundamentalmente experimental: documenta una receta reproducible de SFT de seguridad con Slime y Megatron-LM sobre Qwen3.5, con contexto de 32.768 tokens y un dataset de 61.625 trayectorias procedentes de 15.454 prompts. No obstante, al ser un checkpoint intermedio con cero descargas y cero likes, no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con torre de vision y cabeza MTP; solo se entrena el modelo de lenguaje |
| Parametros totales | 4.659.865.088 (aprox. 4,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, `Qwen3_5ForConditionalGeneration`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), un transformer multimodal con torre de vision y cabeza de prediccion multi-token (MTP). En este checkpoint solo se han actualizado los pesos del modelo de lenguaje: la torre de vision y la cabeza MTP son los pesos base sin tocar, y las proyecciones GDN se re-fusionaron durante la exportacion desde Megatron a Hugging Face. El entrenamiento es SFT de parametros completos sobre trayectorias generadas por un profesor (Qwen/Qwen3.8-27B, snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las validas. La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. El prompt del estudiante usa la plantilla nativa de chat del base con system "You are a helpful assistant." y modo thinking activado.

El dataset "mixture-8" consta de 61.625 trayectorias procedentes de 15.454 prompts, con fuentes como star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). El entrenamiento se realizo con Slime + Megatron-LM en 4x H100 80GB, computo bf16 con estado del optimizador en fp32, learning rate pico 1e-5 con calentamiento lineal del 10 % y decaimiento coseno hasta 2e-6, Adam con betas [0,9; 0,95], eps 1e-8, weight decay 0,1 y grad clip 1,0. Se planificaron 2 epocas x 482 actualizaciones de 128 secuencias con contexto de 32.768 tokens; las trayectorias mas largas se excluyeron enteras, nunca se truncaron. Este checkpoint corresponde a la actualizacion 60 (0,124 epocas, iteracion Megatron 59).

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking activado mediante la plantilla de chat nativa.
- Generacion de codigo, con presencia de datos de codigo en el dataset (magicoder, codesafetybench).
- Llamadas a herramientas (tool calling): la perdida se calcula explicitamente sobre las llamadas a herramientas, por lo que el modelo aprende ese formato.
- Razonamiento multi-paso, al entrenarse sobre trayectorias que incluyen cadenas de razonamiento.
- Capacidad multimodal heredada del base (torre de vision intacta), aunque no fue entrenada en este SFT.
- Comportamiento orientado a seguridad: el dataset incluye ejemplos benignos y daninos (wildjailbreak_benign, gapfill_harmful, values_as_knowledge) para calibrar respuestas.
- Capacidades multilingues: no disponible (no se documentan idiomas).

## Casos de uso

- Investigacion sobre alineamiento de seguridad: sirve como punto de comparacion intermedio para estudiar como evoluciona el comportamiento de rechazo y utilidad a lo largo de las actualizaciones, ya que se publican checkpoints en los pasos 60, 121, 181, 241, 301, 362, 422, 482, 542, 603, 663, 723, 783, 844, 904 y 964.
- Destilacion de profesores grandes a estudiantes pequenos: la receta documenta como transferir trayectorias de un modelo de 27B a uno de 4,66B, util para equipos que quieran replicar el pipeline con sus propios datos.
- Evaluacion de robustez frente a jailbreaks: al incluir wildjailbreak_benign y gapfill_harmful, permite medir la tasa de rechazo ante prompts adversarios en un checkpoint temprano.
- Generacion de codigo asistida: los datos de magicoder y codesafetybench permiten probar la calidad de codigo generado y su comportamiento ante peticiones potencialmente peligrosas.
- Experimentos de tool calling en agentes: el entrenamiento sobre llamadas a herramientas hace que el modelo sea adecuado para prototipos de agentes con funciones, aunque con las cautelas propias de un checkpoint intermedio.
- Base para posteriores etapas de RLHF/DPO: al ser un SFT intermedio, puede usarse como inicializacion para fases de preferencia, ahorrando computo frente a partir del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (el tamano del repo es de 9,3 GB), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-24 GB para contexto largo.
- GPU recomendadas: el entrenamiento se realizo en 4x H100 80GB; para inferencia basta una GPU con 24 GB o mas (RTX 4090, L40S, A100 40GB). El modelo base se entreno en H100.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas en bf16; en cuantizacion de 8 o 4 bits cabria en GPUs de 12-16 GB, aunque no se documentan variantes cuantizadas oficiales.
- Opciones de despliegue: transformers (documentado en la model card), y previsiblemente vLLM, TGI o llama.cpp si se generan pesos GGUF, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Hugging Face, checkpoint intermedio | SFT de seguridad en curso, 0 descargas |
| Qwen/Qwen3.5-4B-Base | 4,66B (aprox.) | no disponible | Apache 2.0 | Hugging Face | Modelo base sin alineamiento de seguridad |
| Qwen/Qwen3.8-27B (profesor) | 27B (aprox.) | no disponible | no disponible | Hugging Face | Profesor usado para destilar trayectorias |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estos modelos.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 60 de 964 actualizaciones (0,124 de 2 epocas); el modelo no esta terminado y su calidad esta por debajo del checkpoint final.
- Cero descargas y cero likes: no hay validacion externa ni evidencia de uso en produccion.
- Idiomas no documentados: se desconoce el soporte multilingue real mas alla del heredado del base.
- Riesgo de alucinacion: propio de cualquier modelo de 4,66B en tareas de razonamiento y codigo; no se han publicado evaluaciones.
- Sesgos: el dataset incluye fuentes de seguridad (gapfill_harmful, wildjailbreak_benign) que pueden sesgar el comportamiento hacia rechazos excesivos o insuficientes; no se documenta analisis de sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3.5-4B-Base, cuyo enlace de licencia se incluye en la model card.
- La torre de vision y la cabeza MTP no fueron entrenadas: el comportamiento multimodal es el del base y no ha sido ajustado en seguridad.
- No se documentan variantes cuantizadas ni benchmarks; el uso en produccion requeriria evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step60
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Modelo profesor (Qwen3.8-27B): https://huggingface.co/Qwen/Qwen3.8-27B
- Framework Slime: no disponible en la informacion proporcionada
- Framework Megatron-LM: no disponible en la informacion proporcionada
