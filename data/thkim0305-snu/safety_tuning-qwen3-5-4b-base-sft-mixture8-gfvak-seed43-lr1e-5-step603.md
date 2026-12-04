# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step603

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step603 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo resuelve el problema del alineamiento de seguridad en modelos de lenguaje: se ha entrenado sobre trayectorias destiladas de un profesor de mayor tamano (Qwen3.8-27B) para ensenar al modelo a razonar, responder y ejecutar llamadas a herramientas de forma segura ante peticiones benignas y adversarias.

El checkpoint corresponde al paso 603 de 964 actualizaciones del optimizador (1,25 de 2 epocas), por lo que se trata de una instantanea de un entrenamiento aun en curso, no de un modelo final. La arquitectura subyacente es un transformer multimodal Qwen3.5 con torre de vision y cabeza MTP (multi-token prediction), aunque en este ajuste solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos originales del base.

Es relevante porque documenta una receta completa de safety tuning a escala de 4B con datos mixtos (10 fuentes, 61.625 trayectorias), contexto de 32.768 tokens y un pipeline Megatron-LM + Slime reproducible, lo que resulta util para investigadores que estudian alineamiento, destilacion de trayectorias y evaluacion de seguridad en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP; solo se entrena el modelo de lenguaje |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), un transformer multimodal con torre de vision y cabeza de prediccion multi-token (MTP). El ajuste es un SFT de parametros completos sobre el modelo de lenguaje; la torre de vision y la cabeza MTP se copian intactas del base, de modo que el checkpoint carga exactamente igual que el modelo original. El entrenamiento se realizo con Slime + Megatron-LM, con computo en bf16 y estado del optimizador en fp32, sobre 4 GPU H100 de 80 GB.

Los datos consisten en 61.625 trayectorias generadas por el profesor Qwen3.8-27B (snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las validas, a partir de 15.454 prompts. La mezcla "mixture-8" combina diez fuentes: star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. Se empleo un learning rate pico de 1e-5 con calentamiento lineal del 10 % y decaimiento coseno hasta 2e-6, Adam con betas [0.9, 0.95], eps 1e-8, weight decay 0.1 y grad clip 1.0. Las trayectorias mas largas que el contexto de 32.768 tokens se excluyeron completas, nunca se truncaron.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable mediante `enable_thinking=True` en la plantilla de chat.
- Respuestas de seguridad ante prompts benignos y adversarios (jailbreaks, contenido danino, consejo dificil), gracias a la mezcla de datos de seguridad.
- Generacion y evaluacion de codigo, con datos de CodeSafetyBench y Magicoder en el entrenamiento.
- Llamadas a herramientas (tool calling / function calling), ya que la perdida incluye las llamadas a herramientas de las trayectorias del profesor.
- Capacidad multimodal heredada del base (image-text-to-text) a traves de la torre de vision, aunque dicha torre no se ha reentrenado en este checkpoint.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Razonamiento multi-paso y agentes: potencialmente soportado por el formato de trayectorias, sin garantias al ser un checkpoint intermedio.

## Casos de uso

- Investigacion en alineamiento de seguridad: el checkpoint permite analizar como evoluciona la conducta segura a lo largo de los pasos de entrenamiento (hay 16 checkpoints documentados) y comparar curvas de seguridad frente a utilidad.
- Destilacion de trayectorias a escala 4B: sirve como referencia para reproducir la receta de destilacion desde un profesor de 27B a un alumno de 4B con Megatron-LM y Slime.
- Evaluacion de robustez ante jailbreaks: al incluir wildjailbreak_benign y gapfill_harmful, es adecuado para medir la tasa de rechazo y la tasa de falsos rechazos en pruebas de red teaming.
- Generacion de codigo con criterios de seguridad: util en pipelines que necesitan sugerencias de codigo y a la vez deteccion de patrones inseguros, apoyandose en los datos de CodeSafetyBench.
- Asistente conversacional con contexto largo: sus 32.768 tokens permiten gestionar conversaciones multi-turno y documentos extensos en prototipos de atencion al cliente o soporte interno.
- Base para experimentos de post-entrenamiento: al ser un snapshot intermedio con licencia Apache 2.0, se puede reutilizar como punto de partida para DPO, RLHF o ajustes especificos de dominio.
- Evaluacion de modelos multimodales: aunque la torre de vision no se entrena, permite comprobar el comportamiento del modelo de lenguaje sobre entradas imagen-texto heredadas del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para los pesos (4,66 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomiendan 16-24 GB.
- GPU recomendadas: H100 80 GB o A100 80 GB para entrenamiento o inferencia de alta concurrencia; el entrenamiento documentado uso 4x H100 80 GB.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) en bf16; con cuantizacion a 8 bits o 4 bits cabria en 12-16 GB, aunque no se publican pesos cuantizados oficiales.
- Opciones de despliegue: transformers (referencia oficial en la model card), vLLM y TGI para servir en produccion; llama.cpp u Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | ~4,66 B | 32.768 | Apache 2.0 | Checkpoint intermedio de SFT de seguridad, solo LM entrenado |
| Qwen/Qwen3.5-4B-Base | ~4,66 B | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad; referencia directa |
| Qwen/Qwen3.8-27B (profesor) | 27 B (aprox.) | no disponible | no disponible | Profesor usado para destilar las trayectorias; mayor capacidad |
| Alternativas de safety tuning de ~4B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 603 de 964; 1,25 de 2 epocas): el entrenamiento sigue en curso y el modelo no debe tratarse como version final ni como liberacion estable.
- Solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP son pesos del base sin ajustar, por lo que el comportamiento multimodal no esta alineado con los datos de seguridad.
- Riesgo de alucinacion inherente a un modelo de 4,66 mil millones de parametros; no se han publicado evaluaciones que cuantifiquen este riesgo.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de datos destilados de un profesor, puede heredar sesgos de este.
- Idiomas soportados no especificados; no hay garantia de calidad fuera del ingles, idioma predominante en los datasets de seguridad citados.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base Qwen3.5-4B-Base y las condiciones de uso de los datasets de origen antes de un despliegue comercial.
- El uso de datos de seguridad no garantiza robustez ante ataques nuevos; se recomienda validacion propia con red teaming antes de produccion.
- No se publican pesos cuantizados ni artefactos GGUF, lo que limita el despliegue en entornos de bajos recursos sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step603
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (Qwen3.8-27B): https://huggingface.co/Qwen/Qwen3.8-27B
- Slime (framework de entrenamiento): no disponible enlace directo en la informacion proporcionada
- Megatron-LM: no disponible enlace directo en la informacion proporcionada
