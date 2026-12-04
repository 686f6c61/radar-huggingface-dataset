# protocolsyncllc/medgap-gemma-4-26b-a4b

## Resumen

MedGap Gemma 4 26B A4B es un ajuste fino (fine-tune) del modelo google/gemma-4-26B-A4B-it, desarrollado por protocolsyncllc. El modelo está especializado en el dominio de dispositivos médicos y, más concretamente, en el análisis y la generación de contenido relacionado con cartas de advertencia (warning letters) de la FDA estadounidense. Se entrenó mediante LoRA sobre el dataset protocolsyncllc/fda-warning-letters durante una única época.

El modelo base es un transformer de tipo MoE (mixture of experts) con 25.805.936.206 parámetros totales, según los pesos en safetensors del repositorio. El ajuste se realizó con la librería Unsloth sobre 3 GPU NVIDIA GeForce RTX 5060 Ti, con una tasa de aprendizaje de 2e-4. El repositorio ocupa 109,1 GB e incluye pesos en safetensors y una cuantización GGUF Q8_0.

Su relevancia radica en la especialización vertical: frente a modelos generalistas, este fine-tune está orientado a un nicho regulatorio concreto (cumplimiento de dispositivos médicos ante la FDA), lo que puede reducir la necesidad de prompting extenso en ese dominio. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo base conserva sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), base google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos completos) y GGUF Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con arquitectura MoE de aproximadamente 25,8 mil millones de parámetros totales. El sufijo "A4B" del nombre base sugiere del orden de 4 mil millones de parámetros activos por token, aunque el dato exacto no está confirmado en la información disponible. El ajuste se aplicó mediante LoRA, una técnica de adaptación de bajo rango que congela los pesos originales e introduce matrices entrenables, lo que permite especializar el modelo con recursos moderados.

El entrenamiento se realizó con la librería Unsloth sobre 3 GPU NVIDIA GeForce RTX 5060 Ti, durante 1 época, con una tasa de aprendizaje de 2e-4. El dataset utilizado es protocolsyncllc/fda-warning-letters, centrado en cartas de advertencia de la FDA sobre dispositivos médicos (fichero medical-devices.jsonl). No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO posteriores al ajuste supervisado.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Especialización en contenido regulatorio de la FDA relativo a dispositivos médicos: análisis y redacción de cartas de advertencia.
- Razonamiento y generación de texto general, conservados del modelo base.
- Capacidad de mantener conversaciones multi-turno (pipeline conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Redacción de borradores de respuestas a cartas de advertencia de la FDA: el modelo puede generar textos estructurados con el tono y la terminología regulatoria propios de este tipo de comunicaciones, gracias a su ajuste sobre el dataset específico.
- Análisis de cartas de advertencia recibidas: extracción de los puntos criticados y generación de resúmenes accionables para equipos de calidad y asuntos regulatorios.
- Formación interna de equipos de cumplimiento: generación de casos simulados y material de estudio basado en patrones reales de warning letters.
- Revisión de documentación de dispositivos médicos: el modelo puede señalar áreas de riesgo regulatorio en borradores de documentación técnica.
- Asistencia en auditorías internas: generación de listas de comprobación y preguntas de auditoría inspiradas en las infracciones habituales documentadas por la FDA.
- Chatbot especializado para consultas regulatorias: despliegue conversacional en inglés para responder dudas sobre requisitos y precedentes de la FDA en dispositivos médicos.
- Generación de contenido de capacitación: elaboración de guías y procedimientos internos alineados con las expectativas regulatorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos completos en safetensors (25,8 mil millones de parámetros), se requiere aproximadamente 52 GB en FP16 o unos 26 GB en una cuantización de 8 bits. La versión GGUF Q8_0 incluida ronda los 26-28 GB.
- GPU recomendadas: A100 80 GB o H100 para pesos completos en FP16; una RTX 4090 (24 GB) puede ejecutar la versión Q8_0 con offloading parcial o cuantizaciones menores.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF de 4-8 bits en GPUs de 24 GB o superiores; en GPUs de 16 GB requeriría cuantizaciones más agresivas y offloading.
- Opciones de despliegue: llama.cpp u Ollama para la versión GGUF, vLLM o TGI para los pesos safetensors en servidores con suficiente VRAM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| MedGap Gemma 4 26B A4B | 25,8 B (MoE) | no disponible | apache-2.0 | FDA warning letters, dispositivos médicos |
| google/gemma-4-26B-A4B-it | 25,8 B (MoE) | no disponible | condiciones de Gemma | Generalista instruct |
| Modelos médicos generalistas open source | variable | variable | variable | Dominio médico amplio |

La comparativa con alternativas concretas del mismo nicho regulatorio no está disponible en la información proporcionada. El competidor directo más evidente es el propio modelo base, que ofrece capacidades generalistas pero sin la especialización en cartas de advertencia de la FDA.

## Limitaciones y advertencias

- El ajuste se realizó con una sola época y un dataset específico; el riesgo de sobreajuste al estilo de las cartas de la FDA es real y puede reducir la generalidad del modelo.
- Riesgo de alucinación en contenido regulatorio: las respuestas no deben tomarse como asesoramiento legal o regulatorio sin validación humana experta.
- Idioma limitado al inglés, lo que restringe su uso en contextos hispanohablantes sin traducción o ajuste adicional.
- Sesgos heredados del modelo base y del dataset de cartas de la FDA, que representa únicamente la perspectiva regulatoria estadounidense.
- Aunque la licencia del fine-tune es Apache 2.0, el modelo base google/gemma-4-26B-A4B-it puede estar sujeto a condiciones adicionales de Google; conviene revisarlas antes de un uso comercial.
- No hay información sobre la longitud de contexto efectiva ni sobre el comportamiento en conversaciones largas.
- El repositorio es de gran tamaño (109,1 GB), lo que implica requisitos de almacenamiento y ancho de banda considerables.
- Sin benchmarks publicados, no es posible cuantificar la mejora frente al modelo base en tareas del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/protocolsyncllc/medgap-gemma-4-26b-a4b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset: https://huggingface.co/datasets/protocolsyncllc/fda-warning-letters
- GGUF Q8_0: https://huggingface.co/protocolsyncllc/medgap-gemma-4-26b-a4b/blob/main/medgap-gemma-4-26b-a4b_q8_0.gguf
