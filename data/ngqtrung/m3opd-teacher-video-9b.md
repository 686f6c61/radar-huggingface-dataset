# ngqtrung/M3OPD-Teacher-Video-9B

## Resumen

M3OPD-Teacher-Video-9B es un modelo multimodal de tipo image-text-to-text desarrollado por ngqtrung como parte de la receta M3OPD-Reasoner, un procedimiento abierto de post-entrenamiento para razonamiento multimodal basado en destilación on-policy con múltiples profesores. El modelo parte de Qwen/Qwen3.5-9B y se especializa como profesor de dominio para la modalidad de vídeo, entrenado con GSPO (Group Sequence Policy Optimization) directamente sobre los prompts de vídeo del dataset M3OPD-RL-193K, sin fase previa de SFT warm-up.

La relevancia del modelo es doble: por un lado, es un artefacto intermedio de una receta de destilación que se usa para transferir capacidad de razonamiento sobre vídeo al modelo estudiante M3OPD-MOPD-9B; por otro, al conservar la arquitectura, tokenizador, procesador y plantilla de chat de Qwen3.5-9B, puede desplegarse directamente en los mismos entornos (Transformers, vLLM, SGLang) sin adaptaciones.

Con 9.409.813.744 parámetros y un repo de 18,8 GB en safetensors, es un modelo de escala media orientado a investigación en post-entrenamiento con RL. Su licencia Apache 2.0 facilita su reutilización, aunque su naturaleza de checkpoint profesor lo hace más adecuado para experimentación que para producto final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (herencia de Qwen3.5-9B, tag qwen3_5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa --max-model-len 40960 |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura, tokenizador, procesador y plantilla de chat de Qwen3.5-9B. Se trata de un transformer multimodal que acepta entradas de imagen y texto y genera texto, con soporte de modo thinking nativo de la plantilla Qwen3.5. No se especifica en la información disponible si emplea atención lineal, decodificación especulativa u otras innovaciones de eficiencia.

El entrenamiento sigue la receta M3OPD-Reasoner: se aplica GSPO (Group Sequence Policy Optimization) directamente sobre Qwen3.5-9B, sin SFT warm-up, usando únicamente los prompts de vídeo del dataset M3OPD-RL-193K (carpeta `video`). El resultado es un profesor de dominio de vídeo que posteriormente se destila, mediante Multi-Teacher On-Policy Distillation (MOPD), en el estudiante M3OPD-MOPD-9B. La evaluación y el entrenamiento usan la plantilla de chat nativa de Qwen3.5 con thinking habilitado, sin system prompt, y una línea de formato de respuesta tras la pregunta (por ejemplo, indicar que la respuesta final vaya dentro de `\boxed{}`). Los datasets asociados son M3OPD-SFT-1.35M y M3OPD-RL-193K.

## Capacidades

- Generación de texto y razonamiento multimodal sobre entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento sobre vídeo como dominio de especialización del profesor.
- Modo thinking nativo de Qwen3.5, con formato de respuesta final delimitado (por ejemplo, `\boxed{}`).
- Razonamiento multi-paso orientado a tareas de RL, entrenado con GSPO sobre prompts de razonamiento.
- Compatibilidad con tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Destilación de capacidad de razonamiento en vídeo: usar este checkpoint como profesor para generar trazas de razonamiento sobre prompts de vídeo y entrenar al estudiante M3OPD-MOPD-9B mediante on-policy distillation, aprovechando que fue entrenado específicamente sobre la carpeta `video` de M3OPD-RL-193K.
- Investigación en RL para multimodal: servir de referencia reproducible para estudiar el efecto de GSPO sin SFT warm-up sobre un modelo base Qwen3.5-9B, comparando con el resto de checkpoints de la colección M3OPD-Reasoner.
- Evaluación de recetas de post-entrenamiento: emplear el modelo como baseline profesor en experimentos que aíslen la contribución de la destilación multi-profesor frente a otros métodos.
- Generación de datos sintéticos de razonamiento sobre vídeo: producir respuestas con formato `\boxed{}` y trazas de pensamiento para ampliar datasets de entrenamiento de modelos más pequeños.
- Prototipado de asistentes que razonan sobre contenido audiovisual: desplegar con vLLM o SGLang (compatible con la plantilla de Qwen3.5) para validar pipelines de pregunta-respuesta sobre vídeo antes de invertir en un modelo de producción.
- Reproducción de resultados académicos: ejecutar el modelo con la configuración descrita en el paper (thinking habilitado, sin system prompt, línea de formato de respuesta) para replicar las evaluaciones del artículo arXiv:2611.23034.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (BF16): aproximadamente 19 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica se recomienda al menos 24 GB para contextos moderados y bastante más para contextos largos.
- El ejemplo oficial de despliegue usa `vllm serve ngqtrung/M3OPD-Teacher-Video-9B --max-model-len 40960`, lo que implica planificar VRAM suficiente para una ventana de 40.960 tokens.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para producción y contextos largos; en consumer, RTX 4090 (24 GB) puede servir con cuantización o contextos reducidos.
- Cabe en GPU consumer: sí, en GPUs de 24 GB como la RTX 4090, previsiblemente con cuantización o limitando la longitud de contexto; no se publican pesos GGUF en el repo.
- Opciones de despliegue: Transformers, vLLM y SGLang (según la model card); llama.cpp y Ollama no están confirmados por falta de pesos GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| M3OPD-Teacher-Video-9B | 9,41 B | no disponible (ejemplo con 40.960) | imagen-texto (especializado en vídeo) | Apache 2.0 | Profesor de la receta M3OPD-Reasoner |
| Qwen/Qwen3.5-9B | 9 B (aprox.) | no disponible | multimodal | no disponible en la información | Modelo base del que deriva |
| M3OPD-MOPD-9B | 9 B (aprox.) | no disponible | multimodal | no disponible en la información | Estudiante destilado del profesor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint profesor intermedio de una receta de destilación, no un modelo final afinado para producto; su comportamiento óptimo está ligado a la configuración de entrenamiento (thinking habilitado, sin system prompt, línea de formato de respuesta).
- Especializado en el dominio de vídeo de M3OPD-RL-193K; su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos generativos multimodales.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe más allá de la del modelo base.
- Longitud de contexto oficial: no declarada en la model card; el valor de 40.960 procede solo del ejemplo de despliegue.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y caveats del modelo base Qwen3.5-9B; conviene revisar la licencia del base antes de producción.
- El repo tiene pocas descargas (112) y cero likes en el momento de la consulta, lo que sugiere validación comunitaria aún limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-Teacher-Video-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo estudiante: https://huggingface.co/ngqtrung/M3OPD-MOPD-9B
- Paper: https://arxiv.org/abs/2611.23034
- Página del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Código: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Colección M3OPD-Reasoner: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
