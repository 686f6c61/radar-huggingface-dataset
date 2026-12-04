# Pratham804/Pratham-LFM2.5-350M-V36-Polisher

## Resumen

Pratham-LFM2.5-350M-V36-Polisher es un ajuste fino experimental del modelo base LiquidAI/LFM2.5-350M, publicado por el usuario Pratham804 en Hugging Face. Su proposito declarado es la puntuacion y el pulido de texto dictado (dictation polisher), es decir, recibir transcripciones de voz y devolver texto con puntuacion, mayusculas y formato corregidos. El checkpoint incorpora un system prompt de seis reglas como parte del propio modelo, segun indica su model card.

El modelo tiene 354.483.968 parametros (aproximadamente 350M) y un tamano de repositorio de 0,3 GB, con pesos en safetensors y GGUF. Deriva del modelo LFM2.5 de LiquidAI, una familia de modelos compactos orientada a despliegue en dispositivos con recursos limitados. La licencia es "other", heredada del modelo base, y no se declaran idiomas soportados de forma explicita.

La relevancia de esta ficha es fundamentalmente documental: el propio autor marca el checkpoint como experimental y desaconseja su uso en produccion. Segun la model card, obtuvo 61/240 en un benchmark interno de dictado de 240 items, frente a 120/240 de la version V34 que el autor distribuye en su aplicacion OWhisper. Se conserva publico como registro del experimento, no como artefacto listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de LiquidAI/LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base LFM2.5-350M en la informacion proporcionada; la model card del ajuste no describe capas, atencion ni tipo de transformer. Lo que si se documenta es el procedimiento de ajuste: el checkpoint se entreno sobre 2.677 filas durante 2 epocas. El propio autor senala que esta configuracion provoca sobreajuste y degrada la capacidad linguistica general del modelo, lo que explica las regresiones observadas.

Como innovacion tecnica destacable, el checkpoint incorpora como parte del modelo el system prompt de seis reglas de pulido de dictado usado en la aplicacion OWhisper (denominado LFM_V34_PROMPT). No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El autor propone como siguiente iteracion ampliar la diversidad de datos a unas 17.000 filas procedentes de varios generadores independientes, entrenar una sola epoca con una tasa de aprendizaje mas baja y seleccionar el checkpoint sobre un conjunto de validacion generado por un generador distinto.

## Capacidades

- Pulido de texto dictado: aplicacion de puntuacion, mayusculas y formato sobre transcripciones, segun el proposito declarado del checkpoint.
- Generacion de texto conversacional: la etiqueta "conversational" aparece en los metadatos del repositorio.
- Compatibilidad con endpoints de inferencia: la etiqueta "endpoints_compatible" indica que puede servirse mediante la infraestructura de Hugging Face.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles. El modelo procesa texto; la entrada de audio corresponde al pipeline externo de OWhisper, no al modelo.

## Casos de uso

- Registro de experimentos de ajuste fino: el checkpoint sirve como referencia documental de una configuracion de entrenamiento fallida (2.677 filas, 2 epocas) y de sus sintomas de sobreajuste, util para quien disene futuros ajustes sobre LFM2.5-350M.
- Evaluacion de tecnicas de pulido de dictado en laboratorio: permite reproducir el benchmark interno de 240 items y comparar la puntuacion de 61/240 frente a otras versiones, siempre en entorno controlado.
- Estudio de regresiones por sobreajuste: las fallas documentadas (invencion de palabras, fusion de tokens, rotura de mayusculas, cambios de hechos) son un caso concreto para investigar como el ajuste con pocos datos degrada capacidades del modelo base.
- Pruebas de integracion de endpoints: al ser compatible con endpoints, puede usarse para validar pipelines de despliegue de modelos de 350M con pesos safetensors y GGUF antes de sustituirlos por un checkpoint estable.
- Comparacion de formatos de pesos: la presencia de safetensors y GGUF permite probar rutas de inferencia en frameworks distintos con un modelo de 0,3 GB, sin coste relevante de almacenamiento.
- Docencia y demostraciones sobre limites de los modelos pequenos: ilustra de forma tangible por que un modelo de 350M ajustado con pocos datos no es apto para produccion, con metricas concretas y fallos reproducibles.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| Benchmark interno de dictado (240 items, 24 niveles de 10 items) | 61/240 | Version V34 del mismo autor: 120/240 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento es el benchmark interno de dictado descrito en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 354M parametros, en fp16 el peso ronda los 0,7 GB y en cuantizacion de 4 bits aproximadamente 0,2 GB, mas overhead de contexto y runtime; son estimaciones de orden de magnitud, no datos publicados.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna deberia poder alojarlo.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 0,3 GB del repositorio, aunque no hay confirmacion oficial.
- Opciones de despliegue: el repositorio incluye pesos GGUF, lo que habilita llama.cpp y derivados como Ollama; la etiqueta endpoints_compatible sugiere despliegue via Hugging Face. vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark de dictado | Licencia | Estado |
|---|---|---|---|---|---|
| Pratham-LFM2.5-350M-V36-Polisher | 354.483.968 | no disponible | 61/240 | other | Experimental, no apto para produccion |
| Pratham V34 (mismo autor, en OWhisper) | no disponible | no disponible | 120/240 | no disponible | En uso en la aplicacion OWhisper |
| LiquidAI/LFM2.5-350M (modelo base) | ~350M | no disponible | no evaluado en la model card | no disponible | Modelo base publicado |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoria (pulido de dictado o modelos de ~350M) en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente: "EXPERIMENTAL — do not use in production". No debe desplegarse en entornos productivos.
- Sobreajuste documentado: entrenado con 2.677 filas durante 2 epocas, lo que degrada la capacidad linguistica general.
- Invencion de palabras: ejemplo citado en la model card, "invoice" se transforma en "invisoction".
- Fusion de tokens: ejemplo "that the" se convierte en "thatthe".
- Rotura de mayusculas: ejemplo "it's" se convierte en "it'S".
- Emision de puntuacion no latina, segun la model card.
- Alteracion de hechos: ejemplo "Thursday" cambia a "Friday".
- Rendimiento muy inferior a la version V34 en el benchmark interno (61/240 frente a 120/240).
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso, incluido el no comercial; no se detallan restricciones en la informacion disponible.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion elevado por el sobreajuste descrito, especialmente en la modificacion de contenido factual del texto de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pratham804/Pratham-LFM2.5-350M-V36-Polisher
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
