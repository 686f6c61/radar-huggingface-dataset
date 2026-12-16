# sciedoc/neurojenml-inference

## Resumen

neurojenml-inference es un modelo multimodal de generacion de texto e imagen a texto derivado de google/medgemma-4b-it, un modelo medico de Google basado en la arquitectura Gemma 3 de aproximadamente 4.300 millones de parametros. Lo publica el usuario sciedoc en Hugging Face como un "merged model": el modelo base con un adaptador LoRA propio (sciedoc/neurojenml) fusionado en los pesos para su uso directo en inferencia.

El modelo esta orientado a dominios neurologicos y de enfermedad de Alzheimer, segun las etiquetas del repositorio ("alzheimers", "systemic-ad", "medgemma"). El adaptador se entreno con 2.553 ejemplos y una perdida de entrenamiento de 0,1391, lo que sugiere un ajuste fino supervisado sobre conversaciones o casos clinicos del dominio.

Es relevante porque ilustra el patron habitual de especializacion de un modelo medico abierto mediante LoRA y su fusion posterior para despliegue con transformers, text-generation-inference u Ollama. No obstante, el repositorio tiene muy poca traccion (54 descargas, 0 likes), no declara licencia ni idiomas, y la informacion tecnica publicada es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3, segun el tag gemma3), derivado de google/medgemma-4b-it |
| Parametros totales | 4.300.079.472 (~4,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor menciona conversion local a GGUF para Ollama) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Pipeline | text-generation (tags: image-text-to-text) |
| Modelo base | google/medgemma-4b-it |
| Adaptador fusionado | sciedoc/neurojenml |
| Datos de entrenamiento del adaptador | 2.553 ejemplos, train loss 0,1391 |
| Tamano del repositorio | 86,0 GB |
| Descargas / likes | 54 / 0 |
| Fecha de creacion / actualizacion | 2026-06-30 / 2026-12-15 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/medgemma-4b-it, que a su vez se basa en Gemma 3 (etiqueta "gemma3" en el repositorio) y esta disenado para tareas medico-multimodales de imagen y texto. Los metadatos del Hub confirman un total de 4.300.079.472 parametros. No se dispone de informacion detallada sobre la composicion del dataset original de MedGemma ni sobre el proceso de alineacion del modelo base.

Sobre esa base, sciedoc entreno un adaptador LoRA (sciedoc/neurojenml) con 2.553 ejemplos y una perdida final de entrenamiento de 0,1391, y lo fusiono en los pesos del modelo base para producir este repositorio de inferencia. No se documentan hiperparametros, regimen de entrenamiento, composicion del dataset del adaptador, ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional mas alla de la fusion de LoRA.

## Capacidades

- Generacion de texto conversacional en el dominio medico, con enfasis declarado en Alzheimer y "systemic-ad" (etiquetas del autor).
- Procesamiento de imagen y texto (image-text-to-text), heredado de MedGemma 4B IT.
- Razonamiento clinico general y respuesta a preguntas medicas, en la medida en que lo soporte el modelo base.
- Capacidad multimodal: entrada de imagenes medicas junto con texto (segun el tag image-text-to-text).
- Compatibilidad con text-generation-inference y endpoints compatibles (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling, modo thinking ni agentes multi-paso.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional de apoyo en consulta neurologica: el modelo puede mantener dialogos multi-turno con pacientes o profesionales sobre sintomas y antecedentes de deterioro cognitivo, gracias a su naturaleza instructiva heredada de MedGemma 4B IT.
- Analisis asistido de imagenes medicas: al soportar entrada imagen-texto, puede utilizarse para describir o resumir hallazgos en imagenes aportadas por el usuario, siempre con supervision profesional.
- Educacion y formacion clinica: generacion de explicaciones y material divulgativo sobre enfermedad de Alzheimer y demencias para estudiantes o cuidadores.
- Triage y documentacion clinica: resumen de notas de caso y extraccion de informacion relevante en historiales, integrado en flujos de trabajo con transformers.
- Despliegue local en entornos con requisitos de privacidad: al poder convertirse a GGUF y ejecutarse con Ollama, permite inferencia on-premise sin enviar datos clinicos a la nube.
- Investigacion en NLP clinico: punto de partida para experimentos de ajuste fino adicional o evaluacion de modelos medicos abiertos en tareas de neurologia.
- Prototipado rapido via HF Router o text-generation-inference: el autor indica que el modelo fusionado puede servirse directamente, lo que facilita demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida de entrenamiento del adaptador (0,1391 sobre 2.553 ejemplos), que no es comparable con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8,6 GB solo para pesos, mas memoria para el codificador de vision, KV cache y overhead, en torno a 10-12 GB en total.
- En cuantizacion de 8 bits: aproximadamente 4,3 GB de pesos; en 4 bits: aproximadamente 2,2 GB.
- GPU recomendadas para fp16: A100, H100, L40S o RTX 4090 (24 GB) con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB en fp16 con contexto moderado, y en tarjetas de 8 GB o inferiores mediante cuantizacion GGUF de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference), endpoints compatibles con HF Router, y Ollama tras conversion local a GGUF (el autor menciona un Modelfile.ollama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sciedoc/neurojenml-inference | ~4,3B | no disponible | Neurologia / Alzheimer (ajuste LoRA sobre MedGemma) | no disponible | Hugging Face (54 descargas) |
| google/medgemma-4b-it | ~4B | no disponible en esta ficha | Medico multimodal general | no disponible en esta ficha | Hugging Face (modelo base oficial) |
| google/gemma-3-4b-it | ~4B | no disponible en esta ficha | Generalista multimodal | no disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos citados en los metadatos; no se dispone de datos de benchmarks ni de contexto para establecer diferencias cuantitativas de rendimiento entre ellos.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en el repositorio, lo que impide confirmar si el uso comercial esta permitido. Debe verificarse antes de cualquier despliegue en produccion.
- Idiomas no declarados: se desconoce el soporte multilingue real; probablemente herede el del modelo base, pero no esta documentado.
- Riesgo de alucinacion: es un modelo medico de 4B ajustado con un dataset pequeno (2.553 ejemplos); puede generar afirmaciones clinicas incorrectas. No debe usarse como sustituto de diagnostico profesional.
- Sesgos conocidos: no documentados por el autor; los sesgos del modelo base MedGemma no se detallan en esta ficha.
- Traccion minima: 54 descargas y 0 likes; no hay evidencia de validacion por la comunidad ni evaluaciones independientes.
- Longitud de contexto no disponible: se desconoce la ventana efectiva tras la fusion del adaptador.
- Repositorio de 86 GB: el tamano del repo sugiere la presencia de multiples artefactos o checkpoints; conviene revisar los archivos antes de descargar.
- El adaptador se entreno con una perdida muy baja (0,1391) sobre un dataset pequeno, lo que puede indicar sobreajuste al dominio especifico y degradacion en tareas fuera de el.
- Uso clinico: cualquier aplicacion en entornos sanitarios requiere validacion regulatoria y supervision humana; el modelo no declara cumplimiento de normativas medicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sciedoc/neurojenml-inference
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Adaptador LoRA: https://huggingface.co/sciedoc/neurojenml
