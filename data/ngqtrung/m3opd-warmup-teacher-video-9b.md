# ngqtrung/M3OPD-Warmup-Teacher-Video-9B

## Resumen

M3OPD-Warmup-Teacher-Video-9B es un modelo multimodal de tipo image-text-to-text desarrollado por Nguyen Quang Trung (usuario `ngqtrung`) como parte del proyecto M3OPD-Reasoner, una receta abierta de post-entrenamiento para razonamiento multimodal basada en destilación on-policy con multiples profesores. El modelo parte de Qwen3.5-9B y se especializa como profesor de dominio para la modalidad de video: primero recibe un calentamiento SFT sobre los datos de video de M3OPD-SFT-1.35M y despues se optimiza con GSPO sobre los prompts de video de M3OPD-RL-193K.

La relevancia del modelo es metodologica mas que de producto final: se trata de una variante comparativa de la receta principal, que en su version canonica utiliza profesores sin calentamiento previo (M3OPD-Teacher-*-9B). Este checkpoint permite evaluar si un warm-up SFT antes del refuerzo mejora la calidad del profesor de video dentro del pipeline de destilacion.

Con 9.409.813.744 parametros y arquitectura, tokenizer, processor y chat template identicos a Qwen3.5-9B, el modelo se ejecuta en los mismos entornos que su base (Transformers, vLLM, SGLang) y hereda la licencia Apache 2.0. El repositorio ocupa 18,8 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-9B); tag de libreria `qwen3_5` |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens (valor usado en el ejemplo de despliegue con `--max-model-len`) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precision original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza integramente la arquitectura de Qwen3.5-9B, incluyendo tokenizer, processor y chat template, por lo que no introduce cambios estructurales respecto a la base. La especializacion se produce exclusivamente en la fase de post-entrenamiento. El pipeline consta de dos etapas: un calentamiento SFT sobre los datos de video del dataset M3OPD-SFT-1.35M (1,35 millones de ejemplos) y, a continuacion, un ajuste con GSPO (Group Sequence Policy Optimization) sobre los prompts de video del dataset M3OPD-RL-193K (193.000 ejemplos), en concreto la carpeta `video`.

El modelo se entrena y evalua con el chat template nativo de Qwen3.5, con el modo de razonamiento activado (thinking enabled), sin system prompt y con una linea de formato de respuesta tras la pregunta, por ejemplo `Put your final answer within \boxed{}.`. Forma parte del marco M3OPD-Reasoner, que emplea destilacion on-policy con multiples profesores de dominio para construir un razonador multimodal; este checkpoint es la variante "warm-up" del profesor de video, mientras que la receta principal usa profesores sin calentamiento.

## Capacidades

- Razonamiento multimodal sobre video: procesa entradas de video combinadas con texto y genera cadenas de razonamiento antes de la respuesta final.
- Generacion de texto y razonamiento multi-paso en modo thinking, con formato de respuesta final delimitado por `\boxed{}`.
- Procesamiento image-text-to-text segun el pipeline declarado, heredado de la base multimodal.
- Actua como profesor de dominio en pipelines de destilacion on-policy: genera trayectorias de razonamiento de alta calidad para entrenar a un modelo estudiante.
- Compatibilidad con tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Destilacion de un razonador multimodal de video: el modelo puede emplearse como profesor que genera cadenas de razonamiento sobre clips de video, que despues se usan para entrenar un estudiante de menor tamano mediante destilacion on-policy; es su proposito original dentro de la receta M3OPD.
- Investigacion en post-entrenamiento con RL: sirve como punto de comparacion controlado para medir el efecto del warm-up SFT previo al GSPO frente a los profesores sin calentamiento de la receta principal.
- Analisis y descripcion razonada de video: dado un clip y una pregunta, el modelo produce una explicacion paso a paso antes de la respuesta, util para tareas de comprension temporal de eventos.
- Preguntas y respuestas sobre contenido audiovisual: integrable en pipelines de vLLM o SGLang para responder consultas sobre videos con contexto de hasta 40.960 tokens.
- Evaluacion de recetas de RL: permite reproducir experimentos del paper arXiv:2611.23034 comparando variantes con y sin warm-up sobre el mismo conjunto de prompts de video.
- Generacion de datos sinteticos de razonamiento para video: las trayectorias generadas con thinking enabled pueden filtrarse y reutilizarse como datos de entrenamiento supervisado para otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409.813.744 parametros en safetensors, en BF16 se requieren aproximadamente 19 GB solo para pesos, mas cache KV y overhead; en cuantizaciones de 8 bits o 4 bits el requisito baja, pero no se publican ficheros cuantizados en el repositorio.
- GPU recomendadas: A100 40 GB u 80 GB, H100, o GPUs con al menos 24 GB de VRAM para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas (por ejemplo RTX 4090) con contexto reducido, o mediante cuantizacion en GPUs de 16 GB.
- Opciones de despliegue: vLLM (`vllm serve ngqtrung/M3OPD-Warmup-Teacher-Video-9B --max-model-len 40960`), SGLang y Transformers, segun la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M3OPD-Warmup-Teacher-Video-9B | 9,41 B | 40.960 | Profesor de video con warm-up SFT + GSPO | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | no disponible | no disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face |
| M3OPD-Teacher-*-9B (receta principal) | no disponible | no disponible | Profesores de dominio sin warm-up | no disponible | Coleccion M3OPD-Reasoner |

## Limitaciones y advertencias

- Es un checkpoint de investigacion orientado a destilacion, no un modelo de producto final; su uso previsto es generar trayectorias para entrenar a otros modelos.
- Solo se ha especializado en el dominio de video; su comportamiento en otras modalidades o tareas generales no esta documentado.
- No se publican resultados de benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a la base o a los profesores sin warm-up.
- No se especifican los idiomas soportados; el comportamiento multilingue no esta garantizado.
- Riesgo de alucinacion inherente a los modelos generativos con razonamiento extendido; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- El entrenamiento asume un formato concreto (thinking enabled, sin system prompt, linea de formato de respuesta); desviarse de ese formato puede degradar el rendimiento.
- Licencia Apache 2.0, que permite uso comercial, pero se heredan las condiciones y avisos de Qwen3.5-9B.
- El repositorio solo incluye safetensors; no hay GGUF ni cuantizaciones oficiales, lo que limita el despliegue en hardware modesto sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-Warmup-Teacher-Video-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: https://arxiv.org/abs/2611.23034
- Pagina del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Codigo: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Coleccion M3OPD-Reasoner: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
