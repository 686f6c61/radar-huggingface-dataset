# pucpr-br/Clinical-BR-Gemma-4-E4B

## Resumen

Clinical-BR-Gemma-4-E4B es un ajuste fino (continued pretraining con LoRA) del modelo multimodal google/gemma-4-E4B, desarrollado por el grupo pucpr-br (Pontificia Universidade Catolica do Parana, Brasil). El modelo esta especializado en dominio clinico y medico, con enfasis en portugues de Brasil, y mantiene la capacidad image-text-to-text heredada del modelo base, lo que permite procesar imagenes medicas junto con texto clinico.

El modelo se distribuye en formato safetensors para la libreria transformers, con licencia Apache 2.0 y acceso restringido (gated) en Hugging Face, lo que exige aceptar las condiciones de uso antes de la descarga. Por su enfoque (adaptacion de un modelo base grande mediante LoRA sobre corpus clinico en portugues), resulta relevante para equipos que necesitan un asistente medico en portugues sin entrenar desde cero.

No obstante, la informacion publica disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, y no se han publicado detalles sobre el corpus de entrenamiento, hiperparametros, benchmarks ni evaluaciones clinicas. Cualquier uso en produccion sanitaria requeriria validacion adicional independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en google/gemma-4-E4B (transformers, multimodal image-text-to-text); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; no se mencionan GGUF ni cuantizaciones) |
| Idiomas soportados | Portugues (pt), con enfasis en portugues de Brasil |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B, un modelo multimodal de la familia Gemma 4 que acepta entradas de imagen y texto (pipeline image-text-to-text). Sobre esa base se ha realizado un continued pretraining mediante LoRA (adaptadores de bajo rango), segun indican las etiquetas del repositorio. No se especifica si los adaptadores LoRA se han fusionado con los pesos base o si se distribuyen por separado; el tamano del repositorio (15.9 GB) sugiere pesos en precision alta, pero no permite deducir el numero de parametros.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del corpus clinico utilizado, si hubo fases de ajuste supervisado o RLHF/DPO, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Tampoco se documenta el proceso de curacion de datos medicos ni si se aplicaron controles de calidad o revision por profesionales sanitarios.

## Capacidades

- Generacion de texto en portugues de Brasil con orientacion clinica y medica.
- Procesamiento multimodal image-text-to-text heredado del modelo base: puede recibir imagenes junto con texto (por ejemplo, imagenes medicas acompanadas de una consulta clinica), aunque no se documenta el rendimiento en tareas radiologicas o de diagnostico por imagen.
- Razonamiento y respuesta a preguntas de dominio medico en portugues.
- Capacidad multilingue limitada al portugues segun la etiqueta de idiomas del repositorio; no se garantiza un rendimiento equivalente en otros idiomas.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Modo de razonamiento explicito (etiquetas think): no disponible (no documentado).
- Capacidades de audio: no disponibles.

## Casos de uso

- Resumen de notas clinicas en portugues: el modelo puede condensar historiales, evoluciones y altas hospitalarias redactadas en portugues de Brasil, aprovechando el continued pretraining sobre corpus clinico para mantener terminologia medica correcta.
- Apoyo a la codificacion clinica: asistencia en la asignacion de codigos CID/TUSS a partir de descripciones textuales de episodios asistenciales, como borrador previo a revision humana.
- Extraccion estructurada de informacion de informes: conversion de informes medicos en texto libre a campos estructurados (diagnostico, tratamiento, dosis) para su integracion en sistemas de historia clinica electronica.
- Triaje conversacional en portugues: primer nivel de orientacion al paciente en portales de salud, con derivacion a profesional cuando el caso lo requiera, gracias a su especializacion en vocabulario clinico brasileno.
- Analisis conjunto de imagen y texto clinico: descripcion asistida de imagenes medicas acompanadas de contexto textual (por ejemplo, informes de imagen con anotaciones), siempre como apoyo y no como diagnostico autonomo.
- Generacion de material divulgativo sanitario: redaccion de folletos y respuestas frecuentes para pacientes en portugues de Brasil con lenguaje adaptado, partiendo de documentacion clinica interna.
- Investigacion en NLP clinico en portugues: uso como modelo base para experimentos de extraccion de entidades medicas, clasificacion de documentos clinicos o generacion aumentada por recuperacion (RAG) sobre guias clinicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones en MMLU, HumanEval, GSM8K ni en conjuntos clinicos en portugues, ni comparaciones con otros modelos medicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (15.9 GB) indica que la carga en precision completa requiere al menos del orden de 16 GB de VRAM solo para los pesos, mas memoria para el procesador de imagenes y el contexto, pero no se puede confirmar sin conocer el numero real de parametros y la precision de los pesos.
- GPU recomendadas: no disponible. Por el tamano del repositorio, GPUs de 24 GB o superiores (RTX 4090, A100 40/80 GB, H100) serian las candidatas razonables, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no confirmado; probablemente no en GPUs de 8-12 GB sin cuantizacion, y no se ofrecen pesos cuantizados en el repositorio.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles (etiqueta endpoints_compatible). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es desplegable directamente en llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clinical-BR-Gemma-4-E4B | No disponible | No disponible | Clinico, portugues de Brasil, multimodal | Apache 2.0 | Gated en Hugging Face |
| google/gemma-4-E4B (base) | No disponible en esta ficha | No disponible en esta ficha | Multimodal generalista | Licencia de Gemma (no confirmada aqui) | Publico en Hugging Face |
| Otros modelos clinicos en portugues | No disponible | No disponible | Clinico | No disponible | No disponible |

La unica comparacion solida es con el modelo base google/gemma-4-E4B: Clinical-BR-Gemma-4-E4B anade especializacion clinica y en portugues de Brasil mediante LoRA, a costa de un acceso restringido y de una documentacion mucho mas limitada. No se dispone de datos para comparar con alternativas clinicas en portugues (por ejemplo, modelos de la familia BioBERTpt o similares) porque no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion clinica: al ser un modelo de lenguaje ajustado sobre corpus medico sin evaluaciones publicadas, puede generar dosis, diagnosticos o recomendaciones incorrectas con apariencia de rigor. No debe usarse como sistema de diagnostico o prescripcion sin supervision profesional.
- Ausencia total de benchmarks: no hay evidencia publicada de mejora frente al modelo base en tareas clinicas, por lo que la especializacion declarada no esta cuantificada.
- Sesgos conocidos: no documentados. Al entrenarse sobre corpus clinico brasileno, puede heredar sesgos demograficos, regionales y de practica medica local.
- Limitaciones de idioma: solo se declara portugues (pt); el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide planificar usos con historiales clinicos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso es gated (requiere aceptar condiciones en Hugging Face) y el modelo base google/gemma-4-E4B puede tener sus propias condiciones que deben verificarse antes de un despliegue comercial.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en la misma fecha, sin senales de mantenimiento posterior; no hay informacion sobre el equipo, el corpus ni el proceso de validacion.
- No se ofrecen pesos cuantizados, lo que dificulta el despliegue en infraestructura modesta.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para estimar requisitos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/pucpr-br/Clinical-BR-Gemma-4-E4B
- Modelo base: google/gemma-4-E4B (referenciado en el repositorio; no se proporciona URL directa en la informacion disponible)
