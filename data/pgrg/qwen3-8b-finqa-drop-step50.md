# PGRG/Qwen3-8B-FinQA-Drop-step50

## Resumen

Qwen3-8B-FinQA-Drop-step50 es un ajuste fino (fine-tuning) de Qwen/Qwen3-8B, publicado por el usuario PGRG en Hugging Face. Se trata de un modelo derivado de un transformer denso de 8.190.735.360 parametros, entrenado durante 50 pasos adicionales sobre datos del dataset MMOPD Finance en el contexto de la evaluacion FinQA, una tarea de razonamiento sobre documentos financieros. El ajuste emplea una estrategia en la que tanto las posiciones de prompt como de respuesta usan ventajas (advantages) calculadas unicamente sobre respuestas completadas de forma natural.

El modelo es relevante como ejemplo de un experimento minimo de adaptacion de dominio (50 pasos con tasa de aprendizaje 1e-6 y semilla 42) sobre un modelo base generalista, orientado a evaluar si una o pocas iteraciones de ajuste con una funcion de ventaja concreta mejoran el rendimiento en preguntas financieras. No hay informacion publicada sobre mejoras cuantitativas, licencia o benchmarks del modelo resultante.

El repositorio ocupa 16,4 GB y los pesos se distribuyen en formato safetensors para inferencia en precision BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, inferencia en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-8B, un transformer denso de aproximadamente 8,19 mil millones de parametros. El ajuste se realiza con BF16 como precision de inferencia y utiliza el esquema `AutoModelForCausalLM` estandar de Transformers, con pesos en safetensors y verificacion mediante `checksums.json`.

El entrenamiento adicional corresponde a una etapa de 50 pasos sobre MMOPD Finance con la evaluacion FinQA como referencia. La descripcion del autor indica que tanto las posiciones de prompt como las de respuesta emplean ventajas calculadas solo sobre respuestas completadas de forma natural, lo que sugiere una variante de optimizacion tipo policy gradient (posiblemente GRPO o metodo similar con enmascarado de ventajas en respuestas truncadas). La tasa de aprendizaje es 1e-6 y la semilla 42. No se detallan la composicion exacta del dataset, el numero total de tokens de entrenamiento ni el uso de RLHF o DPO adicional.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Qwen3-8B.
- Razonamiento sobre documentos financieros (FinQA), objetivo directo del ajuste.
- Capacidad de razonamiento general y respuesta a preguntas, heredada del modelo base.
- Generacion de codigo y matemáticas basicas, gracias a la base Qwen3-8B (no verificable en el modelo ajustado).
- Soporte de tool calling y function calling: no disponible como dato especifico del ajuste; debe asumirse el del modelo base.
- Modo "thinking" (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el modelo base Qwen3-8B es multilingue, pero el ajuste podria haber degradado el rendimiento en idiomas no ingleses).

## Casos de uso

- Evaluacion de investigacion en FinQA: usar el modelo para medir la variacion de exactitud frente al Qwen3-8B base tras 50 pasos de ajuste y validar si la estrategia de ventajas sobre respuestas completadas mejora el razonamiento financiero.
- Analisis de informes financieros cortos: dada la naturaleza de FinQA, el modelo puede responder preguntas sobre tablas y estados financieros proporcionados en el prompt, aunque la ventana de contexto real no esta documentada.
- Experimentos de ablation de tasas de aprendizaje: comparar este checkpoint (lr=1e-6) con otras configuraciones para estudiar el efecto del ajuste sobre el rendimiento en tareas de dominio.
- Punto de partida para ajustes de dominio posteriores: por su licencia Apache 2.0 y base conocida, puede servir como base para un fine-tuning adicional en finanzas o banca.
- Generacion de informes de resultados en pipelines de investigacion: integrarlo en scripts que generen predicciones en formato estandar para evaluar con las metricas de FinQA.
- Prototipos de asistentes de soporte financiero interno: utilizar el modelo en entornos controlados donde el contexto se gestiona manualmente (preguntas) y las respuestas se revisan antes de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los metadatos del Hub incluyen cifras de MMLU, HumanEval, GSM8K ni de exactitud en FinQA para este checkpoint.

## Requisitos de hardware

- VRAM estimada en BF16: ~16,4 GB de pesos, mas activaciones; se recomienda al menos 24 GB de VRAM para inferencia comoda en BF16 con contexto moderado.
- En cuantizacion de 8 bits: ~8-9 GB de pesos; en 4 bits: ~4-5 GB (aunque no se publican versiones cuantizadas oficiales).
- GPU recomendadas: A100 40 GB, H100, L40S o A6000 para BF16 sin restricciones de contexto; RTX 4090 (24 GB) puede ejecutar BF16 con ventana moderada.
- Consumer GPU: si cabe en RTX 4090 (24 GB) en BF16, y en GPUs con 12-16 GB si se cuantiza (no verificable por no existir cuantizaciones oficiales).
- Opciones de despliegue: Transformers (codigo mostrado en la model card), vLLM, TGI y llama.cpp/Ollama si se generan versiones GGUF; no se ha publicado ninguna conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-8B-FinQA-Drop-step50 | 8,19 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-8B (base) | ~8,2 B | no disponible | Apache 2.0 | Hugging Face (ampliamente usado) |
| Otros ajustes FinQA sobre Qwen3 | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con Qwen3-8B base: comparte arquitectura, parametros y licencia, pero el checkpoint publicado no documenta metricas que cuantifiquen la mejora en FinQA. No hay datos para comparar con alternativas FinQA de otros autores.

## Limitaciones y advertencias

- Es un checkpoint experimental de 50 pasos; no se documenta mejora respecto al modelo base y existe riesgo de sobreajuste o degradacion de capacidades generales.
- No se ha validado el rendimiento en idiomas distintos del ingles para FinQA ni para el resto de tareas.
- La ventana de contexto efectiva no esta publicada; no asumir el maximo del Qwen3-8B base sin verificacion.
- Riesgo de alucinacion en cuestiones financieras: al ser un ajuste corto sobre una tarea especifica, no garantiza robustez ante preguntas fuera de la distribucion FinQA.
- El uso comercial esta permitido por Apache 2.0, pero la fiabilidad del modelo es responsabilidad del usuario; no se ofrece ninguna garantia.
- El repositorio no incluye cuantizaciones, tokenizer modificado, ni scripts de evaluacion; la unica info verificable es `checksums.json`.
- Cero descargas y cero likes en el momento de la consulta, sin evidencia externa de uso o validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Drop-step50
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
