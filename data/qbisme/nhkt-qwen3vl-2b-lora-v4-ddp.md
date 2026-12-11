# qbisme/nhkt-qwen3vl-2b-lora-v4-ddp

## Resumen

NHKT 2026 Qwen3-VL-2B LoRA v4 es un adaptador LoRA de tipo PEFT publicado por el usuario qbisme sobre el modelo base Qwen/Qwen3-VL-2B-Instruct de Alibaba Qwen. No se trata de un modelo entrenado desde cero, sino de un ajuste fino de bajo rango (rank 16, alpha 16) aplicado sobre las capas de atencion y MLP del transformer de lenguaje, manteniendo intactos el vision tower, el proyector multimodal, el vocabulario y la arquitectura M-RoPE originales. El adaptador anade 17.432.576 parametros sobre los 2.127.532.032 del modelo base, lo que da un total de 2.144.964.608 parametros.

El modelo esta orientado a la comprension de documentos con salida estructurada, segun la etiqueta document-understanding de la model card, y se ha entrenado con 1.938 registros sinteticos de tarea en 2 GPUs T4 con DDP, dos epocas y 486 pasos de optimizador. La relevancia actual es acotada: es un adaptador experimental con cero descargas y cero likes en el momento de la consulta, validado unicamente sobre 32 registros sinteticos fijos de 16 imagenes, y con el unico idioma declarado como vietnamita (vi).

