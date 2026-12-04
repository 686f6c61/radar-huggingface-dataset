# Xylolabs/Muse-Glimmer-30B-MLX-8bit

## Resumen

Muse-Glimmer-30B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo base meta-models/Muse-Glimmer-30B, publicada por Xylolabs el 4 de diciembre de 2026. El objetivo es permitir la ejecución del modelo de aproximadamente 27.850 millones de parámetros en hardware Apple Silicon con memoria unificada, manteniendo una fidelidad muy alta respecto a la referencia en BF16: una divergencia KL media de 0,001147 y un 98,63 % de acuerdo top-1 en WikiText-2.

La cuantización emplea aritmética afín de 8 bits con grupos de tamaño 64, manteniendo normas, escalas y sesgos en BF16. El repositorio ocupa 29,6 GB y se distribuye en safetensors, con la librería MLX como vía de ejecución. La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en productos derivados.

Es relevante porque cubre un hueco práctico: modelos de casi 28.000 millones de parámetros que hasta ahora requerían GPU de datacenter pueden desplegarse en un MacBook Pro o Mac Studio con 48 GB o más de memoria unificada, con una ventana de contexto de 32K tokens según la model card del autor. La información pública sobre el modelo base (arquitectura, datos de entrenamiento, benchmarks) no está disponible en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-30B; la model card no detalla la arquitectura) |
| Parametros totales | 27.854.780.928 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afín, grupos de 64, normas/escalas/sesgos en BF16; existe variante 4 bits OBS mixta (4/6/8 bits) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Muse-Glimmer-30B ni los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). Lo que sí documenta es el proceso de cuantización: cuantización afín de 8 bits con tamaño de grupo 64, manteniendo en BF16 las normas, escalas y sesgos para preservar la estabilidad numérica. La variante de 4 bits del mismo autor emplea calibración Hessian OBS con precisión mixta (4/6/8 bits), lo que sugiere un pipeline de cuantización post-entrenamiento orientado a minimizar la pérdida de calidad.

La evaluación de fidelidad se realizó calculando la divergencia KL media y el acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada (held-out). No se aportan detalles sobre innovaciones arquitectónicas del modelo base como atención lineal, decodificación especulativa o arquitecturas híbridas.

## Capacidades

- Generación de texto y conversación: el pipeline declarado es text-generation y las etiquetas incluyen conversational.
- Razonamiento y matemáticas: no hay documentación específica en la información disponible.
- Generación de código: no hay documentación específica en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está relleno).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente conversacional local en Mac: ejecución mediante mlx_lm.generate en un MacBook Pro o Mac Studio con 48 GB o más de memoria unificada, aprovechando la ventana de 32K tokens para conversaciones multi-turno sin salir del dispositivo.
- Procesamiento de documentos largos en local: resumen y extracción de información sobre textos de hasta 32K tokens, adecuado para equipos que manejan documentación confidencial y no pueden enviar datos a la nube.
- Prototipado e investigación en Apple Silicon: evaluación de un modelo de casi 28.000 millones de parámetros en estaciones de trabajo Mac sin necesidad de GPU dedicada, útil para experimentar con prompts y pipelines antes de escalar a infraestructura mayor.
- Generación de contenido editorial: redacción asistida y reescritura de textos con control de estilo, ejecutada en local para reducir costes de API y preservar la privacidad del material.
- Desarrollo de aplicaciones MLX: integración del modelo en apps macOS o iOS mediante la librería MLX, sirviendo como referencia de cuantización de 8 bits con alta fidelidad (98,63 % top-1 en WikiText-2).
- Evaluación comparativa de cuantizaciones: uso del par 8 bits / 4 bits OBS del mismo autor para medir el impacto de la precisión en tareas concretas antes de elegir el despliegue definitivo.
- Fine-tuning ligero o adaptación: al estar en safetensors y con licencia Apache 2.0, sirve como base para ajustes posteriores en entornos con memoria unificada amplia.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 29,60 GB | 16,07 GB |
| WikiText-2 KL | 0,001147 | 0,019384 |
| WikiText-2 top-1 | 98,63 % | 94,56 % |
| Held-out KL | 0,001155 | 0,019767 |
| Held-out top-1 | 98,68 % | 94,45 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 29,6 GB; la model card indica que encaja en equipos con 48 GB de memoria unificada o más.
- GPU recomendadas: Apple Silicon con memoria unificada. La tabla del autor cubre MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra.
- Cabe en GPU de consumo: no aplica directamente (formato MLX para Apple Silicon); no hay datos para GPUs NVIDIA o AMD.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate --model Xylolabs/Muse-Glimmer-30B-MLX-8bit --prompt "Hello"`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

Tabla de encaje publicada por el autor:

| Hardware | Memoria unificada | Modelo | Contexto |
|---|---:|---|---:|
| MacBook Pro / Mac mini | 48 GB | Muse-Glimmer-30B-MLX-8bit | 32K |
| MacBook Pro / Mac Studio | 64 GB | Muse-Glimmer-30B-MLX-8bit | 32K |
| Mac Studio | 128 GB | Muse-Glimmer-30B-MLX-8bit | 32K |
| Mac Studio Ultra | 256 GB | Muse-Glimmer-30B-MLX-8bit | 32K |

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Muse-Glimmer-30B-MLX-8bit | ~27,85 B | 32K | MLX safetensors 8 bits | Apache 2.0 | 98,63 % top-1 vs BF16 en WikiText-2 |
| Xylolabs/Muse-Glimmer-30B-MLX-4bit | ~27,85 B (base) | 32K | MLX safetensors 4 bits OBS mixto | Apache 2.0 | 16,07 GB, 94,56 % top-1 |
| meta-models/Muse-Glimmer-30B | ~27,85 B (base) | no disponible | safetensors BF16 | no disponible en la informacion | Referencia de fidelidad |

No se dispone de datos de benchmarks de tareas ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La información sobre el modelo base (arquitectura, datos de entrenamiento, idiomas, sesgos) no está disponible; no se puede evaluar su comportamiento fuera de las métricas de fidelidad de cuantización.
- Riesgo de alucinación: no cuantificado en la documentación; aplica el riesgo habitual de los modelos generativos de texto.
- Idiomas soportados sin declarar: el campo de idiomas está vacío, por lo que no hay garantía de rendimiento multilingüe.
- La cuantización introduce una pérdida mínima pero medible (KL de 0,001147 en WikiText-2); en tareas sensibles a la precisión conviene validar contra el modelo BF16.
- Formato MLX: no es directamente portable a GPUs NVIDIA ni a runtimes como vLLM o llama.cpp; requiere hardware Apple Silicon.
- Ventana de contexto de 32K según la model card; no se documenta comportamiento más allá de esa longitud.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base meta-models/Muse-Glimmer-30B, cuya licencia no se detalla en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación comunitaria limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
