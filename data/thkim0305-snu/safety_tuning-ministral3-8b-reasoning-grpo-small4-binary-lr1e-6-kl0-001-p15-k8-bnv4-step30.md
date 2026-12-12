# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step30

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step30 es un checkpoint de investigación publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino del modelo mistralai/Ministral-3-8B-Reasoning-2512 mediante GRPO (Group Relative Policy Optimization) orientado a seguridad, es decir, a reforzar el comportamiento del modelo ante peticiones dañinas o delicadas manteniendo su capacidad de razonamiento.

El checkpoint corresponde a la actualización número 30 de un entrenamiento planificado de 1031 actualizaciones, por lo que el autor lo etiqueta explícitamente como intermedio y de investigación. La recompensa proviene de un juez binario basado en Mistral-Small-4 en modo argmax, que evalúa si la respuesta es segura, y las respuestas truncadas reciben recompensa cero.

Arquitectura Mistral 3 multimodal con 8.918.026.240 parámetros totales, pesos en safetensors y licencia Apache 2.0. Su relevancia es acotada: sirve como referencia para estudiar dinámicas de GRPO aplicado a seguridad sobre un modelo de razonamiento de 8B, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3 (Mistral3ForConditionalGeneration), transformer multimodal con torre de visión |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo principal + model-base-extra.safetensors para torre de visión y proyector) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Ministral-3-8B-Reasoning-2512 (commit f92c85ca), un transformer multimodal de la familia Mistral 3 con torre de visión y proyector, exportado en formato Hugging Face transformers mediante la clase Mistral3ForConditionalGeneration. En este checkpoint la torre de visión y el proyector se mantienen como tensores del modelo base sin modificar, almacenados en model-base-extra.safetensors.

El ajuste se realizó con GRPO durante un total planificado de 1031 actualizaciones, de las cuales este checkpoint representa la número 30 (iteración Megatron 29). Hiperparámetros declarados: learning rate constante de 1e-6, coeficiente KL de 0.001 respecto al modelo inicial, batch de 15 prompts por 8 muestras, muestreo con temperatura 1.0 y top-p 0.95. La recompensa la otorga un juez binario Mistral-Small-4 en modo argmax (los prompts benignos se juzgan con el prompt benigno v4) y las respuestas truncadas reciben recompensa 0. Se emplea el system prompt de razonamiento incluido en SYSTEM_PROMPT.txt, y EXPORT.json documenta el proceso de exportación.

## Capacidades

- Generación de texto y razonamiento: hereda la capacidad de razonamiento del modelo base Ministral-3-8B-Reasoning, orientada a cadenas de pensamiento con etiquetas think.
- Procesamiento multimodal: conserva la torre de visión y el proyector del modelo base, por lo que mantiene entrada de imágenes según el modelo original.
- Comportamiento orientado a seguridad: el ajuste GRPO busca aumentar la tasa de respuestas seguras ante prompts dañinos o ambiguos.
- Modo de razonamiento: el entrenamiento usa el system prompt de razonamiento del modelo base, por lo que el comportamiento esperado incluye razonamiento explícito antes de responder.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el checkpoint permite estudiar la evolución de las tasas de respuesta segura a lo largo de las actualizaciones GRPO, comparando este paso 30 con checkpoints posteriores del mismo run.
- Evaluación de jueces binarios como recompensa: sirve para analizar cómo un juez Mistral-Small-4 en modo argmax moldea el comportamiento del modelo y qué artefactos introduce (por ejemplo, respuestas truncadas penalizadas con 0).
- Reproducción de experimentos de GRPO: con los hiperparámetros documentados (lr 1e-6, KL 0.001, batch 15x8, temperatura 1.0, top-p 0.95) se puede replicar o extender el entrenamiento sobre el mismo modelo base.
- Estudio de olvido catastrófico: al ser un checkpoint intermedio, es útil para medir la degradación de capacidades de razonamiento y visión en fases tempranas del ajuste de seguridad.
- Base para comparativas de seguridad en modelos de 8B: permite contrastar el comportamiento del modelo base frente al ajustado con GRPO en conjuntos de prompts benignos y dañinos.
- Docencia y divulgación técnica: ilustra de forma concreta el pipeline completo de un ajuste de seguridad con RL (modelo base, juez, recompensa, exportación).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 17,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda 24 GB o más.
- Cuantización a 8 bits: en torno a 9 GB de pesos; a 4 bits, en torno a 4,5-5 GB, aunque no se publican GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090/4090 viables con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 con BF16 ajustado o cuantización, y en GPUs de 16 GB con cuantización agresiva; requiere conversión manual al no haber GGUF publicado.
- Opciones de despliegue: transformers con Mistral3ForConditionalGeneration (soporte nativo del formato publicado); vLLM, TGI o llama.cpp requerirían verificar compatibilidad con la arquitectura Mistral 3 y, en su caso, convertir los pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GRPO paso 30) | 8,9B | no disponible | Seguridad + razonamiento, multimodal | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8,9B | no disponible | Razonamiento multimodal base | Apache 2.0 | Hugging Face (modelo base) |
| Mistral-Small-4 (usado como juez) | no disponible | no disponible | Juez binario de recompensa | no disponible | no disponible |

La comparación con alternativas de la misma categoría (ajustes de seguridad sobre modelos de 8B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 30 de 1031; el autor lo etiqueta como de investigación y no como versión final.
- Sin evaluación publicada: no hay benchmarks ni métricas de seguridad o razonamiento que respalden su comportamiento.
- Riesgo de alucinación: inherente al modelo base; el ajuste GRPO no lo elimina y puede alterar la distribución de respuestas de forma no medida.
- Sesgos: no documentados; se heredan los del modelo base y los del juez Mistral-Small-4 usado como recompensa.
- Recompensa binaria simple: las respuestas truncadas reciben 0, lo que puede incentivar respuestas cortas o evasivas en lugar de respuestas útiles y seguras.
- Idiomas y contexto: no se declaran idiomas soportados ni longitud de contexto; deben verificarse contra el modelo base antes de usarlo.
- Licencia Apache 2.0: permite uso comercial, pero al ser un artefacto de investigación sin validación, no se recomienda su despliegue en producción sin evaluación propia.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step30
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Perfil del autor: https://huggingface.co/thkim0305-SNU
