# valentinenzeakor/fly-Small-24B-2507

## Resumen

fly-Small-24B-2507 es un modelo de audio-texto-a-texto publicado por el usuario valentinenzeakor en Hugging Face, construido como un ajuste fino (finetune) del modelo base mistralai/Mistral-Small-24B-Base-2501. Por su nomenclatura y por el tag "voxtral" que acompania al repositorio, se trata de una adaptacion orientada a la familia Voxtral de Mistral AI, que anade capacidades de entrada de audio (reconocimiento y comprension de habla) sobre el transformer de texto de Mistral Small 3. El modelo cuenta con 24.261.800.960 parametros totales segun los pesos en safetensors y un tamano de repositorio de 97,1 GB.

El modelo resuelve el problema de procesar audio y texto de forma conjunta: transcripcion de voz, comprension de audio y respuesta generativa en un unico modelo de 24B. Esta pensado para tareas de speech-to-text de alta precision y para interacciones de voz, segun se desprende de su pipeline audio-text-to-text. Su relevancia practica es limitada por su escasa difusion (2 descargas y 0 likes en el momento de la consulta) y por el acceso restringido (gated) del repositorio.

La informacion disponible es escasa: no se han publicado detalles propios de entrenamiento, benchmarks ni una model card extendida en la informacion proporcionada. Los datos que se ofrecen a continuacion se basan en los metadatos del repositorio y en la documentacion publica del modelo de referencia (Voxtral Small 24B 2507 de Mistral AI), que debe tratarse como contexto y no como especificacion verificada de este finetune concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral Small 3) con adaptador de audio para entrada de voz; detalles exactos del finetune no disponibles |
| Parametros totales | 24.261.800.960 (24,26B) |
| Parametros activos | no disponible (no es un modelo MoE segun los metadatos) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo incluye pesos safetensors sin cuantizar |
| Idiomas soportados | en, fr, de, es, it, pt, nl, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Mistral Small 3 (transformer decoder-only de 24B) y, segun el tag "voxtral" y el pipeline audio-text-to-text, incorpora un componente de codificacion de audio que permite aceptar entradas de voz ademas de texto. La familia Voxtral de Mistral AI, de la que este repositorio toma su nombre, se describe publicamente como una mejora de Mistral Small 3 que anade capacidades de entrada de audio de ultima generacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de audio, ni sobre si se aplicaron tecnicas de RLHF o DPO en este finetune concreto.

El modelo base declarado es mistralai/Mistral-Small-24B-Base-2501, un modelo de texto preentrenado. El repositorio incluye la referencia al paper arXiv:2507.13264, que corresponde a la publicacion tecnica de la familia Voxtral. No se han publicado en la informacion disponible innovaciones tecnicas especificas de este finetune (como decodificacion especulativa o atencion lineal) mas alla de las heredadas del modelo base.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Mistral Small 3 de 24B.
- Entrada de audio y transcripcion de voz (pipeline audio-text-to-text), orientada a speech-to-text de alta precision.
- Comprension de audio combinada con texto para respuestas generativas.
- Soporte multilingue declarado en ocho idiomas: ingles, frances, aleman, espanol, italiano, portugues, neerlandes e hindi.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para este finetune.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades especiales (modo thinking, vision, audio bidireccional): la entrada de audio esta confirmada por el pipeline; el resto no disponible.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede recibir el audio de una reunion y generar una transcripcion en texto, apoyandose en su componente de audio y en la capacidad de generacion del modelo base de 24B.
- Subtitulado y transcripcion multilingue: con soporte declarado de ocho idiomas, puede emplearse para generar subtitulos en ingles, frances, aleman, espanol, italiano, portugues, neerlandes e hindi a partir de audio.
- Asistentes de voz para atencion al cliente: al combinar entrada de audio y generacion de texto, permite construir interfaces conversacionales por voz sin encadenar un ASR externo y un LLM separado.
- Analisis de grabaciones de contact center: transcripcion y resumen de llamadas para extraer motivos de contacto, sentimiento o acciones de seguimiento.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva, con la ventaja de un unico modelo que transcribe y puede reformular o resumir.
- Documentacion clinica o legal por dictado: transcripcion de dictados y generacion de borradores estructurados, aprovechando el modelo de texto subyacente.
- Busqueda y recuperacion sobre archivos de audio: indexacion de transcripciones generadas por el modelo para su posterior consulta semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este finetune concreto. La documentacion publica del modelo de referencia Voxtral Small 24B 2507 de Mistral AI incluye resultados propios, pero no se dispone de ellos en la informacion proporcionada y no deben atribuirse a este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 48-50 GB solo para pesos, mas memoria para cache KV y activaciones; en la practica se recomienda un minimo de 60-80 GB.
- Cuantizacion a 8 bits: alrededor de 24-26 GB de pesos, viable en una GPU de 40-48 GB (A100 40GB, L40S, A6000).
- Cuantizacion a 4 bits: alrededor de 13-15 GB de pesos, podria caber en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con contexto limitado.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para precision completa y contextos largos; A100 40GB o L40S para 8 bits.
- Despliegue: el repositorio declara la libreria vllm; tambien seria posible servir con TGI si el formato es compatible, y con llama.cpp/Ollama solo si existen conversiones GGUF (no confirmadas).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fly-Small-24B-2507 (este) | 24,26B | no disponible | Si (audio-text-to-text) | apache-2.0 | Gated, 2 descargas |
| mistralai/Voxtral-Small-24B-2507 | 24B (aprox.) | no disponible en la informacion | Si | no disponible en la informacion | Publico en Hugging Face |
| mistralai/Mistral-Small-24B-Base-2501 | 24B (aprox.) | no disponible en la informacion | No (solo texto) | no disponible en la informacion | Publico en Hugging Face |

La comparativa se limita a los modelos de la misma familia identificados en la informacion disponible. No se dispone de datos de rendimiento comparativo (benchmarks) para establecer diferencias cuantitativas entre ellos.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Difusion muy baja (2 descargas, 0 likes) y sin model card extendida: no hay garantias de calidad ni de validacion por parte de la comunidad.
- No se dispone de informacion sobre sesgos, tasa de alucinacion ni evaluaciones de robustez de este finetune.
- Al derivar de un modelo base de texto con adaptacion de audio, el rendimiento en audio puede diferir del modelo de referencia Voxtral de Mistral AI; no debe asumirse equivalencia.
- El soporte de tool calling y de agentes no esta confirmado; conviene validarlo antes de usarlo en produccion.
- La licencia apache-2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base Mistral-Small-24B-Base-2501 y del acceso gated.
- El contexto maximo no esta documentado; planificar despliegues con margen y validar la longitud efectiva.
- El tag de idiomas incluye ocho lenguas, pero no hay evaluacion publicada de calidad por idioma en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/valentinenzeakor/fly-Small-24B-2507
- Modelo de referencia Voxtral Small 24B 2507: https://huggingface.co/mistralai/Voxtral-Small-24B-2507
- Modelo base Mistral Small 24B Base 2501: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Paper arXiv de la familia Voxtral: https://arxiv.org/abs/2507.13264
- Ficha en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-mistral-ai-voxtral-small-24b-2507.html
- Perfil en Weave: https://weaveos.com/models/mistralai--voxtral-small-24b-2507
- Especificacion en GitHub (modelspec): https://github.com/turbobeest/modelspec/blob/main/models/mistral/voxtral-small-24b-2507.md
- Coleccion en Hugging Face: https://huggingface.co/collections/Fabmbot/voxtral-small-24b-2507
