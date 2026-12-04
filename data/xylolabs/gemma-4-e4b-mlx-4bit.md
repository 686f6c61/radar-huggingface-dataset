# Xylolabs/gemma-4-E4B-MLX-4bit

## Resumen

Gemma 4 E4B es un modelo multimodal de Google DeepMind publicado bajo licencia Apache 2.0, disenado para ejecucion en dispositivo (laptops y moviles) dentro de la familia Gemma 4. El repositorio Xylolabs/gemma-4-E4B-MLX-4bit es una conversion comunitaria de los pesos de texto del modelo base a formato MLX con cuantizacion de 4 bits, pensada para su uso con la libreria mlx-lm en hardware Apple Silicon. La conversion omite deliberadamente las torres de vision y audio, por lo que este artefacto concreto solo procesa texto.

El modelo base emplea una arquitectura Mixture-of-Experts (MoE) con aproximadamente 7.460 millones de parametros totales, de los cuales solo una fraccion se activa por token. Segun la model card upstream, la familia Gemma 4 soporta hasta 256K tokens de contexto en los modelos medianos y 128K en los pequenos, con capacidades multimodales (texto, imagen, video y audio) y mas de 140 idiomas. El modelo incorpora modos de razonamiento configurables mediante etiquetas think y soporte nativo de function calling.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de la familia Gemma 4 en Macs con memoria unificada, con un peso de solo 5,3 GB en 4 bits y una degradacion medida frente a BF16 de 0,0266 de divergencia KL en WikiText-2 y un 93,0 % de acuerdo top-1. Es, por tanto, un artefacto de despliegue local, no un modelo nuevo: hereda las capacidades del base pero renuncia a la multimodalidad y a la fidelidad numerica completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la familia Gemma 4; detalles exactos de capas y expertos no disponibles |
| Parametros totales | 7.463.013.418 (7,46 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens en la guia de hardware del autor; la model card upstream indica 128K para modelos pequenos y 256K para medianos; el valor efectivo de esta conversion no se especifica |
| Tipos de cuantizacion | 4 bits (este repo); 8 bits disponible en repo hermano; GGUF en repo separado |
| Idiomas soportados | no disponible en esta conversion; la familia Gemma 4 declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina variantes densas y MoE. E4B es una de las variantes MoE de menor tamano, con 7,46 B de parametros totales y activacion dispersa por token (el numero exacto de parametros activos no se detalla en la informacion disponible). La familia incorpora soporte nativo del rol system, modos de razonamiento configurables mediante etiquetas think, function calling nativo y procesamiento multimodal de texto, imagen, video y audio; en esta conversion MLX se han eliminado las torres de vision y audio, conservando unicamente los pesos de texto.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, mas alla de que existen variantes preentrenadas e instruidas. La innovacion tecnica relevante de este repositorio es el proceso de conversion y cuantizacion a 4 bits realizado por Xylolabs, que reporta metricas de fidelidad frente a los pesos BF16 originales en formato MLX: divergencia KL de 0,026612 y acuerdo top-1 del 93,049 % en WikiText-2, con 0,022053 y 93,833 % en el conjunto held-out. La version de 8 bits alcanza 0,007654 y 96,127 % respectivamente, lo que situa la perdida de calidad del 4 bits en un rango moderado pero no despreciable.

## Capacidades

- Generacion de texto y razonamiento: el modelo base esta disenado como razonador con modos de pensamiento configurables (etiquetas think).
- Codigo y matematicas: la familia Gemma 4 declara mejoras notables en benchmarks de codigo y capacidades agenticas.
- Function calling nativo: soporte de llamada a herramientas integrado en el modelo base.
- Agentes y razonamiento multi-paso: orientado a flujos agenticos autonomos segun la documentacion upstream.
- Soporte nativo del rol system para conversaciones estructuradas y controlables.
- Multilingue: la familia declara soporte de mas de 140 idiomas, aunque esta conversion no documenta idiomas concretos.
- Multimodalidad: el modelo base procesa imagen, video y audio (audio en E2B, E4B y 12B), pero esta conversion MLX omite las torres de vision y audio, por lo que solo admite entrada de texto.

## Casos de uso

- Asistente local en Mac: ejecucion de un chatbot de texto completamente offline en un Mac mini M4 con 16 GB de memoria unificada, cargando los 5,3 GB de pesos en 4 bits y aprovechando la ventana de 32K tokens indicada por el autor.
- Generacion de codigo en el editor: integracion con mlx-lm para autocompletado y explicacion de fragmentos de codigo, apoyandose en las mejoras de codigo declaradas por la familia Gemma 4 y en el function calling nativo del base.
- Prototipado de agentes con herramientas: uso del soporte de function calling para construir pipelines que consulten APIs locales o ejecuten comandos, con el modelo actuando como planificador en un bucle multi-paso.
- Procesamiento de documentos largos: analisis de contratos, informes o transcripciones de hasta 32K tokens en local, sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Razonamiento asistido con modo thinking: activacion de las etiquetas think para tareas de matematicas o logica donde conviene separar el razonamiento de la respuesta final.
- Educacion y experimentacion: banco de pruebas para investigadores que quieran estudiar el comportamiento de un MoE cuantizado a 4 bits frente a BF16, con metricas de fidelidad ya publicadas por el autor.
- Despliegue en flotas de Macs: estandarizacion de un mismo artefacto de 5,3 GB en estaciones Mac Studio con memoria unificada de 36 a 512 GB, segun la tabla de hardware del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de fidelidad de la cuantizacion frente a los pesos MLX BF16 en WikiText-2:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8 bits | 7,930 GB | 0,007654 | 96,127 % | 0,007133 | 96,196 % | 6/7 |
| MLX 4 bits | 5,282 GB | 0,026612 | 93,049 % | 0,022053 | 93,833 % | 6/7 |

## Requisitos de hardware

- VRAM/memoria estimada: 5,3 GB de pesos en 4 bits; con cache KV para 32K tokens la huella real sera mayor, aunque el autor no la cuantifica.
- Hardware validado por el autor: Mac mini M4 (16 GB y 24 GB), Mac Studio M5 Max (36, 48, 64 y 128 GB), Mac Studio M5 Ultra (96, 256 y 512 GB), todos con contexto de 32K.
- GPU dedicadas: no se documenta soporte para CUDA; el formato MLX esta orientado a Apple Silicon. Para NVIDIA habria que usar el repositorio GGUF del mismo autor.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada desde 16 GB; en el ecosistema NVIDIA requeriria la version GGUF.
- Opciones de despliegue: mlx-lm 0.32.2 (comando mlx_lm.generate), y presumiblemente otras herramientas basadas en MLX; para GGUF, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-MLX-4bit | 7,46 B (MoE) | 32K segun guia del autor | MLX safetensors 4 bits | Apache 2.0 | Solo texto; conversion comunitaria |
| Xylolabs/gemma-4-E4B-MLX-8bit | 7,46 B (MoE) | 32K | MLX safetensors 8 bits | Apache 2.0 | Mayor fidelidad (96,1 % top-1) a costa de 7,93 GB |
| Xylolabs/gemma-4-E4B-GGUF | 7,46 B (MoE) | no disponible | GGUF | Apache 2.0 | Orientado a llama.cpp y ecosistema no-Apple |
| google/gemma-4-E4B | 7,46 B (MoE) | 128K (familia) | safetensors BF16 | Apache 2.0 | Modelo base original con vision y audio |

## Limitaciones y advertencias

- Esta conversion elimina las torres de vision y audio: no es multimodal, a pesar de que el modelo base si lo es.
- La cuantizacion a 4 bits introduce una degradacion medible (93,0 % de acuerdo top-1 frente a BF16 en WikiText-2); para tareas sensibles a la precision conviene valorar la version de 8 bits.
- El contexto practico indicado por el autor es de 32K tokens, inferior a los 128K/256K que declara la familia; no se especifica la causa ni si es una limitacion de memoria o de la conversion.
- No se documentan idiomas soportados en esta conversion concreta; el multilingue de mas de 140 idiomas corresponde a la familia, no a una verificacion de este artefacto.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de factualidad publicadas para esta conversion.
- Sesgos: no se han publicado analisis de sesgo especificos para este repositorio; los del modelo base no se detallan en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el fichero NOTICE del autor, y verificarse las condiciones del modelo base de Google.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es directamente portable a CUDA sin recurrir a la version GGUF.
- Repositorio con muy poca traccion (33 descargas, 0 likes) y creado recientemente; no hay validacion independiente de las metricas del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Version 8 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Version GGUF: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Model card upstream (commit fijado): https://huggingface.co/google/gemma-4-E4B/blob/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd/README.md
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
