# Zeteng/qwen_yue_qa_finetuned_int4

## Resumen

Zeteng/qwen_yue_qa_finetuned_int4 es un ajuste fino del modelo Qwen3-8B orientado a preguntas y respuestas en cantonés (yue), desarrollado por el usuario Zeteng. El modelo parte de la base Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parámetros con capacidades de razonamiento, y se especializa en conocimiento sobre Hong Kong y generación en registro de cantonés escrito. La relevancia principal reside en que el cantonés es un idioma con escasa representación en los grandes modelos de propósito general, y este ajuste busca cubrir ese hueco con datos específicos del dominio.

El modelo se distribuye con pesos en formato safetensors y cuantización int4 (w8a8), e incluye adaptadores LoRA entrenados sobre infraestructura Ascend NPU, según indican las etiquetas del repositorio. El tamaño del repositorio es de 53,7 GB, aunque el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni los requisitos de VRAM. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargarlo.

La licencia es CC BY-NC-ND 4.0, lo que restringe el uso a fines no comerciales y prohíbe la distribución de obras derivadas. Los idiomas declarados son yue (cantonés) y zh (chino). El modelo declara resultados propios en HKMMLU, HKDSE y tareas de traducción y pureza de registro, todos ellos no verificados por un tercero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B); ajuste fino con LoRA |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B); recuento del repo sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (w8a8, segun etiquetas del repo) |
| Idiomas soportados | yue (cantonés), zh (chino) |
| Licencia | CC BY-NC-ND 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-8B, un transformer denso de 8.000 millones de parámetros desarrollado por el equipo Qwen de Alibaba (referencia arXiv:2505.09388). Sobre esa base se aplica un ajuste fino supervisado con adaptadores LoRA, entrenado según las etiquetas del repositorio en hardware Ascend NPU. El conjunto de datos empleado es Zeteng/cantonese-llm-data, orientado a preguntas y respuestas y a la generación en cantonés.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del ajuste LoRA y la cuantización int4 w8a8. La model card no detalla el proceso de fusión de los adaptadores ni los hiperparámetros del entrenamiento.

## Capacidades

- Generación de texto conversacional en cantonés escrito y en chino.
- Respuesta a preguntas de conocimiento general y específico sobre Hong Kong (HKMMLU, HKDSE).
- Traducción de mandarín a cantonés (subtarea de traducción de HKMMLU).
- Mantenimiento del registro de cantonés escrito (pureza de registro evaluada con 117 prompts).
- Razonamiento y generación de código heredados del modelo base Qwen3-8B, aunque no se documenta su rendimiento tras el ajuste.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este ajuste.
- Modo thinking (etiquetas think): no documentado para este ajuste.
- Visión o audio: no disponible.

## Casos de uso

- Atención al cliente en cantonés para el mercado de Hong Kong: el modelo puede gestionar conversaciones multi-turno en registro escrito de cantonés, un idioma poco cubierto por los modelos generalistas, lo que reduce la necesidad de traducción intermedia.
- Asistencia educativa para preparación de exámenes HKDSE: el modelo declara un 60 % de acierto en HKDSE, por lo que puede emplearse como apoyo en la resolución de preguntas tipo test y explicación de conceptos del currículo de Hong Kong.
- Traducción mandarín-cantonés en flujos editoriales: con un chrF de 51,57 en la tarea de traducción, puede integrarse como primer paso en pipelines de localización de contenido para audiencias de habla cantonesa.
- Generación de contenido en cantonés escrito para medios digitales: útil para redactar publicaciones y respuestas en registro escrito correcto, evaluado con un 89,75 % de pureza en el conjunto de 117 prompts.
- Preguntas y respuestas sobre conocimiento local de Hong Kong: el 60,19 % de acierto en las 26.368 preguntas de HKMMLU lo sitúa como base para asistentes de consulta sobre legislación, historia o cultura local, siempre con verificación humana.
- Prototipado de asistentes conversacionales en investigación lingüística: investigadores del cantonés pueden usar el modelo para generar corpus sintéticos o estudiar el registro escrito, dado el carácter no comercial de la licencia.
- Evaluación comparativa de ajustes en idiomas de bajos recursos: sirve como referencia para medir el impacto de un ajuste LoRA int4 sobre una base Qwen3-8B en tareas de conocimiento regional.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Knowledge QA (opción múltiple) | HKMMLU (test, 26.368 preguntas, protocolo oficial) | Accuracy | 0,6019 |
| Knowledge QA (opción múltiple) | HKDSE (test) | Accuracy | 0,6000 |
| Traducción (mandarín a cantonés) | HKMMLU translation subtask (test) | chrF | 51,57 (puesto 1 de 4) |
| Registro de cantonés escrito | Cantonese purity prompt set (117 prompts) | Accuracy | 0,8975 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 53,7 GB, pero el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- GPU recomendadas: no disponible en la información proporcionada. El entrenamiento se realizó en Ascend NPU, según las etiquetas del repositorio.
- Compatibilidad con GPU de consumo: no determinada; depende del formato final de los pesos y de la cuantización efectiva.
- Opciones de despliegue: la librería declarada es transformers; las etiquetas incluyen text-generation-inference y endpoints_compatible, lo que sugiere compatibilidad con TGI y endpoints de inferencia. No se documenta soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Zeteng/qwen_yue_qa_finetuned_int4 | 8.000 M (base) | No disponible | yue, zh | CC BY-NC-ND 4.0 | QA y cantonés escrito |
| Qwen/Qwen3-8B (base) | 8.000 M | No disponible | Multilingüe (incluye zh) | Apache 2.0 (según el modelo base) | Propósito general |
| Alternativas específicas para cantonés | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia CC BY-NC-ND 4.0: prohíbe el uso comercial y la distribución de obras derivadas; cualquier despliegue en producción con fines lucrativos queda fuera de los términos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede complicar la automatización de pipelines.
- Resultados de benchmarks declarados por el autor y no verificados por terceros; deben tomarse con cautela.
- Riesgo de alucinación inherente a los modelos de 8.000 millones de parámetros, especialmente en preguntas de conocimiento local específico.
- Cobertura lingüística limitada a yue y zh; no se garantiza un comportamiento adecuado en otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar escenarios de contexto largo con garantías.
- El ajuste se centra en QA y registro escrito; no se documentan capacidades de tool calling, agentes o modo thinking tras el ajuste.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para dimensionar infraestructura.
- No se documentan sesgos específicos del dataset de entrenamiento ni procesos de mitigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zeteng/qwen_yue_qa_finetuned_int4
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Paper de Qwen3: https://arxiv.org/abs/2505.09388
- Dataset de entrenamiento: https://huggingface.co/datasets/Zeteng/cantonese-llm-data
