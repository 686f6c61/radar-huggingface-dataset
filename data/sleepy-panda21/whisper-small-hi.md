# sleepy-panda21/whisper-small-hi

## Resumen

Whisper Small Hi - AdiAce4u es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-small, especializado en transcripcion de audio en hindi. Lo desarrolla el usuario sleepy-panda21 a partir del checkpoint base de OpenAI y se entrena sobre el split de hindi del dataset Google FLEURS. El resultado es un modelo de la familia Whisper con arquitectura encoder-decoder transformer, pensado exclusivamente para ASR en hindi.

El modelo resuelve el problema de la transcripcion de voz a texto en hindi con un tamano contenido: 241.734.912 parametros totales, lo que lo situa en la gama "small" de Whisper y lo hace viable en hardware modesto. Su relevancia practica es limitada por tratarse de un experimento personal con cero descargas y cero likes en el momento de la consulta, pero sirve como referencia de ajuste fino de Whisper sobre FLEURS hindi con un WER declarado de 26,72 en el conjunto de test.

La licencia Apache 2.0 permite uso comercial y modificacion, aunque la model card apenas documenta usos previstos, limitaciones o composicion del dataset de entrenamiento mas alla de los hiperparametros. Es, por tanto, un artefacto util para experimentacion y para comparar con otros ajustes de Whisper en hindi, no un modelo listo para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper opera sobre ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de openai/whisper-small: un encoder-decoder transformer con atencion estandar, entrenado originalmente por OpenAI para transcripcion y traduccion multilingue. El ajuste fino se realiza sobre el checkpoint base y se especializa en hindi mediante entrenamiento supervisado sobre el dataset Google FLEURS (configuracion hi).

Los hiperparametros declarados en la model card son: learning rate de 1e-05, batch de entrenamiento efectivo de 32 (batch 8 con 4 pasos de acumulacion de gradientes), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 100 pasos de calentamiento, semilla 42 y 1000 pasos totales de entrenamiento con precision mixta nativa (AMP). No se documenta el numero de tokens de audio procesados, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un ajuste de ASR supervisado). Tampoco se describe ninguna innovacion tecnica adicional mas alla del ajuste fino estandar con la libreria Transformers.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hindi: transcripcion de audio a texto.
- Generacion de transcripciones con marcas de tiempo a nivel de segmento (capacidad heredada de Whisper, aunque no se documenta explicitamente en la model card).
- Procesamiento de audio de hasta 30 segundos por ventana, con concatenacion para audios mas largos mediante chunking.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingue limitada al hindi; el resto de idiomas del modelo base no se han validado tras el ajuste.
- No dispone de modo de razonamiento (thinking mode), vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y entrevistas en hindi: el modelo convierte grabaciones de voz en texto para actas o busquedas posteriores, aprovechando su especializacion en el idioma y su tamano reducido para ejecucion en servidor modesto.
- Subtitulado automatico de contenido audiovisual en hindi: integrable en pipelines que segmentan el audio en ventanas de 30 segundos y concatenan las transcripciones resultantes.
- Analisis de encuestas o llamadas de atencion al cliente en hindi: permite convertir grabaciones en texto para analitica de sentimiento o extraccion de temas, siempre con revision humana por el WER del 26,72.
- Prototipado de asistentes de voz en hindi: sirve como componente ASR en un pipeline con un LLM posterior para respuestas, en fases de prueba de concepto.
- Investigacion en ASR de bajo recurso: util como linea base ajustada sobre FLEURS hindi para comparar estrategias de fine-tuning de Whisper.
- Generacion de datasets de texto a partir de audio en hindi: transcripcion masiva para construir corpus etiquetados, con curacion manual posterior.
- Accesibilidad: conversion de contenido hablado en hindi a texto para personas con discapacidad auditiva, en entornos controlados y con validacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| Google FLEURS (config hi, split test) | WER | 26,7181 |
| Conjunto de validacion (entrenamiento) | Loss | 0,3979 |
| Conjunto de validacion (entrenamiento) | WER | 26,7181 |

Evolucion durante el entrenamiento (segun la model card):

| Paso | Epoca | Validation loss | WER |
|---|---|---|---|
| 250 | 3,38 | 0,2585 | 28,2702 |
| 500 | 6,76 | 0,2948 | 27,1476 |
| 750 | 10,14 | 0,3624 | 26,9426 |
| 1000 | 13,52 | 0,3979 | 26,7181 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (241,7 M de parametros) mas overhead de activaciones y buffers de audio.
- En fp16 o bf16, el modelo ocupa alrededor de 0,5 GB de VRAM, holgadamente dentro de cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, T4, L4, A100 y H100. En CPU tambien es viable para lotes pequenos.
- Opciones de despliegue: transformers con pipeline de automatic-speech-recognition, endpoints compatibles (el tag endpoints_compatible esta presente), y exportacion a otros runtimes no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idioma | Licencia | WER declarado |
|---|---|---|---|---|---|
| sleepy-panda21/whisper-small-hi | 241,7 M | ventanas de 30 s | hindi | Apache 2.0 | 26,72 (FLEURS hi) |
| openai/whisper-small | 241,7 M | ventanas de 30 s | multilingue | Apache 2.0 | no disponible en esta ficha |
| openai/whisper-medium | 769 M | ventanas de 30 s | multilingue | Apache 2.0 | no disponible en esta ficha |
| openai/whisper-large-v3 | 1550 M | ventanas de 30 s | multilingue | Apache 2.0 | no disponible en esta ficha |

La comparativa se limita a la familia Whisper porque no se dispone de datos de benchmarks de otros modelos ASR en hindi en la informacion proporcionada. El ajuste fino no aporta mejoras verificables frente al modelo base sin una evaluacion independiente.

## Limitaciones y advertencias

- El WER del 26,72 en FLEURS hindi es elevado para produccion; implica que aproximadamente una de cada cuatro palabras se transcribe incorrectamente en ese conjunto.
- El modelo solo se ha evaluado y ajustado para hindi; su comportamiento en otros idiomas no esta documentado y probablemente degrade respecto al modelo base.
- Riesgo de alucinacion en pasajes de audio con ruido, silencios largos o habla no hindi, comportamiento conocido en la familia Whisper.
- La model card no documenta sesgos, composicion del dataset ni caracteristicas demograficas de los hablantes, por lo que no se puede evaluar el sesgo de forma rigurosa.
- No hay informacion sobre el rendimiento en audio de mas de 30 segundos sin chunking manual.
- La licencia Apache 2.0 permite uso comercial, pero la falta de documentacion y validacion desaconseja su uso en produccion sin una evaluacion propia sobre el dominio objetivo.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- Fechas de creacion y actualizacion del repositorio (2026) posteriores a la version de Transformers declarada (5.27.1), lo que conviene verificar antes de confiar en la reproducibilidad del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sleepy-panda21/whisper-small-hi
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper de Whisper (Radford et al.): https://arxiv.org/abs/2212.04356
- Repositorio de Whisper en OpenAI: https://github.com/openai/whisper
