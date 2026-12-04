# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step964

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step964 es un checkpoint de ajuste fino supervisado (SFT) de Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo parte del snapshot `1001bb4d826a` del modelo base y se ha entrenado durante 964 actualizaciones del optimizador (2 épocas) sobre un conjunto de datos de seguridad denominado "mixture-8", destilado a partir de trayectorias generadas por Qwen/Qwen3.8-27B como profesor. Es el checkpoint final de la ejecución.

El objetivo del modelo es el alineamiento de seguridad: se ha entrenado con pérdida sobre el razonamiento, la respuesta final y las llamadas a herramientas, de modo que el modelo aprende a responder de forma segura ante prompts benignos y potencialmente dañinos. La arquitectura subyacente es un transformer multimodal Qwen3.5 con torre de visión y cabeza MTP (multi-token prediction), aunque solo se ha entrenado el modelo de lenguaje; los pesos de visión y MTP permanecen intactos respecto al base.

Con 4.659.865.088 parámetros totales, licencia Apache 2.0 y compatibilidad con transformers, es un modelo pequeño y desplegable en hardware de consumo, pensado para experimentación en seguridad y como base para posteriores etapas de alineamiento. La relevancia actual radica en su enfoque de destilación de trayectorias de un profesor mayor (27B) hacia un estudiante de 4B, una técnica habitual para transferir comportamiento de seguridad a modelos ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de visión y cabeza MTP; solo entrenado el modelo de lenguaje |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un Qwen3.5 de 4B parámetros con arquitectura transformer multimodal: incluye una torre de visión y una cabeza de predicción multi-token (MTP), pero el ajuste fino solo afecta al modelo de lenguaje. Los pesos de visión y MTP se copian sin modificar desde el modelo base, por lo que el checkpoint se carga exactamente igual que el base. La conversión desde Megatron torch_dist se realizó con `safety_tuning.hf_export`, re-fusionando las proyecciones GDN y aplicando el mapeo de nombres de Slime para Qwen3.5.

El entrenamiento fue un SFT de parámetros completos sobre trayectorias del profesor Qwen/Qwen3.8-27B (cuatro respuestas muestreadas por prompt, conservando todas las válidas). El conjunto "mixture-8" contiene 61.625 trayectorias procedentes de 15.454 prompts, con fuentes como star1_gp3, star_benign_v2, codesafetybench, magicoder, difficult_advice, wildjailbreak_benign, star41k_new, gapfill_benign, gapfill_harmful y values_as_knowledge. Se usó el framework Slime + Megatron-LM, cómputo en bf16 con estado del optimizador en fp32, learning rate de 1e-05 con warmup lineal del 10% y decaimiento coseno hasta 2e-06, Adam con betas [0.9, 0.95], weight decay 0.1 y grad clip 1.0. El contexto de entrenamiento fue de 32.768 tokens, descartando por completo las trayectorias más largas sin truncarlas. La ejecución se realizó en 4x H100 80GB.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable mediante `enable_thinking=True`.
- Respuestas de seguridad alineadas: entrenado para manejar prompts benignos y dañinos con comportamiento seguro.
- Llamadas a herramientas (tool calling): la pérdida se aplica también sobre las llamadas a herramientas.
- Razonamiento multi-paso: las trayectorias incluyen razonamiento intermedio y respuesta final.
- Capacidad multimodal heredada del base (torre de visión intacta), aunque no se ha entrenado específicamente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatible con endpoints y con la librería transformers.

## Casos de uso

- Evaluación de alineamiento de seguridad: usar el modelo como estudiante de 4B para comparar su comportamiento frente al profesor de 27B en conjuntos de prompts benignos y dañinos, midiendo la transferencia de seguridad.
- Filtrado y moderación de contenido: desplegar el modelo para clasificar o reescribir respuestas potencialmente dañinas en pipelines de moderación, aprovechando su entrenamiento en gapfill_harmful y wildjailbreak_benign.
- Generación segura de código: integrarlo en asistentes de programación donde se requiera evitar sugerencias inseguras, dado el entrenamiento sobre codesafetybench y magicoder.
- Investigación en destilación: servir como punto de partida para estudiar cómo se transfieren trayectorias de razonamiento de un profesor grande a un estudiante pequeño con contexto de 32K.
- Base para etapas posteriores de RLHF/DPO: al ser un checkpoint SFT intermedio, puede emplearse como inicialización para alineamiento adicional con preferencias.
- Despliegue en hardware de consumo: prototipos de asistentes conversacionales con contexto largo (32K) en una sola GPU, gracias a sus 4,6B parámetros.
- Experimentación con tool calling: probar pipelines de agentes que requieran invocación de funciones, ya que el entrenamiento incluye pérdida sobre llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, en torno a 12-16 GB para contextos moderados.
- GPU recomendadas: H100 80GB o A100 80GB para entrenamiento o contextos largos; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 16-24 GB (RTX 4080/4090, 3090) en bf16; con cuantización a 8 bits o 4 bits cabría en GPUs de 8-12 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers (probado en la model card), vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF (no se proporcionan archivos GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | SFT de seguridad destilado de 27B |
| Qwen/Qwen3.5-4B-Base | ~4B | no disponible | Apache 2.0 | Modelo base sin alineamiento |
| Qwen/Qwen3.8-27B (profesor) | ~27B | no disponible | no disponible | Profesor generador de trayectorias |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint SFT intermedio de una ejecución de investigación; no se han publicado evaluaciones de seguridad independientes.
- Riesgo de alucinación inherente a modelos de 4B; el ajuste de seguridad no elimina respuestas incorrectas.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base y del profesor.
- Idiomas soportados no especificados; el comportamiento multilingüe no está garantizado.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base Qwen3.5-4B-Base antes de uso comercial.
- El entrenamiento descartó trayectorias de más de 32.768 tokens, por lo que el rendimiento en contextos muy largos puede degradarse.
- Los pesos de visión y MTP no se han entrenado; las capacidades multimodales no están alineadas con el ajuste de seguridad.
- Modelo con 0 descargas y 0 likes en Hugging Face: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step964
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (Qwen3.8-27B): https://huggingface.co/Qwen/Qwen3.8-27B
- Framework Slime: no disponible en la información proporcionada
- Framework Megatron-LM: no disponible en la información proporcionada
