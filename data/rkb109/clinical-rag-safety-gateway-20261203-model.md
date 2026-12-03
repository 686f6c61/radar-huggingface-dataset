# RKB109/clinical-rag-safety-gateway-20261203-model

## Resumen

El modelo clinical-rag-safety-gateway-20261203-model es un prototipo de baseline desarrollado por el usuario RKB109, orientado a demostrar una arquitectura de "pasarela de seguridad" (safety gateway) para sistemas de generación aumentada por recuperación (RAG) en el ámbito clínico. No es un modelo de lenguaje neuronal al uso: combina pesos de tokens por etiqueta con recuperación de evidencia ponderada por IDF (frecuencia inversa de documento), lo que lo convierte en un artefacto determinista y transparente más que en un LLM generativo.

Su relevancia radica en el enfoque: el autor plantea que los asistentes clínicos necesitan recuperación, atribución de fuentes y abstención explícita antes de que una respuesta llegue a los equipos asistenciales. El modelo se presenta como una demostración reproducible de esa arquitectura, no como un sistema listo para producción.

El repositorio declara cobertura para tareas de question-answering, sentence-similarity, text-classification y summarization, y se distribuye bajo licencia MIT. El modelo fue creado el 3 de diciembre de 2026 y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un transformer neuronal; combina pesos de tokens por etiqueta con recuperación de evidencia ponderada por IDF |
| Parámetros totales | No disponible (el formato es un JSON de modelo, no pesos neuronales) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (no se distribuyen pesos en formatos cuantizables) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | JSON propio del proyecto (el repositorio GitHub incluye el formato exacto); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo de mezcla de expertos. Según la model card, el sistema asigna pesos a tokens por etiqueta y recupera evidencia ponderando términos mediante IDF. Se trata, por tanto, de un clasificador/recuperador ligero construido sobre representaciones léxicas, no de una red neuronal profunda. El propio autor lo describe como "small, transparent prototype model" y subraya que no invoca ningún LLM alojado.

El entrenamiento se realizó sobre datos sintéticos generados para la demostración, con un conjunto de evaluación de solo 4 ejemplos retenidos. La model card reporta una accuracy de 1 sobre esos 4 ejemplos, un dato que carece de significación estadística por el tamaño muestral. Las métricas que el autor declara como objetivo son retrieval_accuracy, abstention_coverage y citation_coverage, aunque no se aportan valores para las dos últimas. No se documenta uso de RLHF, DPO ni ningún proceso de alineación.

## Capacidades

- Question-answering sobre evidencia recuperada, con énfasis en la atribución de fuentes.
- Recuperación de evidencia ponderada por IDF como paso previo a la respuesta.
- Abstención explícita: el diseño contempla no responder cuando la evidencia es insuficiente.
- Clasificación de texto por etiquetas mediante pesos de tokens.
- Similitud entre frases (sentence-similarity) a nivel léxico.
- Sumarización como tarea declarada en la cobertura de Hugging Face.
- No dispone de tool calling, function calling ni soporte de agentes multi-paso.
- No dispone de modo de razonamiento extendido, visión ni audio.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Prototipado de arquitecturas RAG clínicas: sirve como esqueleto reproducible para diseñar el flujo de recuperación, atribución y abstención antes de sustituir el baseline por un LLM real.
- Ejemplos de CI y evaluación: al ser determinista y ligero, puede integrarse en pipelines de integración continua para verificar que las respuestas incluyen citas y que el sistema se abstiene cuando no hay evidencia.
- Comparación local de baselines: permite establecer una referencia mínima frente a la que medir mejoras de sistemas neuronales en tareas de recuperación y atribución.
- Experimentación educativa: útil en cursos y talleres para ilustrar cómo se construye una pasarela de seguridad sin depender de infraestructura de GPU.
- Validación de formatos de citación: el modelo puede emplearse para probar esquemas de atribución de fuentes en respuestas clínicas antes de escalar a producción.
- Pruebas de cobertura de abstención: permite ejercitar casos en los que el sistema debe negarse a responder por falta de evidencia, un requisito habitual en entornos sanitarios.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto de evaluación |
|---|---|---|
| Accuracy | 1 | 4 ejemplos sintéticos retenidos |
| retrieval_accuracy | No disponible | No disponible |
| abstention_coverage | No disponible | No disponible |
| citation_coverage | No disponible | No disponible |

El único dato numérico publicado es una accuracy de 1 sobre 4 ejemplos, resultado no extrapolable. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un JSON de pesos léxicos y no requiere GPU.
- GPU recomendadas: ninguna; la inferencia puede ejecutarse en CPU.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y entornos sin acelerador.
- Opciones de despliegue: el repositorio GitHub del autor incluye el código de entrenamiento y evaluación; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles, aunque por la naturaleza léxica del sistema se espera un coste muy bajo en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clinical-rag-safety-gateway-20261203-model | Baseline léxico con recuperación IDF | No disponible | No disponible | MIT | Hugging Face |
| Modelos RAG clínicos basados en LLM (p. ej. variantes de Llama o Mistral ajustadas) | Transformer generativo | 7B-70B típicamente | 4K-128K típicamente | Variables | Hugging Face |
| Sistemas de recuperación clásicos (BM25, TF-IDF) | Recuperación léxica | No aplica | No aplica | Variable | Bibliotecas estándar |

La comparación directa con LLM clínicos no es significativa: este artefacto no genera texto libre ni razona, sino que demuestra un patrón arquitectónico. Frente a BM25 o TF-IDF puros, añade pesos por etiqueta y una capa de abstención declarada. No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos y un conjunto de evaluación de 4 ejemplos; los resultados no son representativos.
- No debe emplearse para diagnóstico, tratamiento ni consejo médico de emergencia, según advierte el propio autor.
- No debe usarse para decisiones con consecuencias sin datos representativos, revisión experta y evaluación de grado producción.
- Riesgo de alucinación no evaluado; el sistema no es generativo, pero la recuperación léxica puede devolver evidencia irrelevante.
- Idiomas soportados no documentados; se desconoce su comportamiento fuera del inglés probable de los datos sintéticos.
- Sin soporte de tool calling ni agentes, lo que limita su integración en flujos complejos.
- Licencia MIT: permite uso comercial, pero el autor desaconseja explícitamente el uso clínico real.
- Cero descargas y cero interacciones: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RKB109/clinical-rag-safety-gateway-20261203-model
- Dataset asociado: https://huggingface.co/datasets/RKB109/clinical-rag-safety-gateway-20261203-dataset
- Repositorio GitHub con train.py, split del dataset, código de evaluación y formato JSON: no disponible en la información proporcionada (la model card lo menciona sin enlace explícito).
