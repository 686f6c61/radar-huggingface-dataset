# radimitrov/Ornith-1.5-35B-A3B-Q4_K_M-GGUF

## Resumen

Ornith-1.5-35B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por ornith-ai como parte de la familia Ornith-1.5. Se trata de un modelo de 35.505.251.456 parametros totales que activa aproximadamente 3B parametros por token, lo que lo situa en la categoria de modelos MoE de tamano medio con un coste de inferencia reducido. Segun la model card, extiende Ornith-1.0 (construido sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training adicionales) ampliando el bucle de auto-mejora para optimizar conjuntamente la generacion de tareas, la construccion de scaffolds y los rollouts de soluciones mediante aprendizaje por refuerzo.

El modelo se distribuye en este repositorio como una copia sin modificar de dos ficheros del repositorio oficial `ornith-ai/Ornith-1.5-35B-A3B-GGUF`: el fichero cuantizado `Ornith-1.5-35B-Q4_K_M.gguf` y el proyector multimodal `mmproj-Ornith-1.5-35B-BF16.gguf`. La presencia del fichero mmproj indica soporte de vision. El repositorio tiene un tamano de 22,6 GB y esta publicado bajo licencia MIT.

La relevancia de este modelo radica en su relacion rendimiento/coste: con solo ~3B parametros activos por token, la model card afirma que supera a Qwen3.6-35B-A3B en todos los benchmarks de codigo y agenticos, y a modelos densos como Gemma-4-31B y Muse-Glimmer-30B por amplios margenes en codificacion agentica. La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de descargas o likes indican que se trata de una publicacion muy reciente y practicamente sin traccion en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun la model card; detalles de capas y atencion no disponibles |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizacion Q4_K_M); mmproj en BF16 |

## Arquitectura y entrenamiento

La model card describe Ornith-1.5 como una evolucion de Ornith-1.0, que a su vez se desarrollo sobre Qwen3.5 y Gemma4 mediante preentrenamiento continuado, mid-training y post-training adicionales. La innovacion principal de la version 1.5 es la ampliacion del bucle de auto-mejora: en lugar de depender de un conjunto fijo de tareas curadas por humanos y de harnesses disenados manualmente, el modelo genera continuamente nuevas tareas de entrenamiento, descubre estrategias efectivas para resolverlas y mejora la politica mediante aprendizaje por refuerzo. Este proceso optimiza conjuntamente la generacion de tareas, la construccion de scaffolds y los rollouts de soluciones.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas especificas como RLHF o DPO mas alla del bucle de RL descrito. Tampoco se detallan innovaciones de atencion (atencion lineal, decodificacion especulativa) ni la configuracion exacta de expertos (numero de expertos, top-k de enrutamiento). La arquitectura MoE con ~3B parametros activos sobre 35,5B totales implica una relacion de activacion de aproximadamente el 8,5 %.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el repositorio).
- Codificacion y tareas de ingenieria de software: la model card reporta resultados en Terminal-Bench 2.1 y SWE-bench Verified.
- Razonamiento agentico multi-paso: evaluado con harnesses como Terminus-2 y Claude Code.
- Capacidades multimodales (vision): el repositorio incluye un proyector multimodal `mmproj-Ornith-1.5-35B-BF16.gguf`, lo que indica soporte de entrada de imagenes.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque las evaluaciones agenticas sugieren capacidad de interaccion con herramientas.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (thinking): no confirmado en la informacion proporcionada.

## Casos de uso

