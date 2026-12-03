# Rayyer220/hedgeschool-dates

## Resumen

Hedgeschool-dates es un ajuste fino por LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario Rayyer220 bajo el paraguas del proyecto Hedgeschool. El modelo está especializado en una única tarea estrecha: la aritmética de calendario en lenguaje natural. Dada una fecha de referencia (con su día de la semana) y una expresión como "tres días laborables antes del día 1 del mes que viene", el modelo devuelve la fecha resultante en formato YYYY-MM-DD.

El modelo se entrenó mediante SFT con LoRA (2.000 pasos) seguido de GRPO (100 pasos) sobre GPUs RTX 3090 arrendadas en Vast.ai, con un incidente de interrupción a mitad de entrenamiento que obligó a reanudar desde un checkpoint en el Hub (paso 800). El resultado se evaluó sobre un examen sellado de 200 ítems que el modelo nunca vio, obteniendo un 43% de acierto, frente al 0,5% del Qwen3.5-0.8B sin ajustar y el 86% de un Qwen3.8-27B.

Se trata, por tanto, de una ficha de un adaptador LoRA experimental y de alcance muy limitado, no de un modelo de propósito general. Su relevancia es más metodológica (demostrar un pipeline de entrenamiento con interrupciones y evaluación sellada) que práctica para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B); adaptador LoRA sobre el modelo base |
| Parametros totales | 752.393.024 (safetensors del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (presente en el repo); cuantizaciones concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. El entrenamiento consistió en dos fases: primero SFT con LoRA durante 2.000 pasos y después GRPO (Group Relative Policy Optimization) durante 100 pasos. El cómputo se realizó sobre instancias RTX 3090 interrumpibles arrendadas en Vast.ai.

El detalle técnico más destacable del proceso es la resiliencia del pipeline: a mitad del entrenamiento se produjo una expulsión (eviction drill) de la primera máquina, y el entrenamiento se reanudó en una segunda RTX 3090 desde el checkpoint del paso 800 alojado en el Hub. La evaluación se realizó sobre un conjunto sellado de 200 ítems no vistos, y el proyecto publica una cadena de hashes verificable en el navegador para auditar la lección. No se especifican el número de tokens de entrenamiento, la composición del dataset ni detalles del preentrenamiento del modelo base.

## Capacidades

- Conversión de expresiones de fecha en lenguaje natural a fecha absoluta en formato YYYY-MM-DD, dada una fecha de referencia con día de la semana.
- Manejo de expresiones relativas como "tres días laborables antes del día 1 del mes que viene".
- Aritmética de calendario básica (días laborables, desplazamientos de mes).
- No dispone de capacidades documentadas de generación de texto general, código, matemáticas avanzadas, visión, audio ni tool calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas.

## Casos de uso

- Normalización de fechas en pipelines de datos: convertir expresiones coloquiales de fecha en campos ISO 8601 para su ingestión en bases de datos o sistemas de planificación, siempre con validación posterior.
- Preprocesado de formularios y correos: extraer fechas relativas de texto libre de usuario y convertirlas a formato canónico antes de pasarlas a un sistema de agenda.
- Prototipado de asistentes de agenda: como componente especializado dentro de un sistema mayor que delega la aritmética de calendario a este modelo y el resto del diálogo a un LLM de mayor tamaño.
- Investigación sobre entrenamiento con interrupciones: el modelo sirve como caso de estudio reproducible de un pipeline SFT+GRPO con reanudación desde checkpoint y evaluación sellada.
- Evaluación de técnicas de ajuste en modelos pequeños: útil para comparar LoRA+GRPO frente a alternativas en tareas de razonamiento simbólico acotado.
- Docencia y demostración: ejemplo didáctico de cómo un modelo de 0,8B mejora de un 0,5% a un 43% en una tarea concreta mediante ajuste fino, sin alcanzar a un modelo de 27B.

## Benchmarks y rendimiento

Evaluación sobre un examen sellado de 200 ítems (aritmética de calendario), según la model card:

| Modelo | Acierto |
|---|---|
| Qwen3.5-0.8B, tal como se publicó | 0,5% |
| Qwen3.5-0.8B con 3 ejemplos resueltos (few-shot) | 2% |
| Qwen3.8-27B | 86% |
| Hedgeschool-dates (este ajuste) | 43% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 0,8B más un adaptador LoRA, cabe holgadamente en GPUs de consumo; en FP16 el modelo base ronda 1,6 GB y en cuantización GGUF de 4 bits aproximadamente 0,5 GB (estimación, no confirmada en la model card).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090); para entrenamiento se usaron RTX 3090.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: llama.cpp u Ollama para los pesos GGUF; vLLM o TGI para los pesos safetensors; el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hedgeschool-dates | 0,8B (adaptador) | no disponible | Aritmética de calendario | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | Propósito general | no disponible | Hugging Face |

La comparación directa solo es posible en la tarea de calendario: el ajuste supera ampliamente a su base (43% frente a 0,5%) pero queda muy por debajo del modelo de 27B (86%). No se dispone de datos para comparar con otros adaptadores especializados en fechas.

## Limitaciones y advertencias

- Rendimiento limitado: 43% de acierto en la tarea objetivo implica que más de la mitad de las consultas fallan; no es apto para producción sin validación humana o verificación programática.
- Alcance muy estrecho: solo se ha entrenado y evaluado para conversión de fechas; no debe usarse como modelo conversacional general.
- Riesgo de alucinación: en aritmética de calendario, un fallo produce una fecha plausible pero incorrecta, difícil de detectar sin comprobación externa.
- Idiomas soportados no documentados; se desconoce si funciona fuera del inglés.
- Longitud de contexto no documentada.
- Sesgos: no se documentan sesgos específicos, pero al heredar el modelo base puede reproducir los suyos.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del ajuste desaconseja su uso en producción sin auditoría.
- El entrenamiento se realizó sobre GPUs interrumpibles con una reanudación desde checkpoint; no se documenta si esto afectó a la estabilidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rayyer220/hedgeschool-dates
- Repositorio del proyecto Hedgeschool: https://github.com/RaYYeR220/hedgeschool
- Replay de la lección con verificación de cadena de hashes: https://hedgeschool.vercel.app/lessons/20261129-170913-6019
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
