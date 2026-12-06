# ngqtrung/M3OPD-Warmup-MixRL-9B

## Resumen

M3OPD-Warmup-MixRL-9B es un modelo multimodal de razonamiento (image-text-to-text) desarrollado por Nguyen Quang Trung y colaboradores, presentado como una de las variantes de receta del paper "M3OPD-Reasoner: An Open Recipe for Post-Training Multimodal Reasoning with Multi-Teacher On-Policy Distillation" (arXiv:2611.23034). Se trata de un fine-tune de Qwen/Qwen3.5-9B que combina un calentamiento SFT con una etapa de aprendizaje por refuerzo (GSPO) sobre el conjunto completo de prompts del dataset M3OPD-RL-193K, partiendo del estudiante M3OPD-Warmup-MOPD-9B.

El modelo hereda integramente la arquitectura, tokenizador, procesador y plantilla de chat de Qwen3.5-9B, con 9.409.813.744 parametros totales y un repositorio de 18,8 GB en safetensors. Su proposito es servir como checkpoint intermedio reproducible dentro de una receta abierta de post-entrenamiento para razonamiento multimodal, no como modelo final del paper (ese rol lo ocupa M3OPD-Reasoner-9B).

Es relevante porque publica de forma abierta tanto los datos (M3OPD-SFT-1.35M y M3OPD-RL-193K) como los checkpoints intermedios de cada etapa, lo que permite a investigadores reproducir y auditar el pipeline completo de destilacion on-policy multi-profesor seguida de RL. La licencia es Apache 2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (valor usado en el ejemplo de despliegue con vLLM); maximo nativo no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar al usar arquitectura Qwen3.5) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de Qwen3.5-9B, incluyendo su procesador multimodal y su plantilla de chat nativa. El pipeline de entrenamiento consta de dos fases visibles en esta variante: primero un calentamiento SFT sobre M3OPD-SFT-1.35M (1,35 millones de ejemplos), que produce el checkpoint M3OPD-Warmup-MOPD-9B, y despues una fase de aprendizaje por refuerzo con el algoritmo GSPO aplicado sobre todos los prompts de M3OPD-RL-193K (193.000 prompts). El modelo forma parte de una receta mas amplia de destilacion on-policy multi-profesor (MOPD), en la que un estudiante aprende de varios profesores.

La innovacion metodologica principal es la combinacion de destilacion on-policy con multiples profesores y RL posterior, documentada de forma abierta junto con los datos y el codigo. El entrenamiento y la evaluacion se realizan con la plantilla de chat nativa de Qwen3.5, modo thinking activado, sin system prompt y con una linea de formato de respuesta tras la pregunta (por ejemplo, la indicacion de incluir la respuesta final en una caja). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas como DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto y produce razonamiento en modo thinking.
- Razonamiento multi-paso: disenado explicitamente para tareas de razonamiento multimodal con cadenas de pensamiento.
- Formato de respuesta controlable mediante instrucciones de formato (por ejemplo, respuesta final en caja).
- Compatibilidad con el ecosistema Qwen3.5: tokenizador, procesador y plantilla de chat identicos al modelo base.
- Despliegue en Transformers, vLLM y SGLang, segun indica la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no se detallan).
- Capacidades de audio: no disponible.

## Casos de uso

- Investigacion en post-entrenamiento: sirve como checkpoint intermedio reproducible para estudiar el efecto del calentamiento SFT seguido de GSPO sobre un estudiante multimodal, comparandolo con M3OPD-Warmup-MOPD-9B y con el modelo final M3OPD-Reasoner-9B.
- Razonamiento sobre documentos con imagenes: al aceptar image-text-to-text y contexto de hasta 40.960 tokens, puede emplearse para responder preguntas que requieren leer graficos, tablas o capturas junto con texto largo.
- Evaluacion de recetas de RL: util para replicar experimentos de GSPO sobre el dataset M3OPD-RL-193K y medir el impacto de distintos hiperparametros en tareas de razonamiento.
- Generacion de razonamiento con formato controlado: la plantilla permite exigir la respuesta final en un formato concreto, lo que facilita la integracion en pipelines de evaluacion automatica.
- Base para fine-tuning posterior: al compartir arquitectura y licencia Apache 2.0 con Qwen3.5-9B, puede adaptarse a dominios especificos (educacion, analisis de documentos tecnicos) partiendo de un modelo ya entrenado en razonamiento multimodal.
- Despliegue en infraestructura existente de Qwen3.5: cualquier entorno que ya sirva Qwen3.5-9B con vLLM o SGLang puede alojar este checkpoint sin cambios de arquitectura, lo que simplifica pruebas A/B en produccion.
- Estudio de destilacion multi-profesor: permite analizar como influyen los profesores y la fase on-policy en el comportamiento final del estudiante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud para un modelo denso de ~9,4 mil millones de parametros: en FP16/BF16 los pesos ocupan aproximadamente 18,8 GB, por lo que se necesitan al menos 20-24 GB de VRAM solo para pesos; en cuantizacion de 8 bits, alrededor de 10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones, no datos publicados por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en A100 (40/80 GB), H100, L40S y en GPUs de consumo de gama alta con 24 GB o mas.
- Cabe en GPU de consumo: probablemente si en modelos con 24 GB o mas en cuantizacion de 8 o 4 bits; en FP16 requeriria GPUs de 24 GB con margen ajustado o superiores (estimacion, no confirmada).
- Opciones de despliegue: Transformers, vLLM (`vllm serve ngqtrung/M3OPD-Warmup-MixRL-9B --max-model-len 40960`) y SGLang, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M3OPD-Warmup-MixRL-9B | 9,41 mil millones | 40.960 (usado en despliegue) | Razonamiento multimodal, SFT + GSPO | Apache 2.0 | Hugging Face |
| M3OPD-Warmup-MOPD-9B | no disponible | no disponible | Checkpoint previo de la misma receta (solo calentamiento y destilacion) | Apache 2.0 (heredada) | Hugging Face |
| M3OPD-Reasoner-9B | no disponible | no disponible | Modelo principal del paper | Apache 2.0 (heredada) | Hugging Face |
| Qwen3.5-9B | ~9 mil millones (base) | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de una receta de investigacion, no el modelo principal del paper; su rendimiento final puede ser inferior al de M3OPD-Reasoner-9B.
- No se han publicado benchmarks ni evaluaciones independientes en la informacion disponible, por lo que no hay evidencia cuantitativa de su calidad.
- Riesgo de alucinacion inherente a los modelos generativos y de razonamiento; no se documentan medidas especificas de mitigacion.
- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-9B, puede heredar los sesgos del modelo base y de los datasets de destilacion y RL.
- Idiomas soportados no declarados: no se garantiza un comportamiento multilingue mas alla del que herede del modelo base.
- El contexto maximo nativo no se especifica; el valor de 40.960 tokens corresponde al parametro de despliegue del ejemplo, no necesariamente al limite del modelo.
- Requiere usar la plantilla de chat nativa de Qwen3.5 con thinking activado y el formato de respuesta indicado para reproducir el comportamiento esperado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datasets asociados.
- El modelo tiene muy poca traccion (87 descargas, 0 likes) y fue publicado en noviembre de 2026; no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-Warmup-MixRL-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint previo de la receta: https://huggingface.co/ngqtrung/M3OPD-Warmup-MOPD-9B
- Modelo principal del paper: https://huggingface.co/ngqtrung/M3OPD-Reasoner-9B
- Coleccion de checkpoints: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Paper: https://arxiv.org/abs/2611.23034
- Pagina del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Codigo: https://github.com/ngquangtrung57/M3OPD-Reasoner
