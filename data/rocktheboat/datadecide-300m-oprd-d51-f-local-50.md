# RockTheBoat/DataDecide-300M-OPRD-D51-F-local-50

## Resumen

DataDecide-300M-OPRD-D51-F-local-50 es un modelo de lenguaje de tipo transformer con arquitectura Llama, desarrollado por el usuario RockTheBoat como parte de una línea de experimentos de destilación de conocimiento (knowledge distillation) sobre el modelo base allenai/DataDecide-dolma1_7-300M. Se trata de un checkpoint experimental de 371 millones de parámetros entrenado con un esquema OPRD (on-policy representation distillation) en la configuración denominada d51_ablation_local, partiendo del paso 42500 del modelo base y utilizando como profesor el paso 45787 del mismo linaje.

El modelo está pensado como pieza de investigación para evaluar técnicas de destilación sobre modelos pequeños de la familia DataDecide, no como un modelo listo para producción. Su relevancia radica en que documenta una mejora medible en la pérdida de validación sobre Dolma (NLL de 2.3579 frente a 2.3607 del modelo de partida) con un presupuesto de entrenamiento muy reducido: batch 64 y learning rate máximo de 2e-05 durante 50 pasos.

Al estar en una fase temprana de ablación y carecer de model card detallada, de licencia explícita y de idiomas declarados, debe tratarse como un artefacto de laboratorio cuyo uso principal es reproducir o comparar experimentos de destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a arquitectura Llama) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | allenai/DataDecide-dolma1_7-300M |
| Checkpoint de partida | step42500-seed-default |
| Profesor (teacher) | step45787-seed-default |
| Pasos de entrenamiento | 50 |
| Batch size | 64 |
| Peak learning rate | 2e-05 |
| NLL de validacion (Dolma) | 2.3579105 (frente a 2.3606719 del modelo de partida) |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Llama, obtenida al convertir los pesos del modelo base DataDecide-dolma1_7-300M (un modelo de 300M de la serie DataDecide de AI2, entrenado sobre el corpus Dolma 1.7). El checkpoint corresponde a un experimento de ablación etiquetado como d51_ablation_local, ejecutado desde el paso 42500 del modelo base con semilla por defecto y usando como profesor el paso 45787 del mismo linaje.

El entrenamiento aplica destilación de conocimiento en la modalidad OPRD (on-policy representation distillation), con un batch de 64 y un learning rate máximo de 2e-05 durante 50 pasos. El resultado reportado es una reducción de la pérdida negativa logarítmica (NLL) en el conjunto de validación de Dolma, que pasa de 2.3606719 en el modelo de partida a 2.3579105 tras la destilación. El código de entrenamiento está disponible en el repositorio OPRD-Link (directorio olmicro) bajo el commit 62fa848.

## Capacidades

- Generación de texto autoregresiva como modelo de lenguaje base (no instruido).
- Razonamiento y conocimiento general limitados por su tamaño (300M) y por el corpus Dolma 1.7.
- Capacidad de modelado de lenguaje medida mediante NLL en validación de Dolma.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (idiomas no declarados; el corpus Dolma es predominantemente inglés).
- No se documenta modo de razonamiento (thinking), visión ni audio.
- Al ser un modelo base sin ajuste de instrucciones, no está optimizado para seguir instrucciones conversacionales.

## Casos de uso

- Investigación en destilación de conocimiento: el checkpoint sirve como punto de comparación para medir el efecto de 50 pasos de OPRD sobre un modelo base de 300M, usando la NLL de Dolma como métrica objetiva.
- Reproducción de experimentos: con el código de OPRD-Link y el checkpoint de partida step42500-seed-default se puede replicar el entrenamiento y verificar la mejora de NLL reportada.
- Ablaciones de hiperparámetros: al ser un experimento d51_ablation_local, es adecuado como referencia en barridos de learning rate, batch size o número de pasos de destilación.
- Evaluación de la conversión de pesos a arquitectura Llama: permite validar que los pesos convertidos cargan y generan texto coherente en frameworks compatibles con Llama.
- Fine-tuning posterior como modelo base pequeño: su tamaño de 371M parámetros permite ajustarlo en una sola GPU consumer para tareas específicas de dominio, partiendo de un modelo ya destilado.
- Docencia y prototipado de pipelines de entrenamiento: útil para demostrar flujos completos de destilación profesor-alumno con presupuestos de cómputo mínimos.
- Benchmarking de infraestructura de inferencia: su reducido tamaño lo hace adecuado para probar despliegues con llama.cpp, vLLM o TGI antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NLL de validacion (Dolma), modelo destilado | 2.3579105 |
| NLL de validacion (Dolma), modelo de partida (step42500) | 2.3606719 |
| Mejora en NLL | aproximadamente 0.0028 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,75 GB de pesos (371M parámetros) más overhead de activaciones y KV cache, en torno a 1-2 GB en función de la longitud de contexto.
- En cuantización de 8 bits: aproximadamente 0,4 GB de pesos; en 4 bits: aproximadamente 0,2 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas RTX 3060, RTX 4070, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- GPU recomendadas para entrenamiento o fine-tuning: una única RTX 3090/4090 es suficiente; para destilación con profesor del mismo tamaño, también cabe en A100 o H100 sin necesidad de paralelismo.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers de Hugging Face, al estar en formato safetensors con arquitectura Llama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera inferencia en milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DataDecide-300M-OPRD-D51-F-local-50 | 371M | no disponible | no disponible | Checkpoint experimental de destilación OPRD sobre DataDecide |
| allenai/DataDecide-dolma1_7-300M | aproximadamente 300M | no disponible | no disponible | Modelo base de la serie DataDecide sobre Dolma 1.7 |
| Modelos Llama de 300M-400M de la familia DataDecide | aproximadamente 300M | no disponible | no disponible | Variantes de la misma serie con distintos datasets y recetas |

La comparación se limita a la familia DataDecide porque no se dispone de datos de benchmarks que permitan contrastar con modelos de otras organizaciones del mismo rango de parámetros.

## Limitaciones y advertencias

- Modelo experimental de investigación: no está validado para uso en producción y su model card lo etiqueta explícitamente como experimental.
- Licencia no disponible: no se puede asumir uso comercial permitido; es necesario consultar la licencia del modelo base allenai/DataDecide-dolma1_7-300M antes de cualquier despliegue.
- Idiomas no declarados: el corpus Dolma 1.7 es mayoritariamente inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas sin verificar la configuración del modelo base.
- Riesgo de alucinación alto por su tamaño reducido (371M parámetros) y por ser un modelo base sin ajuste de instrucciones.
- Sesgos heredados del corpus Dolma y del proceso de destilación del profesor, no evaluados en la información disponible.
- Al ser un checkpoint de 50 pasos sobre un modelo ya entrenado, la mejora reportada en NLL es pequeña (aproximadamente 0.0028) y puede no traducirse en mejoras perceptibles en tareas downstream.
- No se documentan evaluaciones de seguridad, toxicidad ni robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D51-F-local-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento (OPRD-Link, directorio olmicro, commit 62fa848): https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro
