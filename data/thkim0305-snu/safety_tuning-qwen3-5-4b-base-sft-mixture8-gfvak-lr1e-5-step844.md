# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step844

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step844 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo no es un lanzamiento final: se trata de una instantánea del entrenamiento en el paso 844 de 964 actualizaciones del optimizador (1,75 de 2 épocas), por lo que el proceso de entrenamiento seguía en curso en el momento de la exportación. Su propósito declarado es el alineamiento de seguridad (safety tuning) mediante destilación de trayectorias generadas por un modelo profesor de mayor tamaño, Qwen/Qwen3.8-27B.

El modelo conserva la arquitectura multimodal de la base Qwen3.5, con un total de 4.659.865.088 parámetros en pesos bf16. Solo se entrenó el modelo de lenguaje; la torre de visión y la cabeza MTP permanecen con los pesos originales sin tocar, de modo que el checkpoint carga exactamente igual que el modelo base. El contexto de entrenamiento fue de 32.768 tokens y los pesos se distribuyen en formato safetensors bajo licencia Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta una técnica concreta de safety tuning mediante SFT sobre trayectorias destiladas de un profesor mayor con múltiples muestras por prompt; por otro lado, advierte de que se trata de un artefacto de investigación intermedio, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal, clase `Qwen3_5ForConditionalGeneration`; incluye torre de visión y cabeza MTP) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, una arquitectura transformer multimodal de la familia Qwen3.5 que incluye una torre de visión y una cabeza MTP (multi-token prediction). En este checkpoint solo se actualizaron los pesos del modelo de lenguaje; la torre de visión y la cabeza MTP se copiaron intactas desde la base, y las proyecciones GDN se volvieron a fusionar durante la exportación desde el formato Megatron torch_dist al formato Hugging Face.

El entrenamiento consistió en SFT de parámetros completos sobre trayectorias generadas por el profesor Qwen3.8-27B (cuatro respuestas muestreadas por prompt, conservando todas las válidas). El conjunto mixture-8 comprende 61.625 trayectorias procedentes de 15.454 prompts, con fuentes como star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). La pérdida se calculó sobre el razonamiento, la respuesta final y las llamadas a herramientas. Se usó el framework Slime + Megatron-LM con cómputo bf16 y estado del optimizador en fp32, tasa de aprendizaje pico de 1e-05 con calentamiento lineal del 10 % y decaimiento coseno hasta 2e-06, Adam con betas [0,9; 0,95], eps 1e-08, weight decay 0,1 y recorte de gradiente 1,0. El entrenamiento se ejecutó en 4 GPU H100 de 80 GB. Las trayectorias más largas que el contexto se excluyeron por completo, nunca se truncaron.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado mediante la plantilla de chat nativa (`enable_thinking=True`).
- Generación de código, con datos de entrenamiento específicos de seguridad en código (codesafetybench, magicoder).
- Llamadas a herramientas (tool calls): la pérdida de entrenamiento incluye las llamadas a herramientas, por lo que el modelo está expuesto a ese formato.
- Comportamiento seguro y rechazo de peticiones dañinas, gracias a las fuentes gapfill_harmful y difficult_advice.
- Capacidad multimodal heredada de la base (torre de visión intacta), aunque no fue entrenada en este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de audio ni de agentes multi-paso más allá de lo implícito en las trayectorias de entrenamiento.

## Casos de uso

- Investigación en safety tuning: sirve como punto de comparación intermedio para estudiar la evolución del alineamiento de seguridad a lo largo de las épocas de entrenamiento, ya que se publican checkpoints en los pasos 60, 121, 181, 241, 301, 362, 422, 482, 542, 603, 663, 723, 783, 844, 904 y 964.
- Evaluación de destilación de profesor a alumno: permite medir cuánto del comportamiento de Qwen3.8-27B se transfiere a un modelo de 4B mediante SFT sobre trayectorias.
- Clasificación y filtrado de contenido dañino en pipelines de datos: el modelo puede usarse para generar rechazos o respuestas seguras ante prompts de jailbreak (wildjailbreak_benign, gapfill_harmful).
- Generación de código con restricciones de seguridad: útil para probar si el ajuste de seguridad degrada la capacidad de programación en tareas de codesafetybench y magicoder.
- Estudio de la plantilla de chat y el modo thinking: permite analizar cómo interactúa el modo thinking nativo con el alineamiento de seguridad.
- Base para experimentos de continuación del entrenamiento: al ser un checkpoint intermedio, es un punto de partida para reanudar o modificar el SFT con otras mezclas de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para los pesos (4,66 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16 GB para contexto moderado.
- GPU recomendadas: H100 80 GB (usada en el entrenamiento), A100 40/80 GB; para inferencia en bf16 una RTX 4090 de 24 GB es suficiente para contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización (aunque no se publican pesos cuantizados).
- Opciones de despliegue: transformers (según el ejemplo de la model card), y presumiblemente vLLM, TGI o llama.cpp si se generan pesos GGUF, aunque no se documenta soporte explícito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step844 | 4,66 B | 32.768 | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base (modelo base) | 4 B (aprox.) | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (profesor) | 27 B (aprox.) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 844 de 964), no un modelo final; el entrenamiento seguía en curso y su comportamiento puede ser inestable o incompleto.
- Solo se entrenó el modelo de lenguaje; la torre de visión y la cabeza MTP conservan los pesos base, por lo que las capacidades multimodales no están ajustadas.
- Riesgo de alucinación inherente a los modelos de lenguaje de 4B, agravado por el modo thinking.
- Sesgos: no documentados explícitamente, pero heredados de los datos de destilación del profesor Qwen3.8-27B y de las fuentes de seguridad utilizadas.
- Idiomas soportados no especificados; el entrenamiento se realizó con la plantilla de chat nativa en inglés ("You are a helpful assistant.").
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-4B-Base conviene revisar la licencia del modelo base enlazada en la model card.
- No apto para producción sin una evaluación de seguridad independiente: el objetivo declarado es el alineamiento de seguridad, pero no se aportan métricas que lo validen.
- Las trayectorias más largas que 32.768 tokens fueron excluidas, lo que puede sesgar el modelo hacia respuestas de longitud acotada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step844
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
