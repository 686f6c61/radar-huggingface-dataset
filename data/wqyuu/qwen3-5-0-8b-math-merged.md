# WqYuu/Qwen3.5-0.8B-Math-Merged

## Resumen

Qwen3.5-0.8B-Math-Merged es un modelo de lenguaje de 752 millones de parámetros resultado de la fusión (model merge) de dos checkpoints de la familia Qwen3.5: el modelo base `Qwen/Qwen3.5-0.8B` y el modelo ajustado por supervisión en dominio matemático `ermiaazarkhalili/Qwen3.5-0.8B-SFT-NuminaMath`, entrenado sobre el dataset NuminaMath. Lo publica el usuario WqYuu en Hugging Face y está orientado a la resolución de problemas matemáticos mediante generación de texto conversacional.

El modelo emplea la arquitectura `Qwen3_5ForCausalLM` (familia Qwen3.5, de tipo transformer causal) y se distribuye en pesos BF16 con formato safetensors, cargable con la librería `transformers` (el autor indica PyTorch 2.12.0 y Transformers 5.20.2 como entorno de referencia). Su relevancia actual radica en que demuestra una técnica de fusión de pesos aplicada a un modelo de menos de 1000 millones de parámetros para especializarlo en matemáticas sin perder por completo las capacidades generales del modelo base.

