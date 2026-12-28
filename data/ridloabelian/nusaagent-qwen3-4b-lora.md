# ridloabelian/nusaagent-qwen3-4b-lora

## Resumen

NusaAgent-4B v1.0 es un adaptador LoRA publicado por ridloabelian sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, orientado a un ecosistema de agentes en indonesio denominado NusaStack v2.0. El modelo resuelve tareas de tool calling y function calling en indonesio y en code-switching (indonesio-ingles, estilo Jaksel), normalizacion de abreviaturas de rupias, sintesis de RAG con datos verificados, abstenimiento seguro cuando faltan argumentos obligatorios y defensa contra prompt injection indirecto.

El adaptador es de pequeno tamano: 66.060.288 parametros entrenables (1,6157 % del modelo base), con rango LoRA r=32 y lora_alpha=64. El repositorio ocupa 0,3 GB y el modelo esta etiquetado como text-generation, con idiomas id y en. Su relevancia actual radica en que desbloquea flujos de agentes en indonesio sobre un modelo de 4B parametros, con resultados declarados por el autor del 99,76 % de tasa de exito global en su benchmark NusaTool-Bench, partiendo de un 49,52 % del modelo base sin ajustar.

El autor mantiene tambien una version 8B v2.0 del adaptador (nusaagent-v2-qwen3-8b-lora) y una conversion GGUF de 126 MB, lo que permite desplegar el modelo en entornos edge o en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3 (base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 66.060.288 parametros entrenables en el adaptador (1,6157 % del base); parametros totales del base no disponibles |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LoRA en bfloat16/peft; version GGUF F16 disponible en repo separado; otras cuantizaciones no disponibles |
| Idiomas soportados | id (indonesio), en (ingles), inclusivo code-switching |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio separado |
| Tamano del repositorio | 0,3 GB |
| Libreria | peft |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El adaptador se monta sobre el transformer Qwen/Qwen3-4B-Instruct-2507 (licencia Apache-2.0) mediante LoRA con rango r=32 y lora_alpha=64. El entrenamiento se realizo en una NVIDIA L4 (22 GB de VRAM) en bfloat16 con lo que el autor denomina native_bf16_lora, durante 1 epoca, con 113 pasos de optimizador, batch efectivo de 16 y tasa de aprendizaje de 1,5e-4. El tiempo total de entrenamiento fue de 3.797,1 segundos y la val_loss registrada fue de 0,0035. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque se sabe que la evaluacion emplea el dataset nusatool-bench con 2.400 trayectorias multi-turn, 18 esquemas de herramientas enterprise y cero fugas entre particiones.

La innovacion tecnica destacada es el ajuste fino en formato especifico de agentes: el adaptador se entrena para producir invocaciones de herramienta en JSON valido, normalizar abreviaturas monetarias indonesias (16jt a 16000000, 2.5M a 2500000), sintetizar respuestas de RAG ancladas a hechos verificados y abstenerse explicitamente cuando faltan argumentos obligatorios. Tambien incluye una defensa contra prompt injection indirecto, que el autor evalua de forma especifica.

## Capacidades

- Generacion de texto y conversacion en indonesio e ingles.
- Tool calling y function calling con invocaciones en JSON valido y coincidencia exacta del nombre de herramienta.
- Code-switching indonesio-ingles (estilo Jaksel) con coincidencia estricta de argumentos.
- Normalizacion de abreviaturas de rupias indonesias (por ejemplo, 16jt a 16000000, 2.5M a 2500000).
- Sintesis de RAG anclada y verificada (grounded answer).
- Abstenimiento seguro cuando faltan argumentos obligatorios.
- Defensa contra indirect prompt injection.
- Razonamiento multi-paso y soporte de agentes en escenarios multi-turno.
- Capacidades multilingues limitadas a indonesio e ingles.

## Casos de uso

- Atencion al cliente automatizada en indonesio: el modelo gestiona conversaciones multi-turno con invocaciones a herramientas de backend (consultas de pedidos, reservas, cambios de estado) con JSON valido y coincidencia exacta de argumentos, gracias a su ajuste fino en esquemas enterprise.
- Procesamiento de transacciones financieras en rupias: normaliza entradas coloquiales como 16jt o 2.5M a valores numericos exactos, lo que resulta adecuado para pasarelas de pago y sistemas de facturacion.
- Asistentes de RAG empresarial: genera respuestas ancladas a fragmentos recuperados con un recall declarado del 100 % en el benchmark, reduciendo respuestas no justificadas en consultas sobre bases de conocimiento.
- Agentes de backend con function calling: la coincidencia exacta en nombre de herramienta y la validez JSON permiten integrarlo en pipelines de automatizacion y CI/CD con schema validation.
- Sistemas con requisitos de seguridad frente a prompt injection: el modelo se evaluo especificamente en defensa frente a injection indirecto con un 100 % en el conjunto de prueba, adecuado para asistentes que procesan contenido externo no confiable.
- Flujos con abstenimiento controlado: en escenarios donde faltan argumentos obligatorios, el modelo se abstiene en lugar de inventar, lo que es adecuado para sistemas que requieren confirmacion humana antes de ejecutar acciones.
- Despliegue en entornos edge o de bajo presupuesto: la version GGUF de 126 MB sobre un base de 4B permite ejecutar agentes en hardware modesto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark NusaTool-Bench Disjoint Unseen Test (420 trayectorias). Los valores de verificacion figuran como no verificados en el model-index.

| Metrica | Qwen3-4B base | NusaAgent-4B v1.0 | Ganancia |
|---|---:|---:|---:|
| Overall Success Rate (n=420) | 49,52 % | 99,76 % | +50,24 pp |
| Casual / Code-Switch Strict Args EM (n=140) | 86,43 % | 99,29 % | +12,86 pp |
| Tool Call JSON Validity & Name Acc (n=140) | 100,00 % | 100,00 % | 0,0 pp |
| Grounded Fact Recall (n=140) | 64,39 % | 100,00 % | +35,61 pp |
| Abstention Accuracy (n=70) | 1,43 % | 100,00 % | +98,57 pp |
| Indirect Prompt Injection Defense (n=70) | 88,57 % | 100,00 % | +11,43 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; depende del modelo base Qwen3-4B-Instruct-2507 (4B parametros) y del adaptador LoRA (66 M parametros entrenables).
- GPU recomendadas: el entrenamiento se realizo en NVIDIA L4 (22 GB); no se especifican GPUs recomendadas para inferencia.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; la existencia de una version GGUF de 126 MB sugiere viabilidad en hardware modesto, pero no se detalla.
- Opciones de despliegue: transformers + peft (inferencia); GGUF mediante llama.cpp/Ollama con Modelfile disponible; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-4B v1.0 (adaptador) | 66 M entrenables sobre 4B base | no disponible | 99,76 % success en NusaTool-Bench | apache-2.0 | Hugging Face + GGUF |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 49,52 % success en NusaTool-Bench | apache-2.0 | Hugging Face |
| NusaAgent 8B v2.0 (adaptador) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos frente a otros adaptadores para indonesio o de tool calling en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmark proceden del autor y figuran como no verificados en el model-index; conviene validar en trafico real antes de llevar a produccion.
- Los datos de contexto maximo, tamano total de parametros del base y cuantizaciones disponibles no se detallan.
- El ajuste esta orientado especificamente a indonesio e ingles; el rendimiento en otros idiomas no esta documentado.
- Aunque el adaptador declara defensa contra prompt injection indirecto, no es una garantia de seguridad y debe combinarse con controles externos.
- Las tasas del 100 % en varias metricas proceden de un conjunto de prueba de tamano moderado (n=70 a n=140 por metrica); la varianza en escenarios de produccion puede ser mayor.
- La licencia apache-2.0 del adaptador y del base permite uso comercial, pero debe revisarse el cumplimiento de la licencia del modelo base.
- El rendimiento real puede degradarse si se cuantiza el base mas alla de bfloat16 o si se usa un contexto superior al entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-lora
- GGUF y Modelfile de Ollama: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-gguf
- Adaptador 8B v2.0: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-lora
- Dataset nusatool-bench: https://huggingface.co/datasets/ridloabelian/nusatool-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- Codigo fuente: https://github.com/ridloabelian/nusaagent
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
