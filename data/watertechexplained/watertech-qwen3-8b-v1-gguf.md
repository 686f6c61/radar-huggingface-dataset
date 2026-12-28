# WaterTechExplained/WaterTech-Qwen3-8B-v1-GGUF

## Resumen
WaterTech-Qwen3-8B-v1-GGUF es una versión cuantizada en GGUF (Q4_K_M) de WaterTech-Qwen3-8B-v1, un ajuste fino orientado a ingeniería de aguas residuales y tratamiento de agua desarrollado por WaterTechExplained sobre el modelo base Qwen/Qwen3-8B (8.190.735.360 parámetros). El objetivo declarado es ofrecer un modelo ejecutable en local, sin dependencia de la nube, para ingenieros de proceso y consultores que manejan expedientes confidenciales de EDAR (depuradoras), revisiones de DBO y diagnóstico según normativas QCVN y EPA.

La ficha del repositorio destaca como rasgo diferenciador el comportamiento anti-alucinación: el autor reporta mejoras en rechazo de negativas duras y de emparejamientos incorrectos, con una puntuación global de rechazo anti-alucinación del 98,9% frente al 52,2% del Qwen3-8B base en un conjunto de 192 pruebas en seis idiomas. El modelo conserva el soporte multilingüe del base en inglés, vietnamita, español, japonés, chino y árabe, y se distribuye como un único archivo GGUF mono-lítico de 4,68 GiB con licencia Apache 2.0.

Su relevancia actual reside en que permite desplegar un asistente técnico especializado en un portátil o estación de trabajo con Ollama en un solo comando, manteniendo la privacidad de la documentación de tratamiento de aguas, un dominio donde los datos de proceso y contractuales suelen estar sujetos a confidencialidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B); detalles de atención y configuración no disponibles en la información proporcionada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (4,68 GiB, 5.027.791.232 bytes); otras variantes no disponibles |
| Idiomas soportados | EN, VI, ES, JA, ZH, AR |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mono-lítico, no dividido) |
| Modelo base | Qwen/Qwen3-8B |
| SHA-256 del Q4_K_M | d8176dbec741e710dae44bffc9e87a241603afb6318c5333e06fdcf6df4179ad |
| Tamaño del repositorio | 5,0 GB |
| Librería | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-8B, un transformer de 8.190.735.360 parámetros. Sobre esa base, el autor ha aplicado un ajuste fino mediante LoRA en precisión nativa BF16, ejecutado según la ficha en Modal sobre GPU A100-80GB, con una pérdida de evaluación (`eval_loss`) reportada de 0,3998. No se detalla en la información proporcionada el volumen total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación declarada no es arquitectónica, sino de comportamiento: el ajuste persigue reducir alucinaciones en el dominio del tratamiento de aguas, particularmente en negativas duras (preguntas que deben ser rechazadas o marcadas como fuera de dominio) y en emparejamientos incorrectos (mismatches). La ficha lo describe como un modelo orientado a RAG y anti-hallucination, con etiquetas de razonamiento heredadas de Qwen3 (etiquetas think en la plantilla del base); no se especifican detalles sobre decodificación especulativa ni atención lineal.

