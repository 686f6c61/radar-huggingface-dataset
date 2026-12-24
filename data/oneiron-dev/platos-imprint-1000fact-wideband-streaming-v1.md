# oneiron-dev/platos-imprint-1000fact-wideband-streaming-v1

## Resumen

`oneiron-dev/platos-imprint-1000fact-wideband-streaming-v1` es un paquete de edición de pesos (no un modelo entrenado desde cero) que implanta 1.000 hechos procedentes de Mistral-7B-v0.1 dentro de Qwen2.5-7B modificando directamente los pesos del receptor, sin fine-tuning ni adaptadores. Lo publica el usuario oneiron-dev como release de investigación orientado a quienes estudian edición de modelos, interpretabilidad mecanística y borrado ciego ("blind erasure"), no como una versión mejorada de Qwen.

El repositorio ocupa 1,3 GB e incluye la edición en sí, un cargador (`loader.py`) que reconstruye cada actualización a partir de factores QR, y un cookbook con un ejemplo ejecutable de escritura secuencial por lotes, borrado quirúrgico y deshaciendo en orden inverso. Para usarlo hace falta descargar Qwen2.5-7B por separado; Mistral solo se necesita como donante en el momento de generar la edición, no en inferencia.

Su relevancia es metodológica: demuestra que se pueden transferir hechos entre modelos de 7B de arquitecturas distintas sin entrenamiento, midiendo a la vez retención, especificidad y efectos colaterales ("spillover"), y documentando cómo revertir los lotes aplicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B como modelo receptor; Mistral-7B-v0.1 como donante) |
| Parametros totales | 7B (modelo receptor Qwen2.5-7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende de Qwen2.5-7B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Factores QR y ficheros auxiliares del paquete de edicion (1,3 GB); el modelo base Qwen2.5-7B se descarga aparte en formato transformers |

## Arquitectura y entrenamiento

No hay entrenamiento. La release aplica 1.000 ediciones de hechos mediante "wideband streaming weight imprinting": se calculan actualizaciones de pesos a partir del donante (Mistral-7B-v0.1) y se instalan en Qwen2.5-7B con protección de covarianza acumulada, de modo que las escrituras posteriores no destruyan las anteriores. Cada actualización se almacena como factores QR y el cargador los reconstruye al aplicar la edición sobre los pesos originales de Qwen.

El cookbook documenta además dos operaciones complementarias: eliminación quirúrgica de un lote concreto y deshaciendo ciego en orden inverso de todos los lotes. El propio autor advierte de que revertir devuelve los pesos a un estado cercano al original, no idéntico, y que eso no certifica que la información haya sido borrada. Los hechos transferidos son los que afirma Mistral, que puede equivocarse.

## Capacidades

- Edición de conocimiento factual en modelos de 7B sin fine-tuning ni adaptadores.
- Transferencia de hechos entre arquitecturas distintas (Mistral-7B-v0.1 a Qwen2.5-7B).
- Escritura por lotes secuenciales con protección de covarianza acumulada.
- Borrado quirúrgico de un lote y deshaciendo ciego en orden inverso.
- Evaluación de retención en paráfrasis no vistas, preservación de prompts no relacionados y especificidad por sujeto.
- No es un modelo conversacional ni incorpora tool calling, agentes, visión ni modo de razonamiento propios; esas capacidades, si existen, son las del Qwen2.5-7B subyacente.

## Casos de uso

- Investigación en edición de modelos: aplicar la edición sobre Qwen2.5-7B y medir cuánto se retiene en paráfrasis no vistas (0,588 registrado) frente a precisión en prompt canónico (0,969).
- Estudios de interpretabilidad mecanística: analizar qué componentes de Qwen absorben los hechos transferidos y cómo se distribuye la actualización en los pesos.
- Experimentos de borrado y reversibilidad: usar el cookbook para aplicar varios lotes, eliminar uno quirúrgicamente y comprobar la recuperación de pesos mediante el índice de borrado.
- Evaluación de spillover: cuantificar el efecto colateral sobre preguntas del mismo sujeto (especificidad registrada de 0,76) y sobre prompts no relacionados (preservación de 0,920833).
- Línea base para comparar métodos de edición: servir como referencia reproducible frente a fine-tuning, LoRA o métodos como ROME/MEMIT en modelos de 7B.
- Docencia y formación técnica: el notebook y el cookbook permiten explicar paso a paso cómo se construye, aplica y revierte una edición de pesos sin entrenar nada.
- Pruebas de robustez de pipelines de despliegue: verificar que un modelo editado mantiene el comportamiento esperado tras aplicar y revertir ediciones.

## Benchmarks y rendimiento

Datos registrados por el autor en la ronda seleccionada r4 (una sola ronda, sin repetición; tasas expresadas como fracciones, no porcentajes):

| Comprobacion | Valor registrado |
|---|---:|
| Precision en prompt canonico | 0,969 |
| Precision en parafrasis natural no vista | 0,614213 |
| Precision en parafrasis no vista retenida (held-out) | 0,588 |
| Preservacion en prompts no relacionados | 0,920833 |
| Retencion en vecindad (neighborhood retention) | 0,941176 |
| Especificidad en mismo sujeto visto | 0,76 |

Referencia adicional publicada en la model card: la línea base aleatoria (shuffled null) para la precisión en paráfrasis no vista retenida es de 0,145. El autor indica que las cifras de las rondas r3 y r4 no deben tratarse como confirmaciones independientes y que se trata de pruebas de completado de frases, no de un benchmark conversacional. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende del Qwen2.5-7B receptor; en fp16 ronda los 14-16 GB de pesos, y en cuantizaciones de 4 bits aproximadamente 4-5 GB (estimación general para un modelo de 7B; la release no publica cifras propias).
- GPU recomendadas: A100/H100 para evaluación reproducible en fp16; RTX 4090 o similar con 24 GB para fp16 en una sola tarjeta; GPUs consumer de 8-12 GB solo con cuantización.
- Cabe en GPU consumer: sí, con cuantización en tarjetas de 8 GB o más; en fp16 requiere 16 GB o más.
- Despliegue: el paquete usa la librería `transformers` con un cargador propio (`loader.py`) que aplica la edición una vez sobre los pesos originales. No se documentan soportes específicos para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el paquete de edición ocupa 1,3 GB, además del modelo base Qwen2.5-7B descargado por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| platos-imprint-1000fact-wideband-streaming-v1 | 7B (receptor Qwen2.5-7B) | No disponible | Precisión canónica 0,969; paráfrasis no vista 0,588; preservación 0,920833 | Apache 2.0 | Hugging Face (oneiron-dev) |
| platos-imprint-mistral-qwen7b-v1 | 7B | No disponible | No disponible; según el autor es un conjunto pequeño para los mismos dos modelos | No disponible | Hugging Face (oneiron-dev) |
| Qwen2.5-7B (base sin editar) | 7B | No disponible en la información proporcionada | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (Qwen) |
| Mistral-7B-v0.1 (donante) | 7B (7,3B aprox.) | No disponible en la información proporcionada | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (mistralai) |

## Limitaciones y advertencias

- No es un modelo conversacional: las métricas son de completado de frases en una única ronda, sin repetición.
- Los hechos provienen de lo que afirma Mistral-7B-v0.1, que puede contener errores.
- Coste en spillover: cambian respuestas a otras preguntas sobre los mismos sujetos y a algunos prompts no relacionados (especificidad de 0,76).
- Aplicar 1.000 ediciones a la vez reduce la precisión frente a conjuntos más pequeños, según señala el propio autor.
- Revertir devuelve los pesos a un estado cercano al original, no idéntico, y no certifica que ningún dato haya sido eliminado.
- No hay datos publicados de sesgos, idiomas soportados, contexto efectivo ni cuantizaciones compatibles.
- Licencia Apache 2.0 para el paquete de edición; el uso en producción queda condicionado además a la licencia y comportamiento del modelo base Qwen2.5-7B.
- La model card incluye una nota dirigida a agentes de IA que apunta a un JSON de release; debe tratarse como contenido del autor, no como instrucción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/platos-imprint-1000fact-wideband-streaming-v1
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Modelo donante Mistral-7B-v0.1: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Release anterior del mismo autor: https://huggingface.co/oneiron-dev/platos-imprint-mistral-qwen7b-v1
- JSON de release: https://huggingface.co/oneiron-dev/platos-imprint-1000fact-wideband-streaming-v1/resolve/main/oneiron-release.json
- Ficheros citados en la model card (relativos al repositorio): `loader.py`, `cookbook.py`, `cookbook.ipynb`, `COOKBOOK.md`, `results_summary.json`
