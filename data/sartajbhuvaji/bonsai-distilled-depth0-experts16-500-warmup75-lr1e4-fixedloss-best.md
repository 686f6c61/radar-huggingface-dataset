# sartajbhuvaji/bonsai-distilled-depth0-experts16-500-warmup75-lr1e4-fixedloss-best

## Resumen

bonsai-distilled-depth0-experts16 es un modelo de lenguaje derivado de Qwen3-30B-A3B-Base mediante poda estructurada y destilación de conocimiento, siguiendo la receta Minitron aplicada por primera vez a un modelo de mezcla de expertos (MoE). Lo desarrolla Sartaj Bhuvaji dentro del proyecto bonsai, cuyo objetivo es reducir el coste de inferencia de modelos MoE manteniendo la mayor parte de su precisión. El modelo conserva las 48 capas originales pero elimina 16 de los 128 expertos enrutados por capa, quedándose con 112.

El resultado son aproximadamente 26,91 mil millones de parámetros, un 88,2 % del tamaño del modelo base (~30,5B), con una retención de precisión del 90,4 % en HumanEval-TS (0,648 frente a 0,717 de pass@1). Es un ajuste deliberadamente conservador: el autor lo describe como un corte ligero de expertos que prioriza la fidelidad sobre el ahorro de tamaño, y remite a otras variantes del barrido (experts64, experts8) para compromisos distintos entre tamaño y precisión.

El modelo está especializado en autocompletado de código TypeScript, se distribuye con licencia Apache 2.0 y formato safetensors, y es compatible con la librería transformers y con endpoints de inferencia. Su relevancia radica en demostrar que la poda estructurada sobre el eje de expertos en arquitecturas MoE es viable sin un colapso de rendimiento, un eje que los papers originales de Minitron no cubren.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), derivada de Qwen3-30B-A3B-Base |
| Parametros totales | 26.906.671.104 (~26,91B) |
| Parametros activos | no disponible (el modelo base Qwen3-30B-A3B activa ~3B; no se detalla el valor tras la poda) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B-Base, un transformer con mezcla de expertos de 48 capas y 128 expertos enrutados por capa. La poda aplicada es exclusivamente en el eje de expertos: se eliminan 16 de los 128 expertos por capa (quedan 112) y no se toca la profundidad (0 de 48 capas eliminadas). El proceso sigue la receta Minitron de poda estructurada más destilación de conocimiento (Muralidharan et al. 2024, Sreenivas et al. 2024), adaptada aquí a un MoE, una dimensión que ninguno de los dos trabajos originales aborda.

El entrenamiento consistió en un schedule corto de 500 pasos con pérdida fija, 75 pasos de warmup y un learning rate máximo de 1e-4, destilando contra el profesor sin corregir. El checkpoint publicado es el de mejor validación, correspondiente al paso 29. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de destilación ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto y código, con especialización declarada en autocompletado de TypeScript.
- Razonamiento y generación de código en el contexto de la suite HumanEval-TS (TypeScript MultiPL-E).
- Conversación multi-turno (etiqueta conversational en el repo).
- Herencia de las capacidades del modelo base Qwen3-30B-A3B-Base, aunque no se documenta su preservación tras la poda.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Autocompletado de código TypeScript en IDE: el modelo está entrenado y evaluado específicamente sobre HumanEval-TS, por lo que encaja como motor de sugerencias en editores y plugins de completion con un pass@1 de 0,648.
- Generación de tests unitarios en TypeScript: puede producir funciones de prueba a partir de firmas y descripciones, aprovechando su especialización en el lenguaje.
- Asistencia en migraciones de JavaScript a TypeScript: útil para inferir tipos, anotaciones y refactorizaciones guiadas en bases de código existentes.
- Generación de documentación técnica y comentarios de código: el modelo puede redactar JSDoc y explicaciones a partir del código fuente, tarea alineada con su entrenamiento en código.
- Chat de soporte para desarrolladores: al conservar la etiqueta conversational y derivar de un modelo base generalista, puede gestionar conversaciones técnicas multi-turno sobre APIs y errores de compilación.
- Prototipado de pipelines de generación de código en producción: su licencia Apache 2.0 y formato safetensors permiten desplegarlo con transformers o endpoints compatibles sin restricciones comerciales adicionales.
- Investigación sobre poda de MoE: sirve como checkpoint de referencia para estudiar la retención de precisión al eliminar expertos, comparándolo con las variantes experts64 y experts8 del mismo barrido.

## Benchmarks y rendimiento

HumanEval-TS (TypeScript MultiPL-E), suite completa de 159 problemas, temperatura 0,2, top-p 0,95:

| Modelo | pass@1 | Problemas resueltos |
|---|---|---|
| Qwen3-30B-A3B-Base (sin podar) | 0,717 | 114/159 |
| bonsai-distilled-depth0-experts16 | 0,648 | 103/159 |

Retención del 90,4 % de la precisión del base con el 88,2 % de sus parámetros. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~26,9B parámetros en safetensors ocupa unos 53,8 GB en precisión completa (tamaño del repo); en cuantización de 8 bits rondaría los 27 GB y en 4 bits unos 14 GB, aunque estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un despliegue en precisión completa requeriría GPUs de 80 GB (A100, H100) o reparto multi-GPU.
- ¿Cabe en GPU de consumo? No confirmado. En cuantizaciones agresivas (4 bits) podría caber en GPUs de 24 GB como la RTX 4090, pero el autor no publica cuantizaciones ni requisitos verificados.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles según la etiqueta endpoints_compatible. No se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval-TS pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsai-distilled-depth0-experts16 | ~26,91B | no disponible | 0,648 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Base | ~30,5B | no disponible | 0,717 | Apache 2.0 | Hugging Face |
| bonsai-distilled-depth0-experts64 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (colección bonsai) |
| bonsai-distilled-depth0-experts8 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (colección bonsai) |

Las variantes experts64 y experts8 pertenecen al mismo barrido del proyecto bonsai; el autor indica que experts64 ofrece mejor compromiso tamaño/precisión y experts8 mayor paridad de precisión, pero no se publican sus cifras en la información disponible.

## Limitaciones y advertencias

- Pérdida de precisión respecto al base: 0,648 frente a 0,717 en HumanEval-TS, es decir, 11 problemas menos resueltos de 159.
- Ahorro de tamaño limitado: al conservar las 48 capas y 112 de 128 expertos, la reducción es solo del 11,8 % en parámetros, por lo que el beneficio de inferencia es modesto.
- Especialización estrecha: el ajuste está orientado a TypeScript y no se documenta el rendimiento en otros lenguajes o tareas generales.
- Riesgo de alucinación: no evaluado ni documentado por el autor; se desconoce el impacto de la poda en la fiabilidad factual.
- Idiomas soportados no declarados: no hay garantía documentada de comportamiento multilingüe.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones del modelo base Qwen3-30B-A3B-Base.
- Repositorio de código privado: el autor indica que el código y el writeup completo están en un repositorio de GitHub privado, lo que limita la reproducibilidad.
- Adopción muy baja: 25 descargas y 0 likes en el momento de la consulta, sin validación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sartajbhuvaji/bonsai-distilled-depth0-experts16-500-warmup75-lr1e4-fixedloss-best
- Colección bonsai: https://huggingface.co/collections/sartajbhuvaji/bonsai-6adaa6c9472b58d28f07d796
- Modelo base Qwen3-30B-A3B-Base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Repositorio del proyecto (privado según el autor): github.com/SartajBhuvaji/bonsai
- Paper Minitron (poda estructurada): Muralidharan et al. 2024
- Paper de destilación asociado: Sreenivas et al. 2024
