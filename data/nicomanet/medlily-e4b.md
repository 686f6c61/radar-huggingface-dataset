# nicomanet/medlily-e4b

## Resumen

MedLily E4B (nicomanet/medlily-e4b) es un modelo de lenguaje especializado en triaje clínico y exposición, derivado del modelo base google/medgemma-2-E4B-it mediante un ajuste fino con LoRA posteriormente fusionado en los pesos. Lo publica el usuario nicomanet en Hugging Face con fines de investigación, y su nombre y etiquetas (medlily, exposure-triage, clinical-triage) apuntan a un uso en entornos sanitarios para clasificar y priorizar casos clínicos o situaciones de exposición.

El modelo se distribuye en formato safetensors y también en GGUF, lo que facilita tanto la inferencia con frameworks estándar como su ejecución en entornos con cuantización. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo, y la licencia es health-ai-developer-foundations, con etiqueta explícita de "research-only".

Su relevancia radica en ser un ejemplo de adaptación de un modelo médico (la familia MedGemma) a una tarea concreta de triaje mediante LoRA fusionado, con una huella de repositorio de 29,2 GB que sugiere pesos en precisión alta. No obstante, la información pública disponible es muy limitada: no se detallan parámetros, contexto, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de google/medgemma-2-E4B-it; la etiqueta "gemma4" sugiere arquitectura Gemma) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible); otros tipos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (etiqueta "other"; uso marcado como research-only) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La información disponible indica que MedLily E4B parte de google/medgemma-2-E4B-it, un modelo de la familia MedGemma orientado a aplicaciones médicas. Sobre esa base se aplicó un ajuste fino con LoRA que posteriormente se fusionó en los pesos finales (etiqueta "lora-merged"), lo que produce un modelo único listo para inferencia sin adaptadores separados. La etiqueta "gemma4" sugiere que la arquitectura subyacente es de la familia Gemma, pero no se confirma el tipo exacto de transformer ni si emplea mecanismos como atención lineal o decodificación especulativa.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se detalla el proceso de fusión de LoRA ni hiperparámetros del ajuste. El tamaño del repositorio (29,2 GB) es compatible con pesos en precisión alta, pero no permite deducir el número de parámetros sin riesgo de error.

## Capacidades

- Generación de texto conversacional (pipeline: text-generation, conversational).
- Triaje clínico y de exposición, según las etiquetas del modelo (exposure-triage, clinical-triage).
- Especialización médica heredada del modelo base MedGemma.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Triaje inicial en atención primaria: el modelo puede clasificar síntomas o exposiciones descritas por el paciente y asignar un nivel de prioridad, aprovechando su ajuste específico en triaje clínico para ordenar casos antes de la consulta médica.
- Clasificación de exposiciones en salud pública: ante descripciones de contacto con sustancias o agentes, el modelo puede generar una evaluación preliminar de riesgo y recomendaciones de actuación, útil en protocolos de vigilancia.
- Asistente conversacional para personal sanitario: integrado en una interfaz de chat, puede responder consultas sobre protocolos de triaje y exposición, manteniendo conversaciones multi-turno (longitud de contexto no disponible).
- Generación de resúmenes clínicos estructurados: a partir de notas o transcripciones, el modelo puede producir resúmenes con secciones de antecedentes, exposición y prioridad, facilitando la revisión por parte de profesionales.
- Investigación en NLP clínico: como modelo de referencia ajustado con LoRA fusionado, sirve para estudiar el efecto del ajuste fino en tareas de triaje y comparar con el modelo base MedGemma.
- Prototipado de pipelines de decisión asistida: el modelo puede actuar como componente de clasificación en un sistema mayor que combine reglas clínicas y revisión humana, siempre en entorno de investigación.
- Evaluación de modelos médicos en entornos con recursos limitados: la disponibilidad de GGUF permite desplegarlo en hardware modesto para experimentos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se conoce el número de parámetros; el tamaño del repositorio, 29,2 GB, incluye safetensors y GGUF y no permite estimar VRAM de forma fiable).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la presencia de GGUF sugiere que puede ejecutarse con llama.cpp en hardware de consumo, pero no se confirma.
- Opciones de despliegue: llama.cpp y frameworks compatibles con GGUF; safetensors para frameworks estándar de Hugging Face (vLLM, TGI) no confirmados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedLily E4B | no disponible | no disponible | no disponible | health-ai-developer-foundations (research-only) | Gated en Hugging Face |
| google/medgemma-2-E4B-it (modelo base) | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de triaje clínico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de un modelo médico, puede heredar sesgos de los datos clínicos de entrenamiento del modelo base.
- Riesgo de alucinación: no evaluado; en dominio clínico, cualquier salida debe ser revisada por profesionales sanitarios.
- Limitaciones de contexto o idioma: no disponibles (idiomas no declarados).
- Restricciones de licencia: licencia health-ai-developer-foundations con etiqueta "research-only"; el uso comercial no está permitido sin verificar las condiciones completas de la licencia y del modelo base.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Modelo con muy baja adopción (10 descargas, 0 likes) y sin documentación técnica publicada; no apto para producción sin evaluación propia.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos.
- No se han publicado benchmarks ni evaluación clínica; no debe usarse como herramienta diagnóstica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nicomanet/medlily-e4b
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
