# VladShash/Qwen3.5-hinted-sft

## Resumen

Qwen3.5-hinted-sft es un ajuste fino completo (full fine-tuning) del modelo Qwen/Qwen3.5-4B, publicado por el usuario VladShash. Se trata de un modelo multimodal de tipo image-text-to-text orientado a conversacion, entrenado con Llama Factory sobre un dataset de SFT no documentado. El modelo base pertenece a la familia Qwen3.5 de Alibaba, con arquitectura transformer y 4B parametros nominales, aunque el checkpoint en el Hub declara 5.174.964.736 parametros totales de pesos.

El checkpoint esta pensado para tareas de instruccion y dialogo multimodal, ya que su pipeline es image-text-to-text y el entrenamiento se realizo en modo conversacional. La relevancia de esta ficha es limitada: el modelo no tiene descargas ni likes, la model card es la generada automaticamente por el Trainer y carece de descripcion de datos, evaluacion o usos previstos. Aun asi, es un ejemplo de ajuste fino completo con learning rate de 1e-5 en 8 dispositivos y 3 epocas sobre el modelo base Qwen3.5-4B.

La informacion publicada no detalla el dataset de SFT, el numero de tokens, ni resultados de evaluacion. Cualquier uso en produccion deberia partir de la evaluacion propia del checkpoint frente al modelo base, dado que no hay evidencias publicadas de mejora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 5.174.964.736 (metadatos del Hub; 4B nominales del modelo base) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo solo con safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Other (herencia de la licencia del modelo base Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tuning) de Qwen/Qwen3.5-4B, un modelo multimodal de Qwen3.5 con pipeline image-text-to-text. El entrenamiento se realizo con Llama Factory y esta etiquetado como `generated_from_trainer`, lo que implica que la model card se genero automaticamente a partir del Trainer. No se detallan innovaciones tecnicas propias del ajuste: no hay referencia a decodificacion especulativa, atencion lineal ni tecnicas de RLHF o DPO.

Los hiperparametros publicados son: learning rate 1e-5, scheduler coseno con warmup del 5%, optimizador AdamW fused (beta1 0.9, beta2 0.999, epsilon 1e-08), seed 42, 3 epocas, batch size de entrenamiento 1 por dispositivo en 8 dispositivos (batch total 8), batch de evaluacion 8 por dispositivo (total 64) y entrenamiento multi-GPU. El dataset de SFT no se especifica en la informacion disponible; la model card indica "More information needed" en descripcion, usos, datos de entrenamiento y resultados. Framework: Transformers 5.24.1, PyTorch 2.9.0+cu130, Datasets 4.0.0, Tokenizers 0.23.3.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato conversacional (etiqueta `conversational`).
- Procesamiento de entradas de imagen y texto (pipeline `image-text-to-text`).
- Capacidad multimodal heredada del modelo base Qwen3.5-4B.
- Posible soporte de razonamiento y codigo heredado del modelo base, sin datos especificos del ajuste disponibles.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion publicada.
- Modo thinking u otras capacidades especiales: no confirmadas; la model card no menciona etiquetas think.

## Casos de uso

- Evaluacion de ajustes finos de referencia: el checkpoint sirve como baseline de full fine-tuning con hiperparametros conocidos (lr 1e-5, 3 epocas) para comparar frente al Qwen3.5-4B original en experimentos de SFT.
- Prototipos de asistente conversacional multimodal: al heredar el pipeline image-text-to-text del modelo base, permite arrancar pruebas de dialogo sobre imagenes y texto con la libreria transformers.
- Investigacion sobre datasets de SFT: dado que el autor no publica el dataset, el modelo puede servir para analizar el efecto de un SFT no documentado en un modelo Qwen3.5-4B (por ejemplo, estudiar derivas en benchmarks del modelo base).
- Reproduccion de pipelines con Llama Factory: los hiperparametros y versiones de framework estan documentados, lo que facilita reproducir o extender el entrenamiento en entornos multi-GPU.
- Pruebas de evaluacion de seguridad y alineacion: permite comparar comportamiento del checkpoint frente al modelo base en prompts conversacionales y multimodales.
- Laboratorio docente sobre fine-tuning completo: con 5.174.964.736 parametros de pesos y un repo de 10,4 GB, es un caso concreto de estudio para mostrar costes y requisitos de full fine-tuning en un modelo de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` de la model card declara `qwen35-hinted-sft` con el campo `results` vacio, por lo que no existen datos oficiales de MMLU, HumanEval, GSM8K ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 10-11 GB solo para pesos (5.174.964.736 parametros a 2 bytes), mas overhead de activaciones y memoria de contexto; en la practica, 16 GB de VRAM es un minimo comodo y 24 GB deja margen para contextos largos y entradas de imagen.
- Cuantizacion: no se han publicado versiones GGUF ni cuantizaciones del checkpoint; para int4/int8 seria necesario generarlas localmente con herramientas como llama.cpp o GPTQ/AWQ, asumiendo posibles perdidas de calidad no evaluadas.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue con batch; RTX 4090 (24 GB) y L4/A6000 para inferencia en fp16 con batch pequeno; consumer de 16 GB (por ejemplo RTX 4080 o 5070 Ti) para uso individual.
- Consumer GPU: cabe en GPUs de 16-24 GB en bf16 con contexto moderado; en GPU de 8-12 GB solo con cuantizacion generada por el usuario.
- Opciones de despliegue: transformers (recomendado, ya que el checkpoint usa safetensors y la configuracion de Qwen3.5-4B), vLLM o TGI si el modelo base es compatible con esas pilas; Ollama/llama.cpp requeriria convertir a GGUF, no disponible.
- Latencia y throughput: no disponibles en la informacion publicada; dependen del hardware y del uso del procesador de vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VladShash/Qwen3.5-hinted-sft | 5.174.964.736 | No disponible | Sin benchmarks publicados | Other | Hub, 0 descargas |
| Qwen/Qwen3.5-4B | 4B nominales (modelo base) | No disponible en esta ficha | No disponible en esta ficha | Segun el propio modelo base (other) | Hub publico |
| Alternativas de 4B multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de terceros comparables; la unica referencia directa es el modelo base Qwen/Qwen3.5-4B. Este checkpoint es un fine-tune completo sin evaluacion publicada, por lo que no puede afirmarse superioridad frente al base.

## Limitaciones y advertencias

- Model card generada automaticamente: descripcion, usos previstos, datos de entrenamiento y resultados figuran como "More information needed".
- Dataset de SFT desconocido: se desconoce la composicion, tamano y calidad del dataset, lo que impide evaluar sesgos introducidos.
- Sin benchmarks: no hay evidencia de que el ajuste mejore al modelo base; puede degradarlo en tareas generales.
- Riesgo de alucinacion heredado del modelo base Qwen3.5-4B, no medido en este checkpoint.
- Contexto e idiomas no documentados: no se puede garantizar el comportamiento en contextos largos ni en espanol.
- Licencia "other": hay que revisar la licencia del modelo base Qwen/Qwen3.5-4B antes de cualquier uso comercial; no se publican terminos adicionales para este fine-tune.
- Sin cuantizaciones publicadas: el despliegue en hardware consumer por debajo de 16 GB de VRAM exige conversiones propias no validadas.
- Adopcion nula (0 descargas, 0 likes) y creacion el 2026-12-24: sin comunidad que reporte problemas ni mantenga el checkpoint.
- Los tags indican `endpoints_compatible`, pero no se documenta configuracion de chat template ni formatos de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VladShash/Qwen3.5-hinted-sft
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Llama Factory (framework de entrenamiento): no disponible en la informacion proporcionada
- Papers, blogs, repos y demos adicionales: no disponible en la informacion proporcionada
