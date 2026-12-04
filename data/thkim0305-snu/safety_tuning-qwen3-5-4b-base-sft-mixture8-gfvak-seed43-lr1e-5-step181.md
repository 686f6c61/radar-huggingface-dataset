# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step181

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step181 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo se ha entrenado sobre un conjunto de datos de seguridad ("mixture-8") destilado a partir de trayectorias generadas por Qwen/Qwen3.8-27B como profesor. El objetivo es dotar a un modelo de 4.660 millones de parametros de comportamientos mas seguros y alineados, manteniendo las capacidades del modelo base.

El checkpoint corresponde al paso 181 de 964 actualizaciones del optimizador (0,376 de 2 epocas), por lo que se trata de una instantanea de un entrenamiento aun en curso, no de un modelo final. Los pesos se exportan en bf16 con la clase `Qwen3_5ForConditionalGeneration`; solo se ha entrenado el modelo de lenguaje, mientras que la torre de vision y la cabeza MTP conservan los pesos originales del modelo base.

Es relevante por su enfoque de destilacion de seguridad sobre un modelo multimodal compacto de la familia Qwen3.5, con contexto de 32.768 tokens y licencia Apache 2.0, lo que facilita su evaluacion y reutilizacion en investigacion sobre alineamiento y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`Qwen3_5ForConditionalGeneration`), modelo de lenguaje con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de vision y cabeza MTP (multi-token prediction). El ajuste es SFT de parametros completos sobre trayectorias de profesor, con perdida calculada sobre el razonamiento, la respuesta final y las llamadas a herramientas. Se entreno con Slime + Megatron-LM, computo en bf16 y estado del optimizador en fp32. Solo se actualizo el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos del base, por lo que el checkpoint carga igual que el modelo original.

Los datos son 61.625 trayectorias procedentes de 15.454 prompts, generadas por Qwen3.8-27B (cuatro respuestas muestreadas por prompt, conservando todas las validas). El conjunto "mixture-8" incluye fuentes como star41k_new (9.628), gapfill_harmful (9.723), wildjailbreak_benign (7.983), difficult_advice (7.905), gapfill_benign (6.501), values_as_knowledge (4.800), star1_gp3 (3.998), magicoder (3.838), star_benign_v2 (3.651) y codesafetybench (3.598). Se entrenaron 2 epocas (482 actualizaciones de 128 secuencias), con learning rate pico de 1e-5, warmup lineal del 10 %, decaimiento coseno hasta 2e-6, Adam con betas [0,9, 0,95], eps 1e-8, weight decay 0,1 y grad clip 1,0. Las trayectorias mas largas de 32.768 tokens se excluyeron completas, nunca truncadas. El prompt del estudiante usa la plantilla nativa del base con system "You are a helpful assistant." y modo thinking activado, sin Model Spec.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking activable.
- Procesamiento de imagen y texto (image-text-to-text) gracias a la torre de vision heredada del base, aunque no fue entrenada en este SFT.
- Llamadas a herramientas (tool calling): la perdida incluye las llamadas a herramientas de las trayectorias del profesor.
- Razonamiento multi-paso y agentes: entrenado sobre trayectorias con razonamiento y respuesta final.
- Comportamiento orientado a seguridad: datos de jailbreak benigno, consejo dificil y contenido danino para calibrar respuestas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en alineamiento y seguridad: evaluar como un SFT destilado de un profesor mayor modifica el comportamiento de un modelo base de 4B en prompts sensibles, comparando checkpoints intermedios.
- Clasificacion y moderacion de contenido: usar el modelo para generar respuestas controladas ante consultas de riesgo (phishing, consejo dificil) y analizar su calibracion.
- Generacion de codigo seguro: el conjunto incluye codesafetybench y magicoder, por lo que puede emplearse para estudiar la generacion de codigo con sesgo hacia practicas seguras.
- Asistente conversacional con contexto largo: sus 32.768 tokens permiten gestionar dialogos multi-turno extensos en prototipos de investigacion.
- Pipeline de destilacion: servir como estudiante de referencia para comparar recetas de destilacion desde profesores de mayor tamano.
- Evaluacion de tool calling: probar la integracion de llamadas a funciones en agentes de investigacion, dado que la perdida cubre las tool calls.
- Base para experimentos de vision-lenguaje: al conservar la torre de vision, permite estudiar el efecto del SFT de lenguaje sobre tareas image-text-to-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos (4.660 M de parametros x 2 bytes), mas overhead de activaciones y cache KV; con contexto de 32.768 tokens la cache KV incrementa el consumo de forma notable.
- Cuantizacion: no se han publicado versiones GGUF ni cuantizadas; seria necesario generarlas a partir de los safetensors.
- GPU recomendadas: el entrenamiento se realizo en 4x H100 80 GB; para inferencia cabe en GPUs consumer de 24 GB (RTX 4090, RTX 3090) en bf16 con contexto moderado, y en GPUs de 16 GB con cuantizacion de 8 bits (no publicada).
- Despliegue: compatible con transformers (`Qwen3_5ForConditionalGeneration`), y potencialmente con vLLM o TGI si soportan la arquitectura qwen3_5; llama.cpp/Ollama requeririan conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4.660 M | 32.768 | Apache 2.0 | Checkpoint intermedio de SFT de seguridad |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | Profesor usado para generar trayectorias |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 181 de 964, 0,376 de 2 epocas): el entrenamiento sigue en curso y el modelo no debe considerarse final ni validado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Sesgos: no se documentan analisis de sesgo; los datos provienen de un profesor y pueden heredar sus sesgos.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- La torre de vision y la cabeza MTP no fueron entrenadas, por lo que su rendimiento en tareas multimodales no refleja el SFT.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigacion sin evaluacion de seguridad formal, su uso en produccion requiere validacion propia.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step181
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (Qwen3.8-27B): https://huggingface.co/Qwen/Qwen3.8-27B
