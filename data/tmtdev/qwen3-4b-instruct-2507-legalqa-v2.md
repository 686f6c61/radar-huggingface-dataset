# tmtdev/Qwen3-4B-Instruct-2507-LegalQA-V2

## Resumen

Qwen3-4B-Instruct-2507-LegalQA-V2 es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicado por el usuario tmtdev en Hugging Face. El modelo base es un transformer denso de aproximadamente 4.022 millones de parametros (4B) orientado a instrucciones, y este ajuste concreto se ha especializado en tareas de preguntas y respuestas de ambito legal (LegalQA), con la version V2 como segunda iteracion. El autor lo distribuye exclusivamente en formato GGUF, lo que lo hace directamente desplegable en llama.cpp y Ollama.

La relevancia de esta ficha es doble. Por un lado, documenta un ejemplo tipico de la practica actual de ajuste fino con Unsloth y cuantizacion a GGUF para consumo en hardware modesto. Por otro lado, advierte de que se trata de un modelo de nicho, con informacion publica muy escasa: la model card no incluye datos de entrenamiento, licencia, idiomas ni benchmarks, y el repositorio apenas acumula 273 descargas. Cualquier evaluacion en produccion debe hacerse con cautela y validacion propia.

La ficha se ha redactado a partir de la informacion disponible en Hugging Face y de las caracteristicas conocidas del modelo base Qwen3-4B-Instruct-2507. Los datos no confirmados se marcan explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (aprox. 4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card del ajuste (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo, pero no se confirma en este repo) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M (ficheros publicados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp / Ollama); repo de 9,3 GB con Modelfile incluido |
| Tags | gguf, qwen3, llama.cpp, llama-cpp, unsloth, endpoints_compatible, conversational |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3 con 4.022 millones de parametros entrenado por Alibaba Qwen para seguir instrucciones. Sobre esa base, el autor ha realizado un ajuste fino supervisado orientado a preguntas y respuestas legales (LegalQA), en su segunda version (V2). El proceso de ajuste y la conversion a GGUF se realizaron con Unsloth, segun indica la model card, lo que sugiere un entrenamiento con LoRA/QLoRA y posterior fusion de pesos antes de cuantizar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset LegalQA utilizado, si hubo fases de RLHF/DPO ni que innovaciones tecnicas adicionales se aplicaron. La model card tampoco detalla hiperparametros, epocas ni estrategia de evaluacion. Se publican dos artefactos GGUF: Q8_0 (cuantizacion de 8 bits) y Q4_K_M (cuantizacion mixta de 4 bits), ademas de un Modelfile de Ollama. No se incluyen pesos en safetensors en el repositorio, aunque el dato de parametros totales del campo de metadatos confirma el tamano del modelo base.

## Capacidades

- Generacion de texto conversacional en formato instruccion, heredada del modelo base Qwen3-4B-Instruct-2507.
- Respuesta a preguntas de dominio legal (LegalQA) segun el ajuste fino especifico del autor; el alcance y la calidad reales no estan documentados.
- Razonamiento basico y matematicas de nivel medio, limitado por el tamano de 4B parametros del modelo base.
- Generacion de codigo y soporte de tool calling / function calling, si el modelo base lo conserva tras el ajuste (no confirmado en la model card).
- Capacidades multilingues del modelo base Qwen3 (no confirmadas para este ajuste concreto).
- Despliegue directo en llama.cpp (`llama-cli -hf ...`) y en Ollama mediante el Modelfile incluido.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`), lo que permite servirlo en infraestructuras tipo TGI/vLLM compatibles con endpoints de Hugging Face (no verificado).
- No se documentan capacidades multimodales, de audio ni modo "thinking" en este ajuste, aunque la model card menciona un comando `llama-mtmd-cli` para modelos multimodales de forma generica.

## Casos de uso

- Asistencia en consultas legales preliminares: el modelo puede responder preguntas frecuentes sobre terminologia juridica y orientar al usuario, siempre con revision humana obligatoria por el riesgo de alucinacion en materia legal.
- Clasificacion y resumen de documentos legales: dado su tamano compacto (4B), puede procesar contratos o clausulas en local y generar resumenes o extraer obligaciones, integrado en un pipeline de preprocesamiento.
- Prototipado rapido de chatbots legales: gracias a los GGUF Q4_K_M y Q8_0 y al Modelfile de Ollama, se puede levantar un prototipo en una maquina de desarrollo en minutos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp u Ollama, los datos legales sensibles no salen de la infraestructura del despacho o empresa.
- Generacion de borradores de respuestas a reclamaciones o consultas administrativas: el ajuste LegalQA puede servir como base para redactar textos preliminares que un profesional revisa y corrige.
- Filtrado y enrutado en sistemas RAG juridicos: el modelo puede actuar como clasificador o generador de respuestas cortas sobre fragmentos recuperados de una base documental legal, con contexto limitado a los pasajes relevantes.
- Educacion y formacion juridica: util como asistente de practica para estudiantes que quieran explorar conceptos legales en un entorno controlado y sin coste de API.
- Evaluacion comparativa de ajustes finos: sirve como caso de estudio para investigadores que analicen el impacto de un fine-tuning LegalQA sobre un modelo base de 4B y su cuantizacion a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del ajuste no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de LegalQA, y tampoco se aportan comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, aproximadamente 2,5-3 GB de pesos mas overhead de contexto (entorno a 3-4 GB en total con contexto moderado); en Q8_0, aproximadamente 4,5-5 GB de pesos mas overhead (entorno a 5-6 GB en total).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) puede ejecutar el modelo con holgura; en GPUs de datacenter (A100, H100) el modelo ocupa una fraccion minima de memoria y permite alto paralelismo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas de VRAM, y tambien en CPU mediante llama.cpp con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido), y potencialmente servidores compatibles con endpoints de Hugging Face; no se documenta soporte verificado de vLLM o TGI para este repo GGUF.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 4B en GGUF, en una RTX 4090 se espera un throughput del orden de decenas a cientos de tokens por segundo, pero no hay mediciones publicadas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tmtdev/Qwen3-4B-Instruct-2507-LegalQA-V2 | 4,02B | no disponible | GGUF (Q8_0, Q4_K_M) | no disponible | Hugging Face, 273 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible en esta ficha | safetensors, GGUF | Apache 2.0 (segun el modelo base, no confirmado aqui) | Hugging Face, ampliamente utilizado |
| Modelos legales especializados de 7B-8B (p. ej. ajustes sobre Llama o Mistral) | 7-8B | variable | safetensors, GGUF | variable segun autor | Hugging Face, ecosistema amplio |
| Modelos generalistas de 4B (p. ej. Qwen2.5-3B, Phi-3-mini) | 3-4B | variable | safetensors, GGUF | variable | Hugging Face, alta disponibilidad |

La comparativa directa con benchmarks no es posible porque el autor no publica metricas. Frente al modelo base, este ajuste anade especializacion LegalQA pero renuncia a la trazabilidad de licencia e idiomas, y solo se distribuye en GGUF, lo que limita su uso en frameworks que requieren safetensors.

## Limitaciones y advertencias

- Ausencia de licencia explicita: no se indica licencia en la model card ni en los metadatos, lo que impide confirmar si el uso comercial esta permitido. Es un riesgo legal relevante para produccion.
- Idiomas no declarados: no se especifica que idiomas soporta el ajuste; el modelo base Qwen3 es multilingue, pero el fine-tuning LegalQA podria haber degradado el rendimiento fuera del idioma de entrenamiento.
- Riesgo de alucinacion elevado en dominio legal: un modelo de 4B ajustado con datos no documentados puede inventar normativa, articulos o jurisprudencia. No debe usarse como fuente de verdad legal sin verificacion profesional.
- Contexto no confirmado: no se documenta la longitud de contexto efectiva del ajuste; si se ha reducido respecto al base, las tareas RAG con pasajes largos pueden fallar.
- Sesgos desconocidos: al no publicarse la composicion del dataset LegalQA, no se pueden evaluar sesgos geograficos, jurisdiccionales o ideologicos.
- Solo formato GGUF: no hay safetensors en el repositorio, lo que complica el reentrenamiento, la fusion de adaptadores o el despliegue en stacks que exigen pesos completos.
- Comunidad muy pequena (273 descargas, 0 likes): poca validacion externa, sin issues ni discusion documentada; la calidad real del ajuste no esta contrastada.
- Fecha de creacion futura en los metadatos (2026-12-09): conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.
- Sin benchmarks: no hay evidencia cuantitativa de mejora frente al modelo base en LegalQA ni en tareas generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tmtdev/Qwen3-4B-Instruct-2507-LegalQA-V2
- Modelo base Qwen3-4B-Instruct-2507 (referencia): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Unsloth (herramienta de ajuste fino y conversion a GGUF): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (despliegue con Modelfile): https://ollama.com
