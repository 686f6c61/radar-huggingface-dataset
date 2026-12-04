# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step121

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step121 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: se destila el comportamiento de un profesor de mayor tamano (Qwen/Qwen3.8-27B) sobre trayectorias de razonamiento, respuesta final y llamadas a herramientas, con el fin de dotar al modelo de 4B de respuestas mas seguras y alineadas sin perder capacidades generales.

El checkpoint corresponde al update 121 de 964 (0,251 de 2 epocas), por lo que se trata de una instantanea de un entrenamiento aun en curso y no de un modelo final. Los pesos son bf16 en formato Hugging Face `Qwen3_5ForConditionalGeneration`; solo se entreno el modelo de lenguaje, mientras que la torre de vision y la cabeza MTP conservan los pesos base intactos, de modo que el checkpoint se carga exactamente igual que el modelo original.

Con 4.659.865.088 parametros totales y licencia Apache 2.0, resulta relevante para equipos que necesitan un modelo pequeno, desplegable en hardware modesto, con comportamiento de seguridad mejorado y soporte de razonamiento con etiquetas think y tool calling. Su naturaleza de snapshot intermedio exige cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (modelo de lenguaje Qwen3.5 con torre de vision y cabeza MTP) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de vision y cabeza MTP (multi-token prediction). En este checkpoint solo se actualizaron los pesos del modelo de lenguaje mediante SFT de parametros completos sobre trayectorias generadas por un profesor; la torre de vision y la cabeza MTP se copiaron sin modificar desde el modelo base. El entrenamiento se realizo con Slime + Megatron-LM, con computo en bf16 y estado del optimizador en fp32, sobre 4 GPU H100 de 80 GB.

El conjunto de datos "mixture-8" consta de 61.625 trayectorias procedentes de 15.454 prompts, destiladas de Qwen/Qwen3.8-27B (cuatro respuestas muestreadas por prompt, conservando todas las validas). Las fuentes incluyen star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas.

La receta usa una tasa de aprendizaje maxima de 1e-5 con calentamiento lineal del 10 % y decaimiento coseno hasta 2e-6, Adam con betas [0,9; 0,95], eps 1e-8, weight decay 0,1 y recorte de gradiente 1,0. El contexto de entrenamiento es de 32.768 tokens y las trayectorias mas largas se excluyen completas, nunca se truncan. El prompt del estudiante emplea la plantilla nativa de chat del modelo Base con el system prompt "You are a helpful assistant." y thinking activado.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking (etiquetas think) activable mediante la plantilla de chat.
- Generacion de codigo, incluyendo escenarios de seguridad de codigo derivados de codesafetybench y magicoder.
- Tool calling y function calling, ya que la perdida cubre explicitamente las llamadas a herramientas.
- Razonamiento multi-paso y comportamiento de agente, entrenado sobre trayectorias de tipo STAR.
- Capacidades multimodales heredadas del modelo base (image-text-to-text), aunque la torre de vision no se entreno en este checkpoint.
- Comportamiento de seguridad mejorado: rechazo de peticiones daninas y manejo de jailbreaks benignos (wildjailbreak_benign, gapfill_harmful).
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Moderacion y filtrado de contenido: el modelo puede clasificar y reformular respuestas ante peticiones sensibles, aprovechando el entrenamiento sobre gapfill_harmful y wildjailbreak_benign para detectar intentos de jailbreak.
- Asistentes conversacionales con contexto largo: sus 32.768 tokens de ventana permiten mantener dialogos multi-turno extensos con documentacion adjunta.
- Generacion de codigo con conciencia de seguridad: util en pipelines que requieren sugerencias de codigo que eviten patrones peligrosos, gracias al entrenamiento con codesafetybench.
- Agentes con tool calling: integrable en flujos que requieren llamadas a APIs o funciones, ya que la perdida incluye las llamadas a herramientas.
- Evaluacion comparativa de tecnicas de safety tuning: sirve como punto de referencia intermedio para estudiar la evolucion del alineamiento a lo largo de las 964 actualizaciones.
- Despliegue en hardware de gama media: con 4,6B parametros puede ejecutarse en una unica GPU consumer de 24 GB en bf16 o en configuraciones cuantizadas, adecuado para prototipos y entornos con recursos limitados.
- Investigacion sobre destilacion de profesores grandes: permite analizar como un modelo de 4B aproxima el comportamiento de un profesor de 27B en tareas de seguridad y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 16-24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5 GB de pesos; en 4 bits, alrededor de 3 GB (cuantizaciones no documentadas oficialmente).
- GPU recomendadas: H100 80 GB o A100 para entrenamiento e inferencia de referencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 e incluso en GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: transformers (receta oficial de la model card), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Checkpoint intermedio de safety SFT, multimodal base |
| Qwen/Qwen3.5-4B-Base | 4,66B | no disponible | Apache 2.0 | Modelo base sin alineamiento de seguridad especifico |
| Qwen/Qwen3.8-27B (profesor) | 27B (aprox.) | no disponible | no disponible | Profesor usado para destilar las trayectorias |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (update 121 de 964, 0,251 de 2 epocas): no es un modelo final y su comportamiento puede ser inestable o incompleto.
- La torre de vision y la cabeza MTP no se entrenaron, por lo que las capacidades multimodales no se han adaptado al nuevo alineamiento.
- Riesgo de alucinacion inherente a los modelos de 4B, agravado por el estado intermedio del entrenamiento.
- Sesgos: no documentados en la informacion disponible; el dataset incluye fuentes de seguridad y valores, pero no se detalla su composicion demografica o cultural.
- Idiomas soportados no especificados: el comportamiento multilingue no esta garantizado mas alla del modelo base.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base y de los datasets destilados antes de un uso comercial.
- No apto para produccion sin una evaluacion exhaustiva de seguridad y calidad, dado su caracter de snapshot.
- El uso del modo thinking requiere gestionar las etiquetas think en el postprocesado de la salida.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step121
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referencia en la model card): Qwen/Qwen3.8-27B, snapshot `1d4bf0f2ff60`
