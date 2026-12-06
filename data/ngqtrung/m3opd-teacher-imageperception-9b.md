# ngqtrung/M3OPD-Teacher-ImagePerception-9B

## Resumen

M3OPD-Teacher-ImagePerception-9B es un modelo multimodal de tipo image-text-to-text desarrollado por Nguyen Quang Trung (junto con Hoang Phan, Shuo Sun, Longyin Zhang y AiTi Aw) como parte de la receta M3OPD-Reasoner, un procedimiento abierto de post-entrenamiento para razonamiento multimodal basado en destilacion on-policy multi-profesor. El modelo parte directamente de Qwen3.5-9B y se entrena con GSPO (Group Sequence Policy Optimization) sin fase previa de SFT, especializandose en las tareas de percepcion de imagen del conjunto M3OPD-RL-193K.

Su funcion dentro de la receta es actuar como profesor de dominio: sus senales se destilan posteriormente en el modelo estudiante M3OPD-MOPD-9B. Por tanto, no es un modelo de proposito general pensado para despliegue directo en producto, sino un artefacto intermedio de investigacion que documenta como se transfiere capacidad de razonamiento visual mediante RL y destilacion.

Con 9.409.813.744 parametros y pesos en safetensors, hereda la arquitectura, tokenizer, processor y chat template de Qwen3.5-9B, lo que permite ejecutarlo en los mismos stacks (Transformers, vLLM, SGLang). La licencia Apache 2.0 facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (valor usado en el ejemplo de despliegue con vLLM); maximo nativo no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de Qwen3.5-9B, incluyendo tokenizer, processor y chat template, y se presenta como un modelo image-text-to-text con soporte de razonamiento (thinking habilitado por defecto en el entrenamiento y la evaluacion). No se detallan en la informacion disponible el numero de capas, la configuracion de atencion ni la composicion exacta del encoder visual.

El entrenamiento se realiza con GSPO (Group Sequence Policy Optimization) directamente sobre Qwen3.5-9B, sin calentamiento con SFT, usando unicamente los prompts de percepcion de imagen (carpeta `image_perception`) del dataset M3OPD-RL-193K. El protocolo emplea la plantilla de chat nativa de Qwen3.5, thinking activado, sin system prompt y una linea de formato de respuesta tras la pregunta (por ejemplo, exigir la respuesta final dentro de `\boxed{}`). La innovacion principal de la receta es la destilacion on-policy multi-profesor (MOPD), en la que varios profesores de dominio, cada uno especializado en un tipo de tarea, transfieren su comportamiento al estudiante.

## Capacidades

- Razonamiento multimodal sobre imagenes: interpretacion de contenido visual y generacion de cadenas de razonamiento antes de la respuesta final.
- Percepcion de imagen especializada: el entrenamiento se centra en los prompts de percepcion visual del dataset M3OPD-RL-193K.
- Generacion de texto y respuesta conversacional multi-turno (pipeline image-text-to-text, tag `conversational`).
- Modo thinking: el modelo se entrena y evalua con razonamiento explicito activado; se espera que emita etiquetas think en la salida.
- Formato de respuesta controlable mediante instrucciones (por ejemplo, respuesta final en `\boxed{}`).
- Compatibilidad con endpoints y stacks estandar (Transformers, vLLM, SGLang) gracias a la herencia de Qwen3.5-9B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas explicitamente; el modo thinking sugiere razonamiento en varios pasos, pero no se confirma soporte de agentes.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en destilacion on-policy: usar el modelo como profesor de dominio para reproducir o extender la receta M3OPD y generar senales de entrenamiento para modelos estudiante de menor coste.
- Generacion de datos sinteticos de razonamiento visual: producir cadenas de razonamiento etiquetadas sobre imagenes para alimentar pipelines de SFT o RL en otros modelos.
- Evaluacion de recetas de RL multimodal: servir como linea base entrenada con GSPO sin SFT previo para comparar con variantes con calentamiento supervisado.
- Analisis de percepcion de imagen en entornos de laboratorio: inspeccionar como el modelo describe y razona sobre contenido visual en tareas controladas, con formato de respuesta fijo para facilitar el parseo.
- Reproducibilidad academica: al estar publicado con paper, pagina de proyecto, codigo y datasets, permite replicar experimentos de razonamiento multimodal con un unico checkpoint de 9B.
- Prototipado de asistentes visuales con requisitos de formato estricto: el uso de plantilla de chat nativa y respuesta delimitada por `\boxed{}` simplifica la integracion en pipelines de evaluacion automatizada.
- Fine-tuning posterior: al compartir arquitectura con Qwen3.5-9B, puede servir como punto de partida para ajustes especificos de dominio sin reescribir el stack de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 19 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda 24 GB o mas para contexto corto y bastante mas para contextos largos.
- Con cuantizacion de 8 bits: en torno a 10-11 GB de pesos; con 4 bits: en torno a 5-6 GB, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para precision completa con contexto moderado; GPUs consumer de 16 GB solo con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090/3090 (24 GB) en BF16 con contexto limitado, y en GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 40960`), SGLang y Transformers; llama.cpp y Ollama no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M3OPD-Teacher-ImagePerception-9B | 9,4B | 40.960 (usado en despliegue) | Profesor de dominio para destilacion multimodal | Apache 2.0 | Hugging Face, 104 descargas |
| Qwen3.5-9B (modelo base) | ~9B | no disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face |
| M3OPD-MOPD-9B (estudiante) | ~9B | no disponible | Estudiante destilado de la receta M3OPD | Apache 2.0 (presumiblemente) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un profesor de dominio, no un modelo final de producto: su proposito es generar senales de destilacion, no atender usuarios directamente.
- Entrenado solo con los prompts de percepcion de imagen de M3OPD-RL-193K; el rendimiento fuera de ese dominio no esta caracterizado.
- No se documentan evaluaciones de sesgo, toxicidad ni robustez; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos generativos multimodales; no hay datos publicados de tasas de error.
- Idiomas soportados no declarados; no se garantiza calidad fuera del ingles o de los idiomas presentes en los datos de entrenamiento.
- El contexto maximo nativo no se especifica; el valor de 40.960 tokens corresponde al ejemplo de despliegue, no necesariamente al limite del modelo.
- El formato de respuesta esperado (thinking activado, respuesta en `\boxed{}`, sin system prompt) condiciona los resultados; desviarse del protocolo puede degradar la calidad.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse en produccion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datasets utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-Teacher-ImagePerception-9B
- Paper: https://arxiv.org/abs/2611.23034
- Pagina de proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Codigo: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Modelo estudiante: https://huggingface.co/ngqtrung/M3OPD-MOPD-9B
- Coleccion M3OPD-Reasoner: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
