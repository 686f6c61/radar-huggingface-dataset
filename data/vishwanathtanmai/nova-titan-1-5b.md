# vishwanathtanmai/nova-titan-1.5b

## Resumen

Nova Titan 1.5B es un modelo de lenguaje causal de 1.543.714.304 parametros derivado de Qwen/Qwen2.5-Coder-1.5B-Instruct mediante un ajuste con LoRA y condicionamiento de formato largo ("monograph conditioning") realizado con el framework nova-llm v0.7.2 (ECAL, Energy-Constrained Adaptive Learning). Lo publica el usuario vishwanathtanmai en Hugging Face bajo licencia Apache 2.0, con soporte para transformers, ONNX y safetensors.

El modelo esta orientado a generacion de texto en ingles con profundidad adaptativa a la consulta: responde preguntas cortas con explicaciones estructuradas en Markdown y, cuando se le pide explicitamente un documento extenso, escala hasta unas 10 paginas (el autor reporta 4.500-6.500+ palabras) mediante el script auxiliar nova_longform.py y la funcion generate_adaptive. Tambien mantiene el cumplimiento de formatos estrictos (JSON, CSV, SQL y directivas concisas).

Es relevante ahora porque propone un enfoque poco habitual en modelos de 1,5B: especializacion en respuestas tecnicas largas y multi-dominio con un coste de inferencia muy bajo, a partir de un checkpoint base orientado a codigo. El autor reporta una mejora de precision de tokens de 59,89% a 85,20% y una reduccion de perplexity de 8,43 a 1,82 frente al checkpoint base en su suite de evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen2 (base: Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos ONNX y safetensors; el autor etiqueta el modelo base como cuantizado a traves de base_model:quantized) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-1.5B-Instruct y no introduce cambios estructurales: se trata de un adaptativo (fine-tuning) con LoRA "gentle" y condicionamiento de formato largo abierto, segun describe el autor, ejecutado con nova-llm v0.7.2 en su variante ECAL (Energy-Constrained Adaptive Learning) sobre 26 tareas procedimentales y de formato largo. No se indica que se haya realizado RLHF o DPO; el ajuste se presenta como conservador y sin rondas de reparacion ("Gentle Repair Rounds: 0").

La innovacion destacable no esta en la arquitectura sino en el procedimiento y en el script de inferencia: nova_longform.py implementa generate_adaptive, que adapta la longitud del texto generado a la peticion del usuario (de un parrafo hasta 10+ paginas) e induce una estructura por capitulos. El modelo conserva ademas la capacidad del base para respetar formatos estructurados. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la longitud de contexto soportada.

## Capacidades

- Generacion de texto en ingles con explicaciones tecnicas estructuradas en Markdown (secciones, conceptos, arquitectura, codigo y conclusiones).
- Generacion de formato largo adaptativa: por peticion explicita alcanza 10+ paginas (el autor reporta 4.500-6.500+ palabras) con varios capitulos.
- Generacion de codigo y ejemplos de codigo, heredada del modelo base Qwen2.5-Coder.
- Matematica y razonamiento tecnico moderado (el autor cita "working code/math" en sus respuestas).
- Cumplimiento estricto de formatos pedidos: JSON, CSV, SQL y directivas concisas.
- Generacion multi-dominio (conceptos de aprendizaje automatico, redes, biologia, contenedores, APIs REST, etc., segun las pruebas del autor).
- Decodificacion greedy (do_sample=False en los ejemplos) con repetition_penalty=1.06 y hasta 2048 tokens nuevos en el ejemplo estandar.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes ni capacidades de vision o audio.

## Casos de uso

- Generacion de documentacion tecnica extensa: pedir "Explain Machine Learning from scratch in 10 pages" y obtener un documento por capitulos en Markdown, util para borradores de guias y wikis internas.
- Asistente de formacion y material didactico: las respuestas estructuradas con conceptos clave y codigo de ejemplo encajan en tutoriales y apuntes, gracias a la profundidad adaptativa.
- Generacion de texto en formato estricto para pipelines de datos: salida JSON, CSV o SQL sin texto adicional, apta para integrarse en scripts de extraccion o generacion de consultas.
- Explicaciones de codigo y ejemplos ejecutables: el modelo reporta 20/20 en su suite de verificacion ejecutable, por lo que puede utilizarse para generar fragmentos de ejemplo en documentacion tecnica.
- Chat/FAQ tecnico de bajo coste en ingles: con 1,5B de parametros se puede desplegar en GPU de consumo para responder preguntas de dominio con respuestas estructuradas.
- Resumenes comparativos y explicaciones de arquitecturas: el caso de prueba "Docker vs Virtual Machines" muestra respuestas de tipo comparativo breve, adecuadas para notas de producto o soporte interno.
- Prototipado de articulos largos en un flujo automatizado: usando nova_longform.py/generate_adaptive se puede generar un primer borrador por capitulos con un solo prompt.

