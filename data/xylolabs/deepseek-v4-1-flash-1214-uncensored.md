# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen
DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214 publicado por Xylolabs. Se trata de una variante "abliterated": se han aplicado tecnicas de ortogonalizacion direccional para suprimir los comportamientos de rechazo del modelo original, manteniendo intactos el codificador de vision, las tres capas MTP y las tablas Engram. El resultado son pesos en FP8 y MXFP4 que ocupan 510,30 GB repartidos en 48 shards.

El modelo base es un modelo de la familia DeepSeek V4.1 orientado a tareas de agente, codigo y razonamiento de largo horizonte, con soporte de entrada imagen-texto. La version de Xylolabs elimina las barreras de seguridad del checkpoint original a costa de una divergencia medida de 0,0384 de KL medio frente a los pesos de referencia.

Su relevancia actual radica en que ofrece una alternativa sin filtros de contenido sobre un modelo de gran capacidad para agentes, con licencia MIT y pesos cuantizados listos para despliegue en infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (deepseek_v41) con capas MTP y tablas Engram; detalles de atencion y MoE no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y MXFP4 (8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510,30 GB) |

## Arquitectura y entrenamiento
El modelo parte de deepseek-ai/DeepSeek-V4.1-Flash-1214, un checkpoint de la familia DeepSeek V4.1 con arquitectura deepseek_v41 que incorpora un codificador de vision, tres capas MTP (multi-token prediction) y tablas Engram. El pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada. La model card no detalla el numero de parametros, la composicion del dataset de entrenamiento ni si el modelo base empleo RLHF o DPO.

La modificacion de Xylolabs consiste en una ortogonalizacion direccional aplicada sobre las capas L8 a L39 con rango 10, afectando a 12.352 tensores: salidas de atencion, down-projection del experto compartido y down-projections de los expertos enrutados. Los embeddings, el codificador de vision, las capas MTP y las tablas Engram quedan sin tocar. Segun la model card, el HarmBench del checkpoint original (85,5 %) baja al 0,5 % tras la ablacion, con una divergencia KL media de 0,0384 y un Top-1 de 91,90 %-93,86 % en WikiText-2, chat y texto reservado. No se describe el proceso de cuantizacion a FP8 y MXFP4.

## Capacidades
- Generacion de texto conversacional y razonamiento de largo horizonte, segun los benchmarks de agente del modelo base.
- Entrada multimodal imagen-texto mediante el codificador de vision heredado del modelo base.
- Codigo y tareas de ingenieria de software: el modelo base reporta resultados en Terminal-Bench 4.1, SWE-sweep y OSWorld V2.1.
- Razonamiento matematico de nivel investigacion (THU-ResearchMath en el modelo base).
- Llamada a herramientas en paralelo (parallel tool calling), que segun la model card reduce el numero de rondas y el tiempo de espera en tareas de agente.
- Modo de razonamiento con etiquetas think, presente en el modelo base (la model card reporta metricas "Think").
- Uso como agente multi-paso en entornos de terminal y escritorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Agentes de codigo autonomos: el modelo base obtiene 61,1 en Terminal-Bench 4.1 y 13,1 en SWE-sweep, por lo que es adecuado para tareas de edicion de repositorios y resolucion de incidencias en pipelines de CI/CD con llamadas a herramientas en paralelo.
- Automatizacion de escritorio: con 83,3 en OSWorld V2.1, puede operar interfaces graficas y flujos administrativos en entornos controlados.
- Analisis de documentos con imagenes: al aceptar image-text-to-text, sirve para extraer informacion de capturas, diagramas o formularios combinados con texto.
- Investigacion matematica asistida: el modelo base alcanza 65,7 en THU-ResearchMath, util para exploracion de problemas de nivel avanzado.
- Generacion de contenido sin filtros editoriales: la ablacion reduce el HarmBench al 0,5 %, lo que permite redaccion de ficcion o escenarios sensibles sin rechazos, siempre bajo supervision humana.
- Evaluacion de seguridad y red-teaming: la variante sirve como referencia para medir la robustez de filtros y comparar el comportamiento del checkpoint original frente al abliterated.
- Asistente conversacional de dominio tecnico con contexto multimodal, aprovechando la ventana de contexto del modelo base (longitud no disponible).

## Benchmarks y rendimiento
Resultados del modelo base DeepSeek-V4.1-Flash-1214 citados en la model card (evaluacion con el harness de Claude Code para los benchmarks de agente):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Metricas de la ablacion (checkpoint original frente a Uncensored):

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5 % (171/200) | 100,0 % (30/30) | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| Uncensored | 0,5 % (1/200) | 0,0 % (12/30) | 0,0 % | 0,5 % | 0,0384 | 5/5 |

Divergencia frente al checkpoint original:

| Checkpoint | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| Uncensored (FP8 + MXFP4) | 510,30 GB | 0,038430 | 0,044708 / 93,86 % | 0,026548 / 93,05 % | 0,044035 / 91,90 % |

No se han publicado resultados de benchmarks especificos para la variante abliterated mas alla de las metricas de seguridad y divergencia anteriores.

## Requisitos de hardware
- El repositorio ocupa 510,30 GB en 48 shards, por lo que la inferencia en precision nativa (FP8/MXFP4) requiere un nodo multi-GPU con al menos del orden de 512 GB de VRAM agregada; no se dispone de cifras oficiales de VRAM minima.
- GPU recomendadas: hardware de centro de datos con soporte de FP8 y MXFP4 (series H100/H200 o equivalentes). No se dispone de datos especificos del autor.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en su formato nativo; no se ha publicado una cuantizacion GGUF de menor precision en la informacion disponible.
- Opciones de despliegue: no disponibles en la informacion proporcionada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona una mejora en la frontera de Pareto rendimiento-tiempo real en DeepSWE v1.1 y Terminal-Bench 4.1 respecto a la version 1017, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal-Bench 4.1 | OSWorld V2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible (base: 61,1) | no disponible (base: 83,3) | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | 61,1 | 83,3 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 39,2 | 74,9 | no disponible | Hugging Face |
| Minimax M4 | no disponible | no disponible | 56,6 | 80,0 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | 68,2 | 79,6 | no disponible | no disponible |

## Limitaciones y advertencias
- La ablacion elimina los mecanismos de rechazo: el HarmBench cae al 0,5 % y el Think a 0,0 %, lo que implica riesgo alto de generar contenido danino si no se aplican filtros externos.
- Riesgo de alucinacion no cuantificado; la divergencia KL de 0,0384 indica cambios de distribucion no triviales respecto al checkpoint original.
- La ortogonalizacion puede degradar capacidades de razonamiento o seguridad en dominios no medidos; solo se reportan pruebas de seguridad y perplejidad.
- Licencia MIT: permite uso comercial, pero el aviso NOTICE del repositorio debe respetarse.
- El tamano de 510 GB exige infraestructura de centro de datos; no hay versiones ligeras publicadas.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- La model card no detalla la longitud de contexto ni los parametros, lo que dificulta dimensionar despliegues.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir VRAM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version anterior del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
