# renatoschust/agentmujo-qwen3.5-9b-bos-2026-11-05

## Resumen

agentmujo-qwen3.5-9b-bos es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario renatoschust dentro del proyecto AgentMujo. Su objetivo es especializar un modelo de 9.000 millones de parametros en tareas de texto, RAG y programacion para el ecosistema linguistico BCMS (bosnio, croata, serbio), partiendo de un modelo base ya ajustado para bosnio. El adaptador se entreno en el supercomputador LUMI-G con una GPU AMD MI250X durante algo mas de 15 horas.

El modelo resuelve el problema de adaptar un LLM generalista a un dominio linguistico y de tareas concreto mediante un ajuste ligero (LoRA con rango 64 y alpha 128), lo que permite distribuir un adaptador de apenas 2,6 GB en lugar de los pesos completos del modelo base. La relevancia actual radica en su enfoque de transparencia radical: la model card documenta explicitamente los fallos medidos, incluyendo un rendimiento nulo en tool calling, y advierte que no es apto para produccion en ese ambito.

La ficha se basa unicamente en la informacion publicada en Hugging Face y en la model card del autor. No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de especificaciones completas del modelo base Qwen3.5-9B, por lo que muchos campos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-9B) con adaptador LoRA |
| Parametros totales | 9.000 millones (modelo base); el adaptador LoRA no especifica numero de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (longitud de contexto nativa del base: no disponible) |
| Tipos de cuantizacion | No disponible para este adaptador; existe una variante GGUF publicada por el mismo autor |
| Idiomas soportados | Bosnio (bs), croata (hr), serbio (sr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA: adapter_model.safetensors), configuracion PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parametros. El ajuste se realizo mediante LoRA con rango 64 y alpha 128 en precision bf16, durante 1 epoca y 2.042 pasos, con una longitud maxima de secuencia de 2.048 tokens. El entrenamiento se ejecuto en LUMI-G sobre una GPU AMD MI250X (entorno ROCm) entre el 4 y el 5 de noviembre de 2026, con una duracion de 15 horas y 23 minutos.

El conjunto de datos, denominado joint_v0.43, contiene 91.533 filas de entrenamiento y 5.085 de validacion, con componentes de bosnio core, conocimiento, RAG, function calling, terminal agentico, programacion y seguridad. La perdida de entrenamiento final fue de 0,6174 y la de validacion de 1,1529 sobre 200 filas, con una precision media por token del 76,18 %. Destaca negativamente la composicion del dataset en lo relativo a tool calling: solo 276 filas (0,3 %) contienen llamadas a herramientas, y ninguna de ellas corresponde a las herramientas reales del runtime GAMA, lo que explica el fracaso medido en esa capacidad.

## Capacidades

- Generacion de texto conversacional en bosnio, croata, serbio e ingles.
- Recuperacion aumentada (RAG) sobre conocimiento del dominio BCMS, segun la composicion del dataset de entrenamiento.
- Generacion de codigo, con datos de programacion incluidos en el corpus de entrenamiento.
- Razonamiento de multiples pasos limitado, derivado del modelo base.
- Soporte de tool calling: tecnicamente presente en el formato, pero con rendimiento medido nulo (ver limitaciones).
- Capacidades multilingues restringidas al eje BCMS mas ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Generacion de texto en bosnio, croata y serbio: el adaptador esta especializado en el dominio linguistico BCMS y puede emplearse para redactar, resumir o reformular contenido en esas lenguas con mayor adecuacion que el modelo base generico.
- Sistemas de RAG documental: el corpus de entrenamiento incluye datos de recuperacion, por lo que el adaptador puede integrarse en pipelines que respondan preguntas sobre documentacion interna en lenguas BCMS.
- Asistencia a la programacion en entornos locales: al incluir datos de codigo, puede emplearse como autocompletado o generador de fragmentos en editores, siempre con revision humana.
- Traduccion y adaptacion de contenido entre ingles y lenguas BCMS: util para localizacion de material tecnico o comercial en la region.
- Filtrado y clasificacion de seguridad de contenido: el dataset incluye un componente de seguridad que puede aprovecharse para tareas de moderacion en bosnio.
- Prototipado e investigacion academica: al ser un adaptador ligero de 2,6 GB con licencia Apache-2.0, resulta adecuado para experimentos de ajuste e investigacion en NLP de lenguas eslavas del sur.
- Base para un futuro reentrenamiento de tool calling: el autor planea una version v2 con esquemas de herramientas corregidos; esta version puede servir como punto de partida.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la evaluacion interna del autor sobre el conjunto de validacion y a la prueba de tool calling con el runtime GAMA.

| Metrica | Resultado |
|---|---|
| train_loss | 0,6174 |
| eval_loss (200 filas) | 1,1529 |
| mean_token_accuracy | 76,18 % |
| tool_acc (63 tareas GAMA) | 0,0 % |
| args_acc (63 tareas GAMA) | 3,7 % |
| parse_rate (63 tareas GAMA) | 49,2 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor menciona un benchmark de GUI grounding (ScreenSpot-Pro, 85,71 %) y evidencias de acciones firmadas (gama-mandate), pero corresponden a otras lineas del proyecto y no a este adaptador concreto.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA (2,6 GB) se carga junto con el modelo base de 9.000 millones de parametros. En bf16, el modelo base requiere aproximadamente 18 GB de VRAM; en cuantizacion de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: AMD MI250X (utilizada en el entrenamiento), NVIDIA A100 o H100 para inferencia en bf16; RTX 4090 (24 GB) suficiente para bf16.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070.
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte de adaptadores LoRA), llama.cpp u Ollama mediante la variante GGUF publicada por el mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| agentmujo-qwen3.5-9b-bos | 9.000 M (base) + LoRA | 2.048 en entrenamiento | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9.000 M | no disponible | no disponible | Hugging Face |
| Qwen3.5-9B-BOS-Q8-NonThinking | 9.000 M | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Tool calling no funcional: el autor mide tool_acc de 0,0 % y args_acc de 3,7 % sobre 63 tareas del runtime GAMA, con una tasa de parseo del 49,2 %. No es apto para produccion en ese ambito.
- Sobre-rechazo: el modelo tiende a rechazar peticiones benignas, segun la propia model card.
- Sesgos conocidos: no documentados por el autor; el corpus esta centrado en el dominio BCMS y puede infrarrepresentar otras variedades linguisticas.
- Riesgo de alucinacion: no cuantificado; como todo LLM de 9.000 millones de parametros, es susceptible de generar contenido incorrecto, especialmente en tareas de conocimiento factual.
- Limitacion de contexto: el entrenamiento se realizo con 2.048 tokens, lo que puede degradar el rendimiento en conversaciones o documentos mas largos.
- Cobertura linguistica restringida: bosnio, croata, serbio e ingles; no se garantiza un comportamiento adecuado en otras lenguas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones propias que deben verificarse.
- Fecha de creacion futura (2026-11-05): la model card y los metadatos indican fechas posteriores a la fecha actual de consulta; debe tratarse como informacion no verificable de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-2026-11-05
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base bosnio: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Variante GGUF: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-gguf
- Variante LoRA: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-lora
- Modelo VL relacionado: https://huggingface.co/renatoschust/agentmujo-qwen3-vl-30b-a3b-lora
- Benchmark CUA (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- Repositorio CUA: https://github.com/gamai-io/cua
- Evidencia gama-mandate: https://doi.org/10.5281/zenodo.24732646
