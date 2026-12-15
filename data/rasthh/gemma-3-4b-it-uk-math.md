# rasthh/gemma-3-4b-it-uk-math

## Resumen

`rasthh/gemma-3-4b-it-uk-math` es un ajuste fino (fine-tuning) mediante LoRA SFT del modelo base `google/gemma-3-4b-it` de Google DeepMind, publicado por el usuario `rasthh` en Hugging Face. El modelo está especializado en la resolución de problemas de matemáticas escolares en ucraniano (etiqueta de idioma `uk`), un dominio muy concreto desarrollado para la competición "ukrainian school math with SLMs". El pipeline declarado en el Hub es `question-answering`.

El ajuste se realizó sobre un conjunto de datos sintético de 2.136 soluciones paso a paso que cubren los 1.069 problemas de la partición de entrenamiento de la competición (el 70 % de cada una de las 29 habilidades, divididas por habilidad con semilla 42), dejando 457 muestras en validación. Las soluciones fueron generadas por el modelo profesor `Institute/MamayLM-Gemma-3-12B-IT-v2.0`, lo que convierte este modelo en un ejemplo de destilación de conocimiento mediante SFT con LoRA.

Su relevancia es limitada pero ilustrativa: demuestra cómo un modelo de 4.300 millones de parámetros puede especializarse con muy pocos datos (2.136 ejemplos) y alcanzar una precisión de validación declarada de 0,986 en una tarea acotada de razonamiento matemático en ucraniano, manteniendo el formato de pesos safetensors y la arquitectura Gemma 3 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, modelo base `google/gemma-3-4b-it`) |
| Parametros totales | 4.300.079.472 (4,3 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha (heredada del modelo base; no especificada por el autor) |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16; cuantizaciones GGUF/INT8 no publicadas por el autor) |
| Idiomas soportados | ucraniano (`uk`) declarado en la model card; resto no disponible |
| Licencia | no disponible en los metadatos del Hub |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,6 GB |
| Pipeline declarado | question-answering |
| Modelo base | `google/gemma-3-4b-it` |
| Metodo de ajuste | LoRA SFT (r = 16, alpha = 32, dropout 0,05) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 3 de Google en su variante instruct de 4,3 mil millones de parámetros. El autor no documenta cambios estructurales sobre el modelo base: se trata de un ajuste LoRA con rango 16, alpha 32 y dropout 0,05, entrenado durante 2 épocas con tasa de aprendizaje 1e-4, esquema coseno y un 5 % de warmup, batch efectivo de 16 mediante acumulación de gradientes, longitud máxima de 1.024 tokens, precisión bf16 y gradient checkpointing. La pérdida se calcula únicamente sobre los tokens de la solución, no sobre el enunciado del problema, lo que es una decisión habitual para enfocar el ajuste en la generación de la respuesta.

Los datos de entrenamiento son sintéticos: 2.136 soluciones paso a paso generadas por el modelo profesor `Institute/MamayLM-Gemma-3-12B-IT-v2.0` que cubren los 1.069 problemas de la partición de entrenamiento de la competición, repartidos por habilidad (29 habilidades, 70 % de cada una, semilla 42). Se reservaron 457 muestras para validación. El autor reporta una precisión de validación de 0,986 con el mejor esquema de prompting del modelo base. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto en ucraniano orientada a la resolución de problemas de matemáticas escolares.
- Razonamiento matemático paso a paso (el entrenamiento se realizó explícitamente sobre soluciones paso a paso).
- Respuesta a preguntas (pipeline `question-answering` declarado en el Hub).
- Capacidades heredadas del modelo base Gemma 3-4b-it (instrucciones generales, código, etc.), aunque no evaluadas ni documentadas por el autor para este ajuste.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: solo se declara ucraniano; el resto no disponible.
- Capacidades especiales (modo pensamiento, visión, audio): no documentadas en la información disponible.

## Casos de uso

