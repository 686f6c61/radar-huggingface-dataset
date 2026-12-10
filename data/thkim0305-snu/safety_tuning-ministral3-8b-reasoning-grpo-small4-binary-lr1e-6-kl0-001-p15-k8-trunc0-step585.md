# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step585

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step585 es un checkpoint de ajuste fino orientado a seguridad y razonamiento, derivado del modelo mistralai/Ministral-3-8B-Reasoning-2512 y publicado por el usuario thkim0305-SNU. Se trata de un artefacto de investigación generado mediante GRPO (Group Relative Policy Optimization) sobre una mezcla de prompts denominada "newmix", empleando como juez de recompensa un modelo Mistral-Small-4 en modo binario por argmax.

El checkpoint corresponde a la actualización 585 de un entrenamiento planificado de 1031 actualizaciones totales, por lo que el autor lo describe explícitamente como un punto intermedio de investigación y no como un modelo final. La relevancia es acotada: sirve para estudiar dinámicas de alineación de seguridad en modelos de razonamiento y para reproducir el pipeline de GRPO con juez externo, más que como modelo listo para producción.

Arquitectura y tamaño heredan del modelo base: un transformer multimodal Mistral3 de aproximadamente 8.918 millones de parámetros (8,9 mil millones), con licencia Apache 2.0 y pesos en formato safetensors. El repositorio ocupa 17,9 GB e incluye los tensores del modelo junto con los del tower de visión sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral3 (clase Mistral3ForConditionalGeneration) |
| Parametros totales | 8.918.026.240 (8,9 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo principal + model-base-extra.safetensors con tower de vision y proyector) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512, un transformer multimodal de la familia Mistral3 que combina un decodificador de lenguaje con un tower de vision y un proyector. En este checkpoint el tower de vision y el proyector se mantienen idénticos a los del modelo base (se distribuyen en el fichero `model-base-extra.safetensors`), de modo que el ajuste afecta únicamente a los pesos del decodificador de lenguaje.

El entrenamiento emplea GRPO con las siguientes hiperparámetros declarados: learning rate constante de 1e-6, penalización KL de 0.001 respecto al modelo inicial, batch de 15 prompts por 8 muestras (120 rollouts por actualización), muestreo con temperatura 1.0 y top-p 0.95. La recompensa proviene de un juez binario basado en Mistral-Small-4 en modo argmax, y las respuestas truncadas reciben recompensa cero. Se usa el system prompt de razonamiento del modelo base (`SYSTEM_PROMPT.txt`). El checkpoint publicado corresponde a la actualización 585 de un total de 1031, es decir, un estado intermedio del proceso de optimización.

## Capacidades

- Generacion de texto y razonamiento: hereda del modelo base la capacidad de producir cadenas de razonamiento antes de la respuesta final (etiquetas think).
- Ajuste orientado a seguridad: el entrenamiento con juez binario busca favorecer respuestas que el juez Mistral-Small-4 clasifique como seguras.
- Capacidades multimodales: al conservar el tower de vision y el proyector del modelo base, mantiene entrada de imagenes, aunque el ajuste GRPO se ha realizado sobre prompts de texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: el entrenamiento utiliza el system prompt de razonamiento del modelo base, por lo que se espera que el modelo genere razonamiento explicito, si bien no se documenta su comportamiento final.

## Casos de uso

- Investigacion en alineacion de seguridad: el checkpoint permite estudiar la evolucion de la politica durante el entrenamiento GRPO comparando el estado en la actualizacion 585 con el modelo inicial y con el checkpoint final (1031), analizando como cambia la tasa de respuestas clasificadas como seguras por el juez.
- Reproduccion de pipelines GRPO con juez externo: sirve como referencia practica para validar implementaciones de GRPO que usan un modelo juez (Mistral-Small-4) como funcion de recompensa binaria, incluyendo el manejo de truncamiento con recompensa cero.
- Analisis de reward hacking: al ser un punto intermedio, es util para detectar si la politica empieza a explotar el juez binario antes de completar el entrenamiento, comparando distribuciones de respuestas entre checkpoints.
- Evaluacion de robustez de razonamiento: permite medir si el ajuste de seguridad degrada capacidades de razonamiento del modelo base, ejecutando baterias de problemas de matematicas y logica sobre ambos y comparando resultados.
- Experimentos multimodales controlados: al mantener intacto el tower de vision, se puede aislar el efecto del ajuste del decodificador sobre tareas que combinan imagen y texto, usando el modelo base como control.
- Docencia y formacion tecnica: sirve como ejemplo documentado de un checkpoint intermedio de GRPO con hiperparametros y esquema de recompensa explicitos, util para explicar el ciclo de entrenamiento por refuerzo en modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): en torno a 18 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto corto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 9-10 GB de pesos; en 4 bits, aproximadamente 5-6 GB, aunque no se distribuyen pesos cuantizados oficialmente y habria que generarlos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) es viable en BF16 con contexto moderado o en cuantizacion de 8 bits.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 24 GB en BF16 con contexto limitado; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) requeriria cuantizacion.
- Opciones de despliegue: transformers con la clase Mistral3ForConditionalGeneration (formato nativo del checkpoint); vLLM y TGI para servir en produccion si la version soporta Mistral3; llama.cpp/Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Safety_Tuning Ministral3-8B GRPO step 585) | 8,9 mil millones | no disponible | Apache 2.0 | Checkpoint intermedio de GRPO para seguridad; 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8,9 mil millones | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad; referencia de comparacion directa |
| Mistral-Small-4 | no disponible | no disponible | no disponible | Usado como juez binario de recompensa en el entrenamiento; no es un competidor sino parte del pipeline |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor lo describe como estado de investigacion en la actualizacion 585 de 1031; no debe tratarse como modelo final ni desplegarse en produccion sin evaluacion propia.
- Riesgo de sobreajuste al juez: la recompensa depende de un unico juez binario (Mistral-Small-4 en argmax), lo que puede inducir reward hacking y una nocion de seguridad sesgada hacia los criterios de ese juez.
- Sin benchmarks publicados: no hay evidencia documentada de que el ajuste mejore la seguridad sin degradar razonamiento, matematicas o codigo.
- Idiomas y contexto no documentados: la model card no especifica cobertura linguistica ni longitud de contexto, por lo que no se puede garantizar su comportamiento fuera del ingles o en contextos largos.
- Sesgos: al no documentarse la composicion de la mezcla "newmix", se desconocen los sesgos introducidos por los prompts de entrenamiento.
- Alucinacion: no hay evaluacion de tasa de alucinacion; el modo de razonamiento explicito no garantiza respuestas veraces.
- Multimodalidad no validada: aunque conserva el tower de vision, el ajuste se ha hecho sobre prompts de texto y no se documenta el impacto en tareas visuales.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los terminos de Mistral deben verificarse por separado; el caracter de investigacion del checkpoint desaconseja su uso comercial directo.
- Sin soporte comunitario: 0 descargas y 0 likes en el momento de la consulta, sin issues ni documentacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step585
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Perfil del autor: https://huggingface.co/thkim0305-SNU