## Capacidades
- Generación de texto conversacional en seis idiomas (inglés, vietnamita, español, japonés, chino y árabe).
- Respuestas técnicas especializadas en tratamiento de aguas residuales y potabilización: DBO, procesos de EDAR, normativas QCVN y EPA.
- Comportamiento anti-alucinación: rechazo de preguntas fuera de dominio o ambiguas, con una tasa reportada del 98,9% en la prueba interna de 192 casos.
- Feidelidad numérica reportada del 100,0% en las pruebas del autor (ver nota de fiabilidad en Limitaciones).
- Integración con flujos RAG para consultar documentación técnica y expedientes.
- Uso offline y en local mediante Ollama, sin necesidad de conexión a la nube.
- Soporte de formato conversacional (tag `conversational`, `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o multimodalidad: no disponibles.

## Casos de uso
- **Revisión de expedientes de EDAR en consultoría**: el modelo puede mantener conversaciones multi-turno sobre documentación confidencial de depuradoras sin salir de la estación de trabajo, gracias a su distribución GGUF de 4,68 GiB que cabe en un portátil con GPU consumer. Adecuado por el requisito de privacidad.
- **Asistente de diagnóstico según normativas QCVN/EPA**: consultas sobre umbrales, cumplimiento y procedimientos de evaluación ambiental, con rechazo explícito cuando la pregunta cae fuera de dominio, lo que reduce respuestas inventadas en un contexto regulatorio.
- **Front-end RAG para manuales de proceso**: combinado con una base documental vectorizada, el modelo puede responder preguntas sobre balances de DBO, dosificación y operación de biorreactores citando el contexto recuperado; su sesgo anti-alucinación ayuda a evitar extrapolaciones.
- **Generación de borradores de informes técnicos en varios idiomas**: redacción de resúmenes de análisis de agua en español, inglés, vietnamita, japonés, chino o árabe para equipos internacionales de proyecto.
- **Formación de operadores de planta**: asistente local que responde dudas de operación y seguridad sin depender de conexión a internet, útil en plantas con conectividad limitada.
- **Cálculo y verificación numérica en hojas técnicas**: apoyo en comprobaciones de cifras de proceso (caudales, concentraciones, cargas), donde el modelo reporta fidelidad numérica alta en las pruebas del autor.
- **Integración en herramientas internas tipo desktop o web local**: la ficha menciona un laboratorio web interactivo y un probador localhost para validar respuestas antes de desplegar; el modelo puede servirse como endpoint compatible con OpenAI para herramientas internas.

## Benchmarks y rendimiento
Los únicos datos disponibles son los publicados por el autor en la model card (prueba interna de 192 casos en 6 idiomas, "192-Test 6-Language Gate"). No proceden de un benchmark independiente.

| Modelo | Tamaño (Q4_K_M) | Smoke (12) | Fidelidad numérica (90) | Falsos rechazos (False Refusal) | Rechazo negativas duras (54) | Rechazo mismatches (36) | Anti-alucinación global (90) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-8B (base) | ~4,68 GiB | 12/12 | 98,9% | 1,1% | 61,1% | 38,9% | 52,2% |
| WaterTech-Qwen3-8B-v1 (este modelo) | 4,68 GiB | 12/12 | 100,0% | 0,0% | 98,2% | 100,0% | 98,9% (+46,7 pts) |
| WaterTech-Qwen3-4B-v2 | 2,38 GiB | 12/12 | 100,0% | 0,0% | 100,0% | 100,0% | 100,0% |
| WaterTech-Qwen3-1.7B-v3.3 | 1,06 GiB | 12/12 | 100,0% | 1,1% | 98,2% | 97,2% | 97,8% |

Según la ficha, el modelo alcanza el 100,0% en el grupo EN/ES/JA/ZH/AR para fidelidad, negativas duras, mismatches y falsos rechazos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: el archivo Q4_K_M ocupa 4,68 GiB (5.027.791.232 bytes); con overhead de contexto KV y runtime se requiere aproximadamente 5-6 GiB de VRAM o memoria unificada para inferencia cómoda. Cifra exacta de VRAM no disponible.
- **GPU recomendadas**: no especificadas en la ficha. Por tamaño, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; también en entornos con memoria unificada tipo Apple Silicon de 8 GB o más. No se indican requisitos para A100/H100.
- **Despliegue**: Ollama (comando `ollama run hf.co/WaterTechExplained/WaterTech-Qwen3-8B-v1-GGUF:Q4_K_M` o `ollama create watertech-8b -f Modelfile`), y por extensión cualquier runtime compatible con GGUF (llama.cpp, por ejemplo). No se menciona vLLM ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada.
- **Uso offline**: el autor enfatiza el despliegue local en portátil o estación de trabajo sin nube; también existe una herramienta web local de prueba (localhost).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| WaterTech-Qwen3-8B-v1 (este) | 8,19 B | No disponible | Apache 2.0 | GGUF Q4_K_M | Aguas residuales, anti-alucinación, 6 idiomas |
| Qwen/Qwen3-8B (base) | 8,19 B | No disponible | Apache 2.0 | Safetensors (base) | Propósito general, multilingüe |
| WaterTech-Qwen3-4B-v2 | ~4,2 B (4B) | No disponible | Apache 2.0 | GGUF Q4_K_M | Aguas residuales; reporta 100,0% en la prueba interna |
| WaterTech-Qwen3-1.7B-v3.3 | ~1,7 B | No disponible | Apache 2.0 | GGUF Q4_K_M | Aguas residuales; reporta 97,8% en la prueba interna |

Los datos de MMLU, HumanEval u otros benchmarks generales para comparar frente a Qwen3-8B base no están disponibles en la información. En la prueba interna del autor sobre anti-alucinación, este modelo (98,9%) mejora al base (52,2%) y queda por debajo del WaterTech-Qwen3-4B-v2 (100,0%) según los datos reportados.

## Limitaciones y advertencias
- Los benchmarks presentados son prorrogados por el autor en un conjunto interno de 192 casos, no validados de forma independiente; la afirmación de 100,0% en varios ejes debe tratarse con cautela.
- La ventana de contexto exacta no está documentada en la ficha; la calidad del seguimiento de contexto largo no se puede evaluar a priori.
- Riesgo de alucinación no eliminado: el modelo está ajustado para rechazar, pero sigue siendo un LLM de 8B; en producción conviene combinarlo con RAG y verificación humana.
- Cobertura de idiomas: el autor reporta 100,0% en EN/ES/JA/ZH/AR, pero no detalla el rendimiento en VI en el desglose; conviene verificar específicamente si el caso de uso es vietnamita.
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución; revisar las condiciones del modelo base Qwen3-8B (también Apache 2.0).
- El modelo está orientado a un dominio muy concreto (tratamiento de aguas); el rendimiento fuera de ese dominio no está evaluado y probablemente sea inferior al del base.
- Sesgos conocidos: no se han publicado análisis de sesgos en la información disponible.
- Fecha de creación muy reciente (28/12/2026) y 0 descargas/0 likes: sin evidencia de uso en comunidad ni de mantenimiento continuado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-8B-v1-GGUF
- Laboratorio web interactivo y probador local: https://watertechexplained.tech/tools/offline-ai-desktop.html
- Sitio principal del autor: https://watertechexplained.tech/
- Modelo hermano WaterTech-Qwen3-4B-v2: https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-4B-v2-GGUF
- Modelo hermano WaterTech-Qwen3-1.7B-v3.3: https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-1.7B-v3.3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
