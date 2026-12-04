# sambal/WellLogLLM-7B-GGUF

## Resumen

WellLogLLM-7B-GGUF es la distribucion en formato GGUF del modelo WellLogLLM-7B, un modelo de lenguaje especializado en la interpretacion de registros de pozo (well logs) para petrofisica. Lo desarrolla Sambal Shikhar y colaboradores de la Universidad Mohamed bin Zayed de Inteligencia Artificial (MBZUAI) junto con Inception42, y se construye mediante post-entrenamiento sobre K2-Horizon-7B del Institute of Foundation Models. Esta version GGUF la publica el usuario sambal para su uso con Ollama y llama.cpp, permitiendo ejecucion en equipos sin GPU dedicada.

El modelo resuelve un problema de nicho: la interpretacion automatica de datos de subsuelo (registros de pozo) que tradicionalmente requiere expertos en petrofisica. WellLogLLM esta disenado para operar dentro de PetroHarness, un arnes agentico que lee un pozo mediante la herramienta Petrophys y solicita al modelo la interpretacion de los hallazgos. El modelo incorpora un modo de razonamiento explicito (etiquetas think) con control de esfuerzo mediante el parametro `reasoning_effort`.

Con 8.999.178.240 parametros reales (aproximadamente 9B, pese al nombre comercial "7B") y una ventana de contexto de 65.536 tokens requerida por el arnes, el modelo se distribuye en cinco cuantizaciones GGUF con metricas de divergencia KL frente al BF16 original. Es relevante para investigadores y desarrolladores que necesiten desplegar interpretacion de registros de pozo en entornos locales, con licencia CC BY 4.0 y pesos derivados de una base Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de K2-Horizon-7B; detalles de atencion no disponibles) |
| Parametros totales | 8.999.178.240 (aprox. 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (contexto requerido por PetroHarness; cache de 147.456 bytes por token) |
| Tipos de cuantizacion | Q8_0 (por defecto), Q6_K, Q5_K_M, Q4_K_M, BF16 |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (tokenizer y chat template bajo Apache 2.0, heredados de K2-Horizon) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de K2-Horizon-7B del Institute of Foundation Models (MBZUAI), liberada bajo Apache 2.0. Sobre esa base, WellLogLLM-7B se obtiene mediante post-entrenamiento orientado a la interpretacion de registros de pozo. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque se citan datos de GeoLink bajo la Norwegian Licence for Open Government Data como fuente de datos de entrenamiento (los creditos completos estan en la pagina del modelo base).

El modelo emplea un modo de razonamiento explicito delimitado por etiquetas think, con un parametro `reasoning_effort` en la plantilla de chat que admite los valores `high` (por defecto), `medium` y `low`. El muestreo recomendado es temperatura 1.0 y top-p 0.95. Los archivos GGUF se generaron a partir de la revision `da64f50f` (BF16) de WellLogLLM-7B, verificada por SHA-256, usando `convert_hf_to_gguf.py` de llama.cpp (commit `15fcfc7`) y `llama-quantize` sin importance matrix; los pesos no se modifican de otro modo.

## Capacidades

- Generacion de texto especializada en interpretacion de registros de pozo (well logs) y petrofisica.
- Razonamiento explicito con modo think y control de esfuerzo (`reasoning_effort`: high, medium, low).
- Integracion con el arnes agentico PetroHarness, que orquesta la lectura del pozo mediante la herramienta Petrophys.
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion local en CPU o GPU mediante Ollama y llama.cpp, incluida aceleracion Metal en Apple silicon.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling generico, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Interpretacion asistida de registros de pozo en exploracion petrolifera: el modelo, dentro de PetroHarness, recibe los datos leidos por Petrophys y genera una interpretacion petrofisica; su contexto de 65.536 tokens permite procesar intervalos largos de registro en una sola pasada.
- Despliegue en portatiles de campo sin GPU: la cuantizacion Q4_K_M (5,59 GB) permite ejecutar el modelo en equipos modestos con Ollama, util para geologos que trabajan en emplazamientos remotos sin infraestructura de servidor.
- Analisis por lotes de multiples pozos: mediante llama-server con contexto de 65.536 tokens y cuantizacion Q8_0, se pueden procesar varios pozos en pipeline para generar informes preliminares que un petrofisico revisa despues.
- Formacion y docencia en petrofisica: el modo de razonamiento con `reasoning_effort` alto permite mostrar el proceso de interpretacion paso a paso a estudiantes, usando la cuantizacion Q5_K_M (6,47 GB) en equipos de aula.
- Prototipado de agentes de dominio cientifico: al integrarse en PetroHarness, sirve como base para desarrollar flujos agenticos que combinen lectura de datos, razonamiento y generacion de informes tecnicos.
- Investigacion en modelos de dominio especializado: la disponibilidad de cinco cuantizaciones con metricas de divergencia KL documentadas facilita estudios de degradacion por cuantizacion en tareas cientificas, comparando Q8_0 (KL 0,0061) frente a Q4_K_M (KL 0,1032).
- Auditoria y revision de interpretaciones existentes: el modelo puede contrastar interpretaciones previas de un pozo con los datos crudos, gracias a su contexto largo y a su entrenamiento especifico en el dominio.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye metricas de fidelidad de cuantizacion frente al BF16, medidas con `llama-perplexity --kl-divergence` sobre 57.344 tokens de la documentacion de PetroHarness en fragmentos de 2.048 tokens:

| Archivo | Cuantizacion | Tamano | Divergencia KL media vs BF16 | Mismo token top que BF16 |
|---|---|---|---|---|
| `WellLogLLM-7B-Q8_0.gguf` | Q8_0 (por defecto) | 9,57 GB | 0,0061 | 97,4% |
| `WellLogLLM-7B-Q6_K.gguf` | Q6_K | 7,39 GB | 0,0235 | 94,5% |
| `WellLogLLM-7B-Q5_K_M.gguf` | Q5_K_M | 6,47 GB | 0,0416 | 92,2% |
| `WellLogLLM-7B-Q4_K_M.gguf` | Q4_K_M | 5,59 GB | 0,1032 | 87,0% |
| `WellLogLLM-7B-BF16.gguf` | BF16 | 18,01 GB | 0 | 100% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere unos 5,59 GB de pesos; Q8_0 unos 9,57 GB; BF16 unos 18,01 GB. A esto se suma la cache de contexto, que ocupa 147.456 bytes por token (unos 9,7 GB a 65.536 tokens), por lo que el contexto completo exige memoria adicional considerable.
- GPU recomendadas: no se especifican en la model card. Por tamano, una RTX 4090 (24 GB) puede alojar Q8_0 mas contexto parcial; A100 o H100 permiten contexto completo con holgura.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB para cuantizaciones bajas con contexto reducido; Q4_K_M (5,59 GB) es la opcion mas accesible.
- Opciones de despliegue: Ollama (version 0.40.4 o superior, con `ollama run hf.co/sambal/WellLogLLM-7B-GGUF:Q8_0`), llama.cpp (`llama-server -hf sambal/WellLogLLM-7B-GGUF:Q8_0 -c 65536 --jinja`) y PetroHarness (`pip install petroharness; petroharness --launch-ui`).
- Aceleracion: Metal en Apple silicon mediante Ollama y llama.cpp; ejecucion en CPU sin GPU tambien soportada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| WellLogLLM-7B-GGUF | 8,99B | 65.536 | Petrofisica / well logs | CC BY 4.0 | GGUF |
| WellLogLLM-3.7B-GGUF | no disponible (aprox. 3,7B por el nombre) | no disponible | Petrofisica / well logs | no disponible en esta ficha | GGUF |
| K2-Horizon-7B (modelo base) | no disponible | no disponible | Proposito general | Apache 2.0 | safetensors |

La comparativa con modelos de proposito general de tamano similar no esta disponible en la informacion proporcionada; la unica alternativa documentada directamente es el modelo menor WellLogLLM-3.7B-GGUF, que es el predeterminado en PetroHarness.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta post-entrenado para interpretacion de registros de pozo; su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al de modelos de proposito general.
- Riesgo de alucinacion: como todo LLM, puede generar interpretaciones petrofisicas plausibles pero incorrectas; la model card no documenta tasas de error ni validacion experta por tarea.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no especificados; no se garantiza un rendimiento multilingue equilibrado.
- Contexto: el arnes requiere 65.536 tokens, lo que implica una cache de unos 9,7 GB adicionales; con contextos menores el comportamiento puede degradarse respecto al diseno previsto.
- Licencia: CC BY 4.0 permite uso comercial con atribucion; el tokenizer y la plantilla de chat heredados de K2-Horizon permanecen bajo Apache 2.0, con aviso de copyright incluido en `LICENSE-APACHE-2.0`. Los datos de GeoLink estan bajo la Norwegian Licence for Open Government Data, con creditos en la pagina del modelo base.
- Dependencia de PetroHarness: el flujo recomendado asume el arnes y la herramienta Petrophys; el uso aislado del modelo no esta validado en la model card.
- Cuantizacion: Q4_K_M pierde fidelidad notable (KL 0,1032, 87,0% de coincidencia de token top) frente a Q8_0 (KL 0,0061, 97,4%); para interpretacion critica conviene Q8_0 o superior.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/sambal/WellLogLLM-7B-GGUF
- Modelo base: https://huggingface.co/sambal/WellLogLLM-7B
- Modelo menor: https://huggingface.co/sambal/WellLogLLM-3.7B-GGUF
- K2-Horizon-7B (IFM, MBZUAI): https://huggingface.co/IFM/K2-Horizon-7B
- PetroHarness: https://welllogbench.com/petroharness/
- Documentacion de instalacion de PetroHarness: https://welllogbench.com/petroharness/docs/install.html
- Ollama: https://ollama.com/download