- Agente de codificacion autonoma: el modelo puede operar en entornos de terminal y resolver tareas de reparacion de bugs en repositorios reales, como refleja su resultado de 79 en SWE-bench Verified. Adecuado para pipelines de CI/CD donde se requiera parchear codigo automaticamente.
- Automatizacion de tareas de linea de comandos: con 67,8 en Terminal-Bench 2.1 (Terminus-2), puede emplearse como agente que ejecuta y verifica comandos en entornos sandbox.
- Asistente de desarrollo integrado en IDE: su bajo numero de parametros activos (~3B) permite servir el modelo Q4_K_M con latencia reducida en hardware moderado, integrandolo en asistentes de autocompletado y refactorizacion.
- Analisis de capturas de pantalla o diagramas tecnicos: gracias al proyector multimodal incluido, puede procesar imagenes junto con texto para tareas de documentacion tecnica o interpretacion de interfaces.
- Prototipado rapido de agentes con herramientas: el modelo puede integrarse en frameworks de agentes que requieran razonamiento multi-paso y planificacion, dado su rendimiento en benchmarks agenticos.
- Despliegue en infraestructura limitada: al ser un MoE con ~3B activos y estar cuantizado en Q4_K_M (22,6 GB de repo), permite servir un modelo de 35B totales en una sola GPU de gama alta de consumo, algo inviable con modelos densos de ese tamano.

## Benchmarks y rendimiento

Resultados publicados en la model card (familia Ornith-1.5):

| Benchmark | Ornith-1.5-35B-A3B | Ornith-1.0-35B-A3B | Qwen3.6-35B-A3B | Gemma-4-31B | Muse-Glimmer-30B | Qwen3.5-397B |
|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 (Terminus-2) | 67,8 | 64,2 | 52,5 | 42,1 | 51,7 | 53,5 |
| Terminal-Bench 2.1 (Claude Code) | 68,5 | 62,8 | 49,2 | - | - | 48,6 |
| SWE-bench Verified | 79 | 75,6 | 73,4 | 52 | - | - |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de conocimiento general o matematicas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa aproximadamente 22 GB (tamano del repo 22,6 GB incluyendo el mmproj BF16); se necesita algo mas de esa cifra para el contexto y overhead del runtime, por lo que se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para el Q4_K_M; A100 40/80 GB o H100 para mayor contexto y throughput; multiples GPU para servir en paralelo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) con contexto limitado; en GPUs de 16 GB no cabe el Q4_K_M completo.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI si se dispone de pesos en safetensors (no incluidos en este repositorio); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles. El caracter MoE con ~3B activos deberia ofrecer un throughput notablemente superior al de un denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B | 35,5B | ~3B | no disponible | 79 | MIT | GGUF en HF |
| Qwen3.6-35B-A3B | 35B (MoE) | ~3B | no disponible | 73,4 | no disponible | no disponible |
| Gemma-4-31B | 31B (denso) | 31B | no disponible | 52 | no disponible | no disponible |
| Muse-Glimmer-30B | 30B (denso) | 30B | no disponible | no disponible | no disponible | no disponible |

Segun la model card, Ornith-1.5-35B-A3B supera a Qwen3.6-35B-A3B en todos los benchmarks de codigo y agenticos evaluados, y a Gemma-4-31B y Muse-Glimmer-30B por amplios margenes en codificacion agentica. Los datos de contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3.5 y Gemma4, podria heredar sesgos de sus preentrenamientos, pero no se confirma.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de proposito general, es esperable en tareas de conocimiento factual, aunque no hay evaluaciones publicadas al respecto.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica y los idiomas soportados no estan documentados; el uso en castellano no esta verificado.
- Licencia: MIT, lo que permite uso comercial sin restricciones adicionales segun los terminos de dicha licencia; conviene revisar el fichero LICENSE del repositorio oficial.
- Caveat de produccion: este repositorio es una copia no oficial de dos ficheros del repositorio de ornith-ai; para pesos completos o safetensors debe acudirse al repositorio original. El modelo tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- Los benchmarks proceden de la propia model card del autor y no se han verificado de forma independiente.
- El soporte de tool calling y de modo thinking no esta confirmado explicitamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/radimitrov/Ornith-1.5-35B-A3B-Q4_K_M-GGUF
- Repositorio oficial GGUF: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Repositorio oficial del modelo: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Licencia: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE
- Blog de Ornith: https://ornith.ai/ornith_1_5.html
- Blog alternativo citado en la model card: https://deep-reinforce.com/ornith.html
