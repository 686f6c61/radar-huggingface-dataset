# pankajpandey-dev/gemma-4-12b-hindi-instruct-checkpoints

## Resumen

Gemma 4 12B Hindi Instruct Checkpoints es un adaptador LoRA en formato PEFT desarrollado por el usuario pankajpandey-dev sobre el modelo base unsloth/gemma-4-12b-it. Se trata de un artefacto de investigación que busca ajustar el modelo base de Google para responder en hindi (código de idioma `hi`) mediante fine-tuning supervisado (SFT) con la librería TRL y el framework Unsloth.

El autor advierte explícitamente en la model card que este fine-tune **no se recomienda para uso en producción**, ya que en su propia evaluación el modelo base con un system prompt corto en hindi obtuvo mejores resultados (24 respuestas correctas sobre 25, frente a 20 correctas del LoRA). El adaptador se mantiene público únicamente para permitir la reproducción de la comparativa.

A pesar de su rendimiento inferior al prompt de referencia, el repositorio resulta relevante como ejemplo de metodología de evaluación comparativa entre fine-tuning y prompting lingüístico en un idioma de bajos recursos como el hindi, y como registro reproducible de los fallos típicos que aparecen al ajustar modelos multilingües con datos traducidos de forma automática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Gemma 4 12B); arquitectura interna del modelo base no disponible |
| Parametros totales | 12B en el modelo base; parametros del adaptador LoRA no disponibles (configuracion r=16, alpha=16) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificado en el repositorio; la model card muestra carga con `load_in_4bit=True` |
| Idiomas soportados | Hindi (`hi`), segun la metadata del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango aplicado sobre el modelo base `unsloth/gemma-4-12b-it`, un transformer de 12 mil millones de parámetros desarrollado por Google. La configuración del adaptador es LoRA con rango 16 y alpha 16. El entrenamiento se realizó mediante fine-tuning supervisado (SFT) usando TRL junto con optimizaciones de Unsloth, con una tasa de aprendizaje de 0,0001, tamaño de batch 1 con acumulación de gradientes de 8 y una única época de entrenamiento.

No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset. Sin embargo, los fallos observados por el autor (la conversión de dos puntos en el carácter devanagari «ः» en 45 ocasiones) apuntan a que los datos de entrenamiento incluían texto traducido de forma automática, lo que introdujo artefactos sistemáticos en el adaptador.

## Capacidades

- Generación de texto conversacional en hindi orientada a instrucciones.
- Razonamiento básico y resolución de preguntas factuales en hindi, aunque con 2 errores factuales documentados sobre 25 prompts evaluados.
- Soporte de conversación multi-turno heredado del modelo base, sujeto a las limitaciones propias del base Gemma 4 12B.
- Capacidades de tool calling, uso de agentes, visión o audio no documentadas en la información disponible.
- El adaptador se distribuye como artefacto de investigación; su uso fiable no está garantizado ni por el autor.

## Casos de uso

- Reproducción de experimentos de prompting frente a fine-tuning: el repositorio permite descargar el adaptador y comparar resultados con el system prompt documentado por el autor sobre el mismo conjunto de 25 prompts.
- Investigación en ajuste de modelos multilingües con datos traducidos: sirve como caso de estudio documentado de fallos concretos (artefactos «ः», respuestas excesivamente largas y errores factuales) que pueden guiar la selección y limpieza de datasets en proyectos futuros.
- Benchmarking de técnicas LoRA: la configuración r=16, alpha=16 permite reproducir el entrenamiento y evaluar el impacto de hiperparámetros en un modelo de 12B sobre un idioma de bajos recursos.
- Docencia y formación en fine-tuning: el ejemplo proporcionado de carga con `FastModel.from_pretrained` y `load_in_4bit=True` facilita la práctica en entornos con una sola GPU de consumo.
- Punto de partida para iteraciones futuras: cualquier equipo que quiera entrenar un adaptador en hindi más robusto puede partir de este registro para evitar repetir los fallos de dataset detectados.
- Evaluación de sesgo y calidad lingüística en hindi: el conjunto de evaluación `gemma-4-12b-hindi-eval25`, publicado por el autor, permite medir de forma comparativa respuestas de distintos modelos y adaptadores.

## Benchmarks y rendimiento

El autor publica una evaluación manual sobre 25 prompts en hindi:

| Métrica | Base + system prompt | Este LoRA |
|---|---|---|
| Correctas / parcialmente erróneas / erróneas | 24 / 1 / 0 | 20 / 3 / 2 |
| Artefactos «ः» por traducción | 2 | 45 |
| Longitud media de respuesta | 219 caracteres | 628 caracteres |

No se han publicado resultados en benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para el modelo base de 12B, la carga en 4 bits sugerida en la model card implica requisitos aproximados de 7-8 GB de VRAM, aunque este dato no lo confirma el autor.
- GPU recomendadas: no especificadas. El repositorio usa Unsloth, que está optimizado para GPUs NVIDIA Ampere o superiores.
- Compatibilidad con GPU de consumo: la carga en 4 bits indicada en la model card muestra que el modelo puede ejecutarse en GPUs de consumo, aunque no se detalla un modelo concreto.
- Opciones de despliegue: PEFT con `FastModel` de Unsloth; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Evaluación hindi (25 prompts) | Licencia | Estado |
|---|---|---|---|---|---|
| Gemma 4 12B base + system prompt en hindi | 12B | No disponible | 24 / 1 / 0 | Apache 2.0 | Recomendado por el autor |
| Este LoRA (pankajpandey-dev) | 12B + adaptador | No disponible | 20 / 3 / 2 | Apache 2.0 | Artefacto de investigación, no recomendado |
| Otros modelos de 12B para hindi | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor desaconseja su uso en producción: en su evaluación el modelo base con un system prompt corto obtiene resultados claramente superiores.
- Artefactos sistemáticos de tokenización: 45 apariciones del carácter «ः» sustituyendo a los dos puntos, probablemente por datos de entrenamiento traducidos automáticamente.
- Respuestas excesivamente largas (628 caracteres de media frente a 219 del base con prompt), con relleno propio de chatbot.
- Dos errores factuales documentados en 25 prompts.
- Idiomas soportados limitados al hindi según la metadata; no se documenta buen rendimiento en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el autor retira cualquier garantía sobre la calidad del adaptador.
- Se trata de un artefacto de investigación, no de un modelo destinado a despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pankajpandey-dev/gemma-4-12b-hindi-instruct-checkpoints
- Dataset de evaluación: https://huggingface.co/datasets/pankajpandey-dev/gemma-4-12b-hindi-eval25
- Colección Hindi LLM Series: https://huggingface.co/collections/pankajpandey-dev/hindi-llm-series-6a11d55437f564db4d387f89
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