- Resolución de problemas matemáticos escolares en ucraniano: el modelo está entrenado específicamente con soluciones paso a paso de 29 habilidades del currículo escolar ucraniano, por lo que es adecuado para generar explicaciones detalladas de ejercicios de primaria y secundaria en ese idioma.
- Corrección y tutoría automatizada: puede usarse como componente de un sistema de ayuda al estudiante que recibe un enunciado y devuelve una solución razonada, aprovechando la precisión de validación declarada (0,986) en el dominio de la competición.
- Evaluación comparativa de SLMs en tareas educativas: sirve como referencia de cómo un modelo de 4,3 B ajustado con LoRA y datos sintéticos de un profesor de 12 B compite en una tarea acotada.
- Generación de datos sintéticos adicionales: el modelo puede emplearse para producir nuevas soluciones paso a paso que alimenten pipelines de entrenamiento o validación en el mismo dominio matemático ucraniano.
- Integración en pipelines de question-answering: al declararse con pipeline `question-answering`, puede conectarse a APIs de respuesta a preguntas sobre enunciados matemáticos en formato texto.
- Investigación sobre destilación con LoRA: el repositorio documenta hiperparámetros concretos (r = 16, alpha = 32, 2 épocas, lr 1e-4, pérdida solo en tokens de solución) que sirven como receta reproducible para fine-tuning de bajo coste en dominios estrechos.
- Prototipado educativo en local: con 4,3 B de parámetros y pesos safetensors, es viable desplegarlo en una GPU de consumo para experimentos de tutoría matemática en ucraniano.

## Benchmarks y rendimiento

El autor solo reporta una métrica: precisión de validación de 0,986 sobre las 457 muestras retenidas, obtenida con el mejor esquema de prompting del modelo base. No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval, etc.) en la información disponible.

| Metrica | Valor | Conjunto |
|---|---|---|
| Precisión de validación | 0,986 | 457 muestras retenidas (split por habilidad, semilla 42) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,3 B de parámetros en bf16 (aproximadamente 8,6 GB de pesos, coincidente con el tamaño del repositorio), se necesitan del orden de 9-10 GB de VRAM para cargar los pesos en bf16, más overhead de activaciones y KV cache. En cuantización de 8 bits o 4 bits (no publicada por el autor) el requisito bajaría aproximadamente a 5 GB y 3 GB respectivamente.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo con 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) en bf16, y en GPUs de 8 GB con cuantización. Para despliegue en producción se usarían A100, H100 o L40S.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB o superiores en bf16; en GPUs de 8 GB requeriría cuantización no publicada.
- Opciones de despliegue: no documentadas por el autor. Al ser safetensors de arquitectura Gemma 3, sería compatible con frameworks que soporten Gemma 3 (vLLM, TGI, transformers), aunque no hay confirmación en la ficha. No se publican pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rasthh/gemma-3-4b-it-uk-math` | 4,3 B | no disponible | 0,986 de precisión de validación en la tarea de la competición | no disponible | Hugging Face (40 descargas, 0 likes) |
| `google/gemma-3-4b-it` (modelo base) | 4,3 B | no disponible en esta ficha | no evaluado en la tarea específica | licencia Gemma (no confirmada en esta ficha) | Hugging Face, ampliamente disponible |
| `Institute/MamayLM-Gemma-3-12B-IT-v2.0` (profesor) | 12 B (aprox.) | no disponible en esta ficha | no disponible en esta ficha | no disponible | Hugging Face |

La comparativa se limita a estos tres modelos porque son los únicos referenciados en la información disponible. No se dispone de datos de benchmarks comparables entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al entrenarse solo con datos sintéticos generados por un modelo profesor, puede heredar los sesgos y errores de ese profesor.
- Riesgo de alucinación: no evaluado de forma independiente. La precisión de validación de 0,986 se refiere a un conjunto de 457 muestras del mismo dominio y distribución que el entrenamiento, por lo que no garantiza generalización fuera de la competición.
- Limitaciones de contexto o idioma: el modelo está especializado en ucraniano y matemáticas escolares; su comportamiento en otros idiomas o dominios no está documentado. La longitud de contexto no se especifica en la ficha.
- Restricciones de licencia: la licencia no está disponible en los metadatos del Hub, lo que impide confirmar si se permite uso comercial. Además, al derivar del modelo base `google/gemma-3-4b-it`, estaría sujeto a las condiciones de la licencia Gemma de Google, no verificadas en esta ficha.
- Caveats para producción: el modelo tiene 40 descargas y 0 likes, sin validación externa; el pipeline declarado es `question-answering` pero no se documenta formato de entrada/salida; no se publican cuantizaciones GGUF ni artefactos de despliegue; la fecha de creación y actualización en los metadatos (diciembre de 2026) debe tratarse con cautela.
- El ajuste se realizó con LoRA sobre el modelo base; no se especifica si los pesos publicados son el adaptador LoRA fusionado o el modelo completo.

## Enlaces

- Hugging Face: https://huggingface.co/rasthh/gemma-3-4b-it-uk-math
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Institute/MamayLM-Gemma-3-12B-IT-v2.0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
