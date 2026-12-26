# SCUBALABS/Apodex-1.0-4B-SFT-mlx-4Bit

## Resumen

SCUBALABS/Apodex-1.0-4B-SFT-mlx-4Bit es una cuantizacion en formato MLX de 4 bits del modelo apodex/Apodex-1.0-4B-SFT, publicada por el usuario SCUBALABS. El modelo original pertenece a la familia Apodex, orientada a tareas de agente, investigacion profunda (deep-research) y verificacion, segun las etiquetas declaradas en la model card. La conversion se realizo con mlx-lm 0.31.2 y esta pensada para ejecutarse en hardware Apple Silicon mediante el framework MLX.

El pipeline declarado es text-generation, aunque las etiquetas incluyen image-text-to-text y el campo de arquitectura es qwen3_5, lo que sugiere una base de la familia Qwen 3.5 con soporte multimodal. Solo se declaran dos idiomas (ingles y chino), sin castellano. La licencia es Apache 2.0.

La relevancia de esta publicacion es limitada pero concreta: permite ejecutar un modelo de 4.000 millones de parametros en Mac con cuantizacion de 4 bits (repositorio de 2,4 GB) usando mlx-lm, con 14 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (familia Qwen 3.5), segun el campo de arquitectura; detalles internos no disponibles |
| Parametros totales | 4B (segun el nombre del modelo); recuento no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base apodex/Apodex-1.0-4B-SFT podria admitir otras, no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria transformers en los metadatos; ejecucion con mlx-lm) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento. El campo de arquitectura de los metadatos es qwen3_5, y las etiquetas incluyen image-text-to-text, lo que apunta a un transformer de la familia Qwen 3.5 con capacidad de entrada texto-imagen, aunque la model card no describe la arquitectura ni el pipeline multimodal. El modelo base es apodex/Apodex-1.0-4B-SFT, es decir, una version con ajuste supervisado (SFT) del modelo Apodex-1.0-4B; no se documenta si hubo fases adicionales de RLHF o DPO.

La unica informacion tecnica verificable sobre esta publicacion es el proceso de cuantizacion: conversion a formato MLX con cuantizacion de 4 bits mediante mlx-lm version 0.31.2. No se indican el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta si se usaron etiquetas think.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Orientacion a agentes: las etiquetas agent y deep-research indican entrenamiento o ajuste para tareas de agente e investigacion profunda.
- Verificacion: la etiqueta verification sugiere capacidades de comprobacion o validacion de respuestas.
- Soporte multimodal de entrada texto-imagen: la etiqueta image-text-to-text lo declara, aunque no se detalla su alcance.
- Multilingue limitado a ingles y chino.
- Compatible con endpoints (tag endpoints_compatible) y uso como modelo open source.
- Tool calling y function calling: no disponible (no se menciona en la informacion proporcionada).
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Flujos de investigacion profunda en Mac: el modelo puede ejecutarse en local con mlx-lm y utilizarse como componente de pipelines de deep-research en ingles o chino, aprovechando su ajuste SFT orientado a agentes.
- Verificacion de respuestas en pipelines automaticos: la etiqueta verification sugiere su uso como comprobador de afirmaciones o resultados generados por otros modelos, aunque no hay documentacion de su rendimiento en esta tarea.
- Prototipado de agentes en Apple Silicon: con 2,4 GB de pesos en 4 bits, es adecuado para probar bucles de agente y conversaciones multi-turno en un portatil Mac sin GPU dedicada.
- Atencion al cliente en ingles o chino: modelo conversacional de 4B que cabe en memoria unificada de un Mac, util para asistentes de bajo coste en esos dos idiomas.
- Asistente local con entrada de imagenes: la etiqueta image-text-to-text permite experimentar con descripcion de imagenes o preguntas sobre imagenes, siempre que el tokenizador y el runtime MLX lo soporten.
- Evaluacion y comparacion de cuantizaciones: sirve como referencia para medir la perdida de calidad de la cuantizacion 4-bit MLX frente al modelo base apodex/Apodex-1.0-4B-SFT en tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 2,4 GB en pesos de 4 bits; la inferencia requiere aproximadamente esa cifra mas la cache KV, que depende de la longitud de contexto (no disponible). Como orientacion, entre 3 y 5 GB de memoria unificada para contextos moderados.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4), dado que el formato es MLX. No se indica compatibilidad con GPU NVIDIA en esta publicacion.
- GPU de consumo: cabe en Mac con 8 GB de memoria unificada o superior, segun el tamano del repositorio.
- Opciones de despliegue: mlx-lm (metodo documentado en la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este repositorio en formato MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SCUBALABS/Apodex-1.0-4B-SFT-mlx-4Bit | 4B (no verificado) | no disponible | MLX 4 bits | Apache 2.0 | Cuantizacion MLX para Apple Silicon |
| apodex/Apodex-1.0-4B-SFT | 4B (no verificado) | no disponible | safetensors | no disponible | Modelo base del anterior |
| Qwen 3.5 de 4B (familia referenciada por la arquitectura) | no disponible | no disponible | safetensors, GGUF | no disponible | Misma familia de arquitectura segun los metadatos |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; los modelos entrenados principalmente en ingles y chino pueden tener sesgos culturales y linguisticos de esos corpus.
- Riesgo de alucinacion: inherente a modelos de 4B; no hay evaluaciones publicadas de fidelidad.
- Cobertura de idiomas: solo ingles y chino; no se declara soporte de castellano, por lo que su uso en espanol no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; conviene revisar la licencia del modelo base apodex/Apodex-1.0-4B-SFT, que no se detalla en la informacion disponible.
- Formato MLX: la cuantizacion 4-bit esta pensada para Apple Silicon; no es directamente portable a otros runtimes sin reconvertir.
- Recuento de parametros sin verificar: el tamano de 4B proviene del nombre del modelo y de los metadatos, no de un recuento confirmado.
- Adopcion muy baja: 14 descargas y 1 like; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Inconsistencia de metadatos: se declara pipeline text-generation pero la etiqueta image-text-to-text sugiere capacidades multimodales no documentadas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/SCUBALABS/Apodex-1.0-4B-SFT-mlx-4Bit
- Modelo base: https://huggingface.co/apodex/Apodex-1.0-4B-SFT
- Repositorio de mlx-lm: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible
