# zbibaka/qwen3-4b-calibrated-grpo

## Resumen

qwen3-4b-calibrated-grpo es un checkpoint intermedio de un pipeline de post-entrenamiento sobre Qwen3-4B-Instruct-2507, publicado por el usuario zbibaka para la competicion White Circle Halo (pista de post-training `ft-hf`). El modelo parte del instruct de Qwen de 4.022 millones de parametros y aplica secuencialmente un SFT con LoRA (fusionado) y un entrenamiento con GRPO en entorno Halo, tambien con LoRA y fusionado en el checkpoint 116. Su proposito declarado es servir de base reproducible para el paso final del pipeline, no como modelo de uso directo.

La innovacion principal es la definicion de la recompensa de GRPO: `correct + 1 − (confidence − correct)²`, una funcion que penaliza la descalibracion entre la confianza declarada por el modelo y su acierto real. El objetivo es mejorar la calibracion de las respuestas sin sacrificar correccion, un problema relevante en entornos de produccion donde las probabilidades o la confianza autoinformada se usan para enrutar, filtrar o escalar decisiones.

El autor indica explicitamente que este checkpoint es intermedio y que para uso real debe tomarse el modelo final `zbibaka/qwen3-4b-calibrated`. La model card no proporciona datos de benchmarks, idiomas soportados ni composicion del dataset de entrenamiento, por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3-4B-Instruct-2507; la model card no detalla capas, dimensiones ni mecanismos de atencion especificos. El pipeline de post-entrenamiento consta de tres etapas documentadas: primero un SFT con LoRA sobre el instruct base (configuracion `sft_lora.yaml`, pesos fusionados); despues un entrenamiento con GRPO en un entorno Halo (configuracion `grpo_calib.yaml`, LoRA fusionado en el checkpoint 116); y finalmente, fuera de este repositorio, un SFT adicional sobre el resultado (configuracion `sft_cal.yaml`) que produce el modelo final.

La aportacion tecnica destacable es la funcion de recompensa de GRPO: `correct + 1 − (confidence − correct)²`. El termino cuadratico castiga la diferencia entre la confianza expresada por el modelo y la correccion efectiva de la respuesta, de modo que el entrenamiento optimiza conjuntamente acierto y calibracion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del GRPO descrito.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del instruct base Qwen3-4B-Instruct-2507.
- Calibracion de la confianza: el entrenamiento GRPO con la recompensa descrita busca alinear la confianza declarada con la probabilidad real de acierto.
- Respuesta a instrucciones en formato chat (modelo derivado de un instruct).
- Capacidades de codigo y matematicas: no documentadas explicitamente en la model card; se asumen las del modelo base, sin confirmacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en calibracion de LLM: el checkpoint permite reproducir el paso GRPO del pipeline y analizar como evoluciona la relacion entre confianza y acierto antes del SFT final. Es adecuado porque la recompensa esta disenada especificamente para medir esa descalibracion.
- Reproducibilidad de experimentos de post-entrenamiento: al ser un checkpoint intermedio publicado, sirve para replicar el paso final (`sft_cal.yaml`) y comparar resultados con y sin la etapa GRPO.
- Evaluacion de funciones de recompensa en GRPO: util para probar variantes de la recompensa `correct + 1 − (confidence − correct)²` y medir su efecto sobre la calibracion en tareas de respuesta corta.
- Enrutado con umbral de confianza (prototipado): un modelo calibrado permite decidir cuando escalar una consulta a un modelo mayor o a un humano; este checkpoint sirve para validar esa logica antes de desplegar el modelo final.
- Filtrado de respuestas de baja confianza en pipelines de anotacion: la calibracion permite descartar automaticamente respuestas con confianza baja y revisar solo el subconjunto dudoso.
- Base para experimentos academicos de la Halo Competition: punto de partida para participantes que quieran comparar sus propios entrenamientos contra este checkpoint en la pista `ft-hf`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 4-5 GB de pesos; a 4 bits, alrededor de 2,5-3 GB, aunque el autor no publica variantes GGUF ni cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servicio en bf16 con lotes; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 sin problemas de memoria.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantizacion, en GPUs de 8-12 GB como RTX 3060 Ti o RTX 4060 Ti.
- Opciones de despliegue: vLLM, TGI o SGLang para servicio en bf16; llama.cpp u Ollama requeririan conversion a GGUF, no publicada en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-calibrated-grpo (este) | 4,02 B | no disponible | Checkpoint intermedio con GRPO de calibracion | Apache 2.0 | Hugging Face (repo de 8,1 GB) |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | no disponible en la informacion | Instruct base sin post-entrenamiento de calibracion | Apache 2.0 | Hugging Face |
| zbibaka/qwen3-4b-calibrated | 4,02 B | no disponible | Modelo final del pipeline (SFT sobre este checkpoint) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada; la unica diferencia documentada es la etapa de entrenamiento aplicada.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor indica explicitamente que no debe usarse como modelo final; para uso real debe tomarse `zbibaka/qwen3-4b-calibrated`.
- Sin datos de benchmarks: no hay evidencia publicada de mejora en calibracion ni en exactitud frente al modelo base.
- Sesgos conocidos: no documentados; se heredan los del corpus de entrenamiento de Qwen3-4B-Instruct-2507, no caracterizados en esta ficha.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la calibracion entrenada no garantiza veracidad, solo coherencia entre confianza y acierto.
- Idiomas y contexto: no documentados; no se puede confirmar el comportamiento multilingue ni la ventana maxima efectiva.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la competicion Halo y del modelo base.
- Trazabilidad: el pipeline depende de configuraciones (`sft_lora.yaml`, `grpo_calib.yaml`, `sft_cal.yaml`) y del dataset `zbibaka/qwen3-4b-calibrated-sft`, cuya disponibilidad y contenido no se detallan.
- Sin variantes cuantizadas publicadas: el despliegue en GPUs de gama baja requiere conversion manual a GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zbibaka/qwen3-4b-calibrated-grpo
- Modelo final recomendado: https://huggingface.co/zbibaka/qwen3-4b-calibrated
- Dataset del SFT final: https://huggingface.co/datasets/zbibaka/qwen3-4b-calibrated-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de Halo: https://github.com/whitecircle/halo