La ficha se basa únicamente en la información disponible en el Hub y la model card; no se han publicado detalles sobre la longitud de contexto, los datos de entrenamiento del merge ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer causal, familia Qwen3.5) |
| Parametros totales | 752.393.024 (aproximadamente 0,75 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible oficialmente; los pesos se distribuyen en BF16 y son cuantizables a otros formatos con herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un merge de dos checkpoints de la misma arquitectura Qwen3.5: el base `Qwen/Qwen3.5-0.8B` y un SFT (supervised fine-tuning) sobre NuminaMath denominado `Qwen3.5-0.8B-SFT-NuminaMath`. La model card indica que se ha utilizado "un nuevo método de fusión de modelos propio" del autor, pero no se especifica el algoritmo exacto (lineal, SLERP, TIES, DARE u otro) ni los hiperparámetros del merge.

No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo entrenamiento con RLHF o DPO. La arquitectura de inferencia esperada es `Qwen3_5ForCausalLM`, y la plantilla de chat soporta el parámetro `enable_thinking=False` para desactivar el modo de razonamiento (etiquetas think) de la familia Qwen3.5.

## Capacidades

- Generación de texto conversacional en formato chat mediante la plantilla de la familia Qwen3.5.
- Resolución de problemas matemáticos como dominio objetivo declarado del modelo.
- Modo de razonamiento (thinking) activable o desactivable mediante `enable_thinking=False` en la plantilla de chat.
- Capacidades generales heredadas del modelo base Qwen3.5-0.8B (no detalladas en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; parcialmente cubierto por el modo thinking de la familia Qwen3.5.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles; el tag `qwen3_5_text` indica un modelo de texto.

## Casos de uso

- Tutoría matemática educativa: el modelo puede generar explicaciones paso a paso de ejercicios de álgebra, cálculo o aritmética, aprovechando su ajuste SFT sobre NuminaMath y la posibilidad de activar el modo thinking para problemas que requieran razonamiento intermedio.
- Generación de soluciones en pipelines de evaluación matemática: útil como baseline ligero para comparar en conjuntos tipo GSM8K o MATH, dado su tamaño reducido (752 M de parámetros) que permite ejecutar muchas evaluaciones en poco hardware.
- Prototipado de asistentes conversacionales en dominio científico: al conservar parte del comportamiento del modelo base Qwen3.5-0.8B, puede usarse como chatbot de propósito general con sesgo hacia contenido matemático en entornos de desarrollo.
- Inferencia en entornos con recursos limitados: al caber en una GPU de consumo o incluso en CPU con cuantización, es adecuado para demos locales con `transformers` o para despliegues en un único servidor pequeño.
- Filtrado y clasificación de enunciados matemáticos: puede emplearse para reformular, resumir o clasificar problemas matemáticos en bases de datos de ejercicios.
- Investigación sobre técnicas de model merging: sirve como caso de estudio reproducible para evaluar si la fusión de un modelo base con un SFT especializado en matemáticas mantiene la ganancia de dominio sin degradar la capacidad general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,5 GB de pesos (752 M de parámetros x 2 bytes) más overhead de KV cache y activaciones; el repositorio ocupa 1,5 GB en el Hub.
- En cuantización de 8 bits: alrededor de 0,8 GB de pesos; en 4 bits: alrededor de 0,4 GB de pesos (estimación a partir del número de parámetros, no de una medición publicada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo en BF16 con margen; una RTX 4090 o A100/H100 lo ejecutan sobradamente. No se publican cifras de latencia ni throughput.
- GPUs de consumo: cabe en tarjetas como RTX 3060, RTX 4060, RTX 3080, RTX 4090, y en GPUs integradas o CPUs modernas si se cuantiza a 4 bits con llama.cpp.
- Opciones de despliegue: `transformers` con `Qwen3_5ForCausalLM` y `device_map="auto"` (recomendado por el autor); el tag `endpoints_compatible` sugiere compatibilidad con los endpoints gestionados de Hugging Face. La model card no documenta GGUF, vLLM, Ollama ni TGI, pero la arquitectura Qwen es compatible con las herramientas habituales del ecosistema.
- Entorno de referencia documentado: PyTorch 2.12.0 y Transformers 5.20.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WqYuu/Qwen3.5-0.8B-Math-Merged | 752 M | no disponible | Matemáticas generales (merge base + SFT NuminaMath) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | no disponible en la info | no disponible | Propósito general | Apache 2.0 (según la familia Qwen) | Hugging Face |
| ermiaazarkhalili/Qwen3.5-0.8B-SFT-NuminaMath | no disponible en la info | no disponible | Matemáticas (SFT sobre NuminaMath) | no disponible | Hugging Face |

El modelo fusionado se sitúa como una variante especializada en matemáticas del base `Qwen3.5-0.8B`, frente al que la principal diferencia declarada es el ajuste de dominio; frente al SFT de origen, la diferencia es el método de fusión de pesos, que el autor indica como propio. No se dispone de datos de rendimiento comparados en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos**: no hay información sobre evaluación de sesgos; hereda los del modelo base y del dataset NuminaMath, no analizados en la model card.
- **Alucinación**: riesgo esperable en un modelo de 0,75 mil millones de parámetros, especialmente en problemas matemáticos de varios pasos; no se documenta tasa de error ni fiabilidad verificada.
- **Contexto e idiomas**: no se especifica la longitud de contexto ni la lista de idiomas soportados, por lo que su uso en conversaciones largas o en idiomas distintos del inglés/chino debe validarse empíricamente.
- **Detalles del merge no reproducibles**: el autor no describe el método de fusión ni hiperparámetros, lo que limita la reproducibilidad científica del resultado.
- **Licencia**: Apache 2.0, permisiva para uso comercial; el autor indica que el modelo sigue la licencia y términos de los modelos padre (LICENSE, NOTICE y páginas de los modelos upstream), que conviene revisar antes de producción.
- **Caveat de producción**: las descargas y likes son 0 en el momento de la consulta y el modelo se publicó el mismo día; no hay validación comunitaria ni benchmarks que respalden su calidad en tareas matemáticas.
- **Soporte de tool calling y agentes**: no documentado; no asumir su funcionamiento sin pruebas.
- **Compatibilidad**: requiere versiones recientes de `transformers` (el autor cita 5.20.2) por el uso de `Qwen3_5ForCausalLM`; instalaciones más antiguas no podrán cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/WqYuu/Qwen3.5-0.8B-Math-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo SFT de dominio: https://huggingface.co/ermiaazarkhalili/Qwen3.5-0.8B-SFT-NuminaMath