## Benchmarks y rendimiento

| Benchmark (autor) | Base checkpoint | Final standalone |
|---|---:|---:|
| Precision de tokens multi-dominio y formato largo | 59,89% | 85,20% |
| Loss de evaluacion / perplexity | 2,1317 / 8,43 | 0,6006 / 1,82 |
| Suite de verificacion ejecutable en directo | - | 20/20 (100,00%) |
| Suite Q&A detallada no vista (held-out) | - | 3/4 (75,00%) |
| Chequeo de escalado a monografia multi-pagina (hasta 10 paginas) | - | PASS (451 palabras / 2 capitulos) |
| Rondas de reparacion | - | 0 |

Telemetria de la suite Q&A no vista:

| Prompt | Palabras / caracteres | Conceptos cubiertos | Estado |
|---|---:|---|---|
| "what is ML ?" | 27 w / 198 c | machine learning, data, algorithm, learn | CHECK (respuesta corta) |
| "Explain REST APIs and give an example." | 75 w / 500 c | HTTP, GET, POST, resource, JSON | PASS |
| "How does photosynthesis work?" | 170 w / 1188 c | light, chlorophyll, carbon dioxide, oxygen, glucose | PASS |
| "Explain Docker vs Virtual Machines." | 45 w / 329 c | container, kernel, virtual, lightweight | PASS |

Las cifras provienen exclusivamente de la model card del autor y suponen una evaluacion propia, no benchmarks estandarizados. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras suites independientes en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma oficial; por tamano (1.543.714.304 parametros), en bfloat16 los pesos ocupan aproximadamente 3 GB, en float32 unos 6 GB y en cuantizaciones bajas (no publicadas) seria considerablemente menos.
- GPU recomendadas: el ejemplo del autor usa bfloat16 en GPU CUDA o float32 en CPU; no especifica un modelo concreto de GPU. Cualquier GPU consumer con 6-8 GB de VRAM es probablemente suficiente en bfloat16, pero no esta confirmado por el autor.
- Cabe en GPU de consumo: si, previsiblemente en GPUs de 6-8 GB o superiores en bfloat16, aunque no hay pruebas publicadas.
- Opciones de despliegue: transformers (ejemplo oficial con AutoModelForCausalLM y TextStreamer); el repo incluye pesos ONNX y etiqueta endpoints_compatible y text-generation-inference; no se documentan integraciones con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.
- Tamano del repo: 11,5 GB, lo que incluye safetensors y artefactos ONNX en varios formatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nova Titan 1.5B | 1.543.714.304 | no disponible | Metricas propias del autor (accuracy 85,20%, PPL 1,82) | Apache-2.0 | Hugging Face (211 descargas) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | ~1,5B | no disponible en la informacion | Checkpoint base de referencia del autor | Apache-2.0 | Hugging Face |
| Otros modelos de 1,5B orientados a texto largo | no disponible | no disponible | no disponible | no disponible | - |

La comparacion cuantitativa con terceros no esta disponible: el autor solo compara contra su checkpoint base y con metricas propias no estandarizadas.

## Limitaciones y advertencias

- Sesgos: no se documenta ninguna evaluacion de sesgos; proviene de Qwen2.5-Coder-1.5B-Instruct y de un dataset de ajuste no descrito.
- Riesgo de alucinacion: no se miden tasas de alucinacion; en un modelo de 1,5B y de dominio abierto el riesgo es relevante, especialmente en temas tecnicos fuera del dominio de entrenamiento del base.
- Idioma: solo ingles (etiqueta language: en). No hay garantia de calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no esta documentada; las peticiones de 10 paginas exigen una longitud de salida muy alta y el autor solo valida un caso (451 palabras / 2 capitulos), por debajo de lo anunciado para 10 paginas.
- Resultados del Q&A no visto: 3 de 4 (75%), con una respuesta notablemente corta ("what is ML ?", 198 caracteres), lo que indica inconsistencia en la profundidad adaptativa.
- Metricas no comparables: la tabla de verificacion procede de evaluacion propia del autor, con definitions desconocidas; no debe usarse como comparacion frente a modelos publicos.
- Licencia: Apache-2.0 permite uso comercial y modificacion, pero el modelo base tambien es Apache-2.0; revisese la attribucion requerida en la model card.
- Repositorios y scripts auxiliares: la generacion de 10 paginas depende de nova_longform.py, que no se ha verificado que este incluido en el repo de Hugging Face.
- Uso en produccion: sin datos de latencia, throughput ni pruebas bajo carga; sin soporte documentado de tool calling ni agentes.
- Riesgo de choque: el nombre "Nova" y las etiquetas propias ("nova-llm", "ECAL") no implican relacion con otros proyectos con nombres similares; es un adaptativo comunitario de Qwen2.5, no un modelo entrenado desde cero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishwanathtanmai/nova-titan-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- No se han encontrado otros enlaces (paper, blog, repositorio, demo) en la informacion disponible.