El interes tecnico esta en su caracter de receta reproducible para ajustar un VLM pequeno (2B) a tareas de extraccion estructurada desde imagenes de documentos con un presupuesto de contexto de 8.192 tokens y hasta 4.096 tokens de imagen, no en su rendimiento absoluto, que el propio autor califica de puntuaciones de seleccion y no de resultados sobre el conjunto oculto de la competicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) Qwen3-VL con vision tower, proyector y M-RoPE; adaptador LoRA sobre atencion y MLP del lenguaje |
| Parametros totales | 2.144.964.608 (base 2.127.532.032 + adaptador 17.432.576) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de presupuesto de conversacion en entrenamiento; hasta 4.096 tokens de imagen (max_pixels 4.194.304) |
| Tipos de cuantizacion | Entrenamiento sobre base bnb-4bit (unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | vietnamita (vi) declarado; capacidades del base Qwen3-VL no documentadas en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-2B-Instruct, un VLM con vision tower, proyector multimodal y transformer de lenguaje con M-RoPE. El LoRA tiene rango 16 y alpha 16 y afecta a las capas de atencion y MLP del modelo de lenguaje; el autor indica explicitamente que el vision tower, el proyector, el vocabulario y la arquitectura M-RoPE se conservan sin cambios. El procesador de imagen trabaja con dimensiones nativas y limita los pixeles entre 65.536 (min_pixels) y 4.194.304 (max_pixels), lo que equivale a un maximo de 4.096 tokens de imagen. El presupuesto total de conversacion durante el entrenamiento es de 8.192 tokens.

El entrenamiento uso la variante cuantizada a 4 bits de unsloth del modelo base, 1.938 registros sinteticos de tarea, 2 GPUs T4 con DDP, dos epocas (486 pasos de optimizador), learning rate 1e-4 y batch efectivo de 8. El export publicado corresponde a la epoca 2. La validacion se realizo sobre 32 registros sinteticos fijos reservados, procedentes de 16 imagenes, y el autor advierte que son puntuaciones de seleccion y no resultados sobre el conjunto de desarrollo ni el conjunto oculto de la competicion. El adaptador incluye metadatos de despliegue (submission_config.json, system_prompt.txt, deployment_audit.json) que definen un flujo de dos partes: la parte 1 recibe la plantilla de usuario `{schema}` y la parte 2 va vacia, ambas con el mismo system prompt compartido y decodificacion greedy (temperatura 0, top_p 1, maximo 4.096 tokens de salida, recortado al contexto restante cuando sea necesario).

## Capacidades

- Comprension de imagenes de documentos y generacion de salida de texto a partir de imagen y texto (pipeline image-text-to-text).
- Generacion de JSON estricto orientada a esquemas: la validacion reporta 31 de 32 salidas como objeto JSON estricto en la epoca 2.
- Extraccion estructurada en dos partes segun la plantilla `{schema}` definida en submission_config.json.
- Procesamiento de imagenes de alta resolucion hasta 4.096 tokens de imagen por muestra.
- Conversacion multi-turno sujeta al presupuesto de 8.192 tokens.
- Capacidades heredadas del base Qwen3-VL-2B-Instruct (vision, texto, posible tool calling) no documentadas ni validadas en esta ficha.
- Idioma principal declarado: vietnamita.

## Casos de uso

- Extraccion de campos estructurados de documentos escaneados: el adaptador se entrena para producir JSON estricto a partir de una plantilla de esquema, por lo que encaja en pipelines de digitalizacion de formularios, facturas o registros administrativos en vietnamita.
- Procesamiento por lotes de imagenes de alta resolucion: con hasta 4.096 tokens de imagen y dimensiones nativas, es adecuado para documentos densos donde recortar la imagen degradaria la lectura.
- Prototipado rapido de asistentes documentales: al ser un LoRA de 17,4 M de parametros sobre un base de 2B, el coste de almacenamiento y de despliegue es bajo, lo que permite iterar sobre el esquema de salida sin reentrenar el modelo completo.
- Evaluacion comparativa de tecnicas de ajuste: la receta (unsloth 4-bit, DDP en 2 T4, rango 16) sirve como referencia reproducible para equipos con hardware modesto.
- Tareas de conversion imagen-a-JSON en entornos con restricciones de VRAM: el tamano total (2,14B de parametros) permite ejecucion en GPUs de consumo si se cuantiza el base, aunque el autor no documenta cuantizaciones de inferencia.
- Filtrado y validacion de salidas estructuradas: la metrica de tasa de JSON estricto (31/32) es util para decidir si el adaptador necesita un validador posterior en produccion.

## Benchmarks y rendimiento

Los unicos datos publicados son las puntuaciones de seleccion del autor sobre 32 registros sinteticos reservados (16 imagenes), no sobre el conjunto de desarrollo ni el oculto de la competicion.

| Metrica | Epoca 1 | Epoca 2 |
|---|---:|---:|
| Puntuacion combinada del notebook del organizador | 0,890272 | 0,906206 |
| Parte 1 | 0,961954 | 0,975868 |
| Parte 2 | 0,842483 | 0,859765 |
| Tasa de objeto JSON estricto | 30/32 | 31/32 |
| Limites de salida alcanzados | 0 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, DocVQA u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base tiene 2,13B de parametros y el adaptador 17,4 M, por lo que en fp16 el base ronda los 4,3 GB de pesos y en 4 bits aproximadamente 1,1 GB, sin contar el vision tower ni el coste de activaciones con imagenes de hasta 4.096 tokens.
- GPU de entrenamiento documentadas: 2 x NVIDIA T4 con DDP y precision 4 bits (unsloth), lo que situa el entrenamiento en el rango de GPUs de 16 GB.
- GPUs recomendadas: no especificadas por el autor; por tamano, el base cabe en GPUs de consumo de 8-16 GB en cuantizacion, aunque no hay validacion publicada.
- Despliegue: el autor menciona vLLM como entorno del organizador, pero indica que la carga real sobre la version de vLLM del organizador no se ha probado; deployment_audit.json recoge comprobaciones de carga y sus limites. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qbisme/nhkt-qwen3vl-2b-lora-v4-ddp | 2,14B totales (17,4 M adaptador) | 8.192 tokens de entrenamiento | Apache 2.0 | Hugging Face, 0 descargas | Adaptador experimental, validacion sintetica de 32 registros |
| Qwen/Qwen3-VL-2B-Instruct | 2,13B | no disponible en esta ficha | Apache 2.0 (segun el adaptador) | Hugging Face, modelo base publico | Base sin ajuste especifico de documentos |
| Qwen2.5-VL-3B-Instruct | aproximadamente 3B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Alternativa de la misma familia y rango de tamano; datos de rendimiento no verificados aqui |

No se dispone de datos de benchmarks comparativos entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Validacion muy limitada: solo 32 registros sinteticos de 16 imagenes; el autor advierte que no son resultados sobre el conjunto de desarrollo ni el oculto de la competicion.
- Riesgo de sobreajuste al formato: la parte 2 obtiene 0,859765 frente a 0,975868 de la parte 1, lo que sugiere mayor dificultad en la segunda mitad de la tarea.
- Tasa de JSON estricto de 31/32 implica que aproximadamente el 3 % de las salidas no cumple el formato en la validacion; en produccion conviene un validador posterior.
- Carga no verificada en vLLM: el autor indica que no se ha probado la carga real sobre la version de vLLM del organizador.
- Idioma: solo se declara vietnamita; no hay evidencia de calidad en castellano u otros idiomas.
- Datos de entrenamiento sinteticos: el dominio y la distribucion de los 1.938 registros pueden no cubrir documentos reales.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones y posibles sesgos del modelo base Qwen3-VL-2B-Instruct, no evaluados en esta ficha.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/qbisme/nhkt-qwen3vl-2b-lora-v4-ddp
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Variante de entrenamiento: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit
