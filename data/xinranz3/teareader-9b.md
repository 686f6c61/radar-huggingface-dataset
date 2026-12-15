# xinranz3/TeaReader-9B

## Resumen

TeaReader-9B es un adaptador LoRA publicado por xinranz3 sobre el modelo base Qwen/Qwen3.5-9B, diseñado para predecir la evolución de curvas de entrenamiento de modelos de lenguaje a partir del primer 20 % de la curva, la configuración numérica del run y una tarjeta de texto descriptiva. El adaptador se entrenó con 1.000 actualizaciones (batch efectivo 8, learning rate 2e-4) sobre un conjunto de 8.727 runs públicos (82.341 ejemplos) y se publica en tres semillas (`seed1`, `seed2`, `seed3`) que corresponden a las reportadas en el artículo arXiv:2611.30141.

El modelo resuelve un problema concreto de investigación: estimar el rendimiento futuro de un entrenamiento (curvas de pérdida, recompensa de RL, métricas de fine-tuning) sin esperar a completarlo, lo que permite comparar configuraciones y detectar runs problemáticos de forma temprana. Su relevancia actual radica en que el artículo evalúa si los LLM pueden predecir dinámicas de entrenamiento y publica un benchmark específico ("Tea Leaves") con conjuntos de test aislados por linaje y familia de sweep.

El repositorio ocupa 1,4 GB y contiene únicamente los pesos del adaptador LoRA (r = 64, alpha = 128 sobre las proyecciones de atención y MLP), no el modelo base completo. La licencia es Apache-2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r = 64, alpha = 128) sobre proyecciones de atención y MLP de Qwen/Qwen3.5-9B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.5-9B no detalla desglose en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; `adapter_model.safetensors` por semilla) |

## Arquitectura y entrenamiento

TeaReader-9B es un adaptador PEFT LoRA de rango 64 y alpha 128 aplicado sobre las proyecciones de atención y MLP de Qwen/Qwen3.5-9B. No modifica la arquitectura del modelo base: se carga con `PeftModel.from_pretrained` sobre el checkpoint `Qwen/Qwen3.5-9B` en la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. El entrenamiento consistió en 1.000 actualizaciones con batch efectivo 8 y learning rate 2e-4, y se publican tres semillas (`seed1`, `seed2`, `seed3`) con sus hashes SHA-256 del fichero de pesos.

Los datos de entrenamiento provienen de un pool de 8.727 runs públicos (82.341 ejemplos): sweeps de preentrenamiento extraídos de experiment trackers públicos y runs de fine-tuning, preference-tuning y RL leídos de repositorios públicos de Hugging Face, con exclusión de todas las familias de sweep presentes en los conjuntos de test. Cada ejemplo combina los diez puntos `{x, value}` del prefijo hasta `x = 0.2`, la configuración numérica reportada, una tarjeta de texto del run (fuente, etapa, proyecto, métrica y hechos conocidos, con `unknown` en campos ausentes) y metadatos de tarea. La salida es un JSON con cuantiles p10, p50 y p90 expresados como ratio respecto al último valor observado del prefijo.

## Capacidades

- Predicción de curvas de entrenamiento: dado el primer 20 % de una curva, la configuración numérica y una tarjeta de texto del run, devuelve cuantiles p10, p50 y p90 para los puntos futuros de la curva.
- Salida estructurada en JSON: el modelo responde con el formato `{"predictions": [{"x": ..., "p10": ..., "p50": ..., "p90": ...}, ...]}` en ratios respecto al último valor del prefijo.
- Estimación de incertidumbre: los tres cuantiles permiten cuantificar la dispersión de la predicción, no solo el valor central.
- Soporte de curvas de pérdida y de recompensa de RL (aunque el rendimiento en RL es deficiente, ver más abajo).
- Uso de metadatos textuales del run: incorpora la tarjeta descriptiva del experimento junto con la configuración numérica.
- No se documentan capacidades generales de generación de texto, código, matemáticas, visión, tool calling ni agentes: el adaptador está especializado en la tarea de forecasting de curvas.

## Casos de uso

- Selección temprana de hiperparámetros: tras el primer 20 % de un sweep, TeaReader-9B puede predecir la curva final de cada configuración y descartar las que no van a converger, ahorrando cómputo de GPU en sweeps largos.
- Detección de runs anómalos: comparar la curva prevista con la observada en el 20-50 % del entrenamiento permite identificar divergencias (learning rate demasiado alto, datos corruptos) antes de completar el run.
- Planificación de presupuesto de entrenamiento: estimar la pérdida final esperada de un run de preentrenamiento o fine-tuning a partir de la configuración y la tarjeta del experimento, para decidir si merece la pena continuar.
- Análisis retrospectivo de experiment trackers: aplicar el adaptador sobre runs históricos públicos para estudiar qué configuraciones predicen mejor el rendimiento final y validar hipótesis sobre dinámicas de entrenamiento.
- Investigación en meta-aprendizaje: usar las predicciones como señal auxiliar en pipelines que aprenden a predecir el rendimiento de modelos o a optimizar configuraciones de entrenamiento.
- Benchmark de métodos de forecasting: servir como línea base fuerte (skill score medio 0,717 en curvas de pérdida de preentrenamiento y fine-tuning) frente a la que comparar métodos nuevos de predicción de curvas.
- Evaluación de runs de RL: con la advertencia de que el skill score en curvas de recompensa de RL es negativo (−0,32 de media), por lo que no es adecuado como predictor fiable en ese dominio.

## Benchmarks y rendimiento

Skill score `S` en los conjuntos de test de Tea Leaves (0 = repetir el último valor observado, 1 = pronóstico perfecto):

| Semilla | Preentrenamiento y fine-tuning (300 runs) | RL (parte de 96 runs) | Runs de comunidad (232) |
|---|---:|---:|---:|
| `seed1` | 0,673 | −0,36 | 0,27 |
| `seed2` | 0,746 | −0,39 | 0,29 |
| `seed3` | 0,732 | −0,22 | 0,34 |
| Media | 0,717 | −0,32 | 0,30 |

En curvas de pérdida el lector iguala al mejor LLM del artículo. En curvas de recompensa de RL es peor que repetir el último valor observado, y el artículo concluye que añadir más runs públicos no corrige este problema. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 1,4 GB y se carga sobre Qwen/Qwen3.5-9B en bfloat16 con `device_map="auto"`, por lo que el requisito dominante es el del modelo base de 9B (aproximadamente 18-20 GB en bfloat16, estimación orientativa no confirmada en la información proporcionada).
- GPU recomendadas: no disponible; el ejemplo de uso emplea `device_map="auto"` y bfloat16, compatible con GPUs de 24 GB o superiores si el modelo base cabe en memoria.
- Cabe en consumer GPU: no disponible de forma confirmada; con cuantización del modelo base podría caber en GPUs de 24 GB, pero no se documenta.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con `AutoModelForCausalLM`, `AutoTokenizer` y `PeftModel.from_pretrained`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Tea Leaves | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TeaReader-9B (este) | Adaptador LoRA sobre Qwen3.5-9B | no disponible | Skill score medio 0,717 en pérdida; −0,32 en RL; 0,30 en comunidad | Apache-2.0 | Hugging Face (xinranz3/TeaReader-9B) |
| TeaReader-2B | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (xinranz3/TeaReader-2B) |
| Mejor LLM del artículo (sin identificar) | no disponible | no disponible | Igualado por TeaReader-9B en curvas de pérdida | no disponible | no disponible |

La información proporcionada solo permite comparar con TeaReader-2B (mencionado como referencia por su fichero de 918 runs) y con el "mejor LLM del artículo", cuyo nombre no se detalla. No hay datos suficientes para comparar con alternativas de la misma categoría fuera del artículo.

## Limitaciones y advertencias

- Rendimiento negativo en curvas de recompensa de RL: el skill score medio es −0,32, peor que repetir el último valor observado; el artículo indica que más runs públicos no lo corrigen.
- Rendimiento moderado en runs de comunidad: skill score medio de 0,30 sobre 232 runs, muy inferior al 0,717 en preentrenamiento y fine-tuning.
- Dependencia del formato de entrada: el modelo espera un mensaje de usuario con el prompt del benchmark, una línea `INPUT:` y un JSON con los campos `prefix`, `query_x`, `reported_configuration`, `run_card_text`, `axis`, `metric`, `task_semantics` y `answer_scale`; desviarse de este formato puede degradar la salida.
- Salida en ratios: las predicciones se expresan como ratio respecto al último valor del prefijo con cuatro decimales y deben multiplicarse por ese valor para obtener las unidades de la métrica.
- Código de ejemplo no verificado: el fragmento de uso de la model card no se ha ejecutado desde el repositorio público; los números del artículo provienen del código de inferencia usado en entrenamiento.
- Fichero de entrenamiento no público: el fichero de entrenamiento de 8.727 runs (SHA-256 `d24e59ae290792cbfba90c090e29d4b63f29eaccdeb004a6454b5bfdf479ec68`) aún no está en el dataset público; solo está disponible el fichero de 918 runs de TeaReader-2B.
- Aislamiento de test con límites: los conjuntos de test aíslan linaje y familias de sweep respecto a los runs de entrenamiento, pero el apéndice del artículo describe límites en ese aislamiento.
- Licencia: los pesos del adaptador son Apache-2.0, pero los runs de entrenamiento provienen de registros públicos de sus propietarios y quedan sujetos a los términos de sus fuentes.
- Sin datos de sesgos, alucinación o cobertura lingüística: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/xinranz3/TeaReader-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- TeaReader-2B: https://huggingface.co/xinranz3/TeaReader-2B
- Artículo: https://arxiv.org/abs/2611.30141
- Código y benchmark: https://github.com/colinzhaoust/read-tea-leaves
- Dataset: https://huggingface.co/datasets/xinranz3/read-tea-leaves
