# portal-daf-yomi/whisper-large-v3-turbo

## Resumen

Whisper large-v3-turbo fine-tuneado por portal-daf-yomi para el reconocimiento automatico del habla (ASR) en hebreo, especializado en el estudio del Talmud (Daf Yomi). El modelo parte de ivrit-ai/whisper-large-v3-turbo, que a su vez es un ajuste del Whisper large-v3-turbo de OpenAI sobre hebreo, y anade un segundo fine-tuning orientado al vocabulario y las particularidades acusticas del texto talmudico: terminologia aramea, citas biblicas, nombres de tratados y formulas de discusion rabinica. El resultado es un modelo de 808,9 millones de parametros con arquitectura encoder-decoder transformer y ventana de contexto de audio de 30 segundos por segmento, que hereda del original.

El modelo resuelve un problema muy concreto: la transcripcion automatica de clases y grabaciones de Daf Yomi, donde los ASR genericos cometen errores sistematicos en terminos tecnicos hebreos y arameos. Es relevante porque el corpus de audio de estudio talmudico es enorme y practicamente no estaba cubierto por modelos ASR especializados. El acceso esta restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones del autor antes de descargar los pesos.

La ficha se basa en la informacion publica disponible en la model card y en los metadatos del repositorio. No se han publicado resultados de benchmarks ni detalles completos del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana estandar de Whisper); contexto de texto de 448 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion a 8 y 4 bits mediante herramientas externas) |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | ivrit-ai/whisper-large-v3-turbo |
| Tamano del repositorio | 3,2 GB |
| Acceso | restringido (gated): requiere aceptar condiciones en Hugging Face |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de ivrit-ai/whisper-large-v3-turbo, que conserva la arquitectura encoder-decoder de Whisper con atencion por bloques y la decodificacion autoregresiva multitarea (transcripcion, traduccion, deteccion de idioma y marcas de tiempo). Whisper large-v3-turbo reduce el decoder respecto a large-v3 (4 capas de decoder frente a 32) manteniendo el encoder, lo que baja el coste de inferencia aproximadamente a la mitad con una perdida de calidad pequena en la mayoria de idiomas. El modelo resultante tiene 808,9 millones de parametros.

El entrenamiento especifico se realizo sobre el dataset portal-daf-yomi/portal-daf-yomi-whisper-talmud-dataset, referenciado en los metadatos del repositorio. No se dispone en la informacion proporcionada del numero de horas de audio, la composicion exacta del corpus, ni de si se aplicaron tecnicas de aumento de datos, RLHF o decodificacion especulativa. Tampoco se documentan hiperparametros de entrenamiento ni la estrategia de congelacion de capas. La especializacion declarada es el dominio talmudico en hebreo, con vocabulario arameo y terminologia rabinica.

## Capacidades

- Transcripcion de voz a texto en hebreo, con especializacion en discurso academico y religioso (clases de Talmud, Daf Yomi).
- Reconocimiento de terminologia talmudica y aramea, nombres de tratados, citas biblicas y formulas de discusion rabinica.
- Generacion de marcas de tiempo por segmento, heredadas de la arquitectura Whisper.
- Deteccion de idioma y tareas multitarea propias de Whisper (transcripcion y traduccion al ingles), aunque el fine-tuning esta orientado a transcripcion en hebreo.
- Procesamiento de audio de hasta 30 segundos por segmento; para grabaciones largas es necesario segmentar y encadenar.
- Integracion con el pipeline automatic-speech-recognition de transformers y con endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, vision ni audio multimodal mas alla del ASR.

## Casos de uso

- Transcripcion de clases de Daf Yomi: el modelo convierte grabaciones de shiurim (clases) en texto hebreo con terminologia talmudica correcta, lo que facilita la indexacion y busqueda posterior en archivos de audio de horas de duracion.
- Generacion de subtitulos para plataformas de estudio judio: se segmenta el audio en ventanas de 30 segundos y se generan subtitulos con marcas de tiempo, utiles para portales de divulgacion talmudica.
- Busqueda semantica en archivos de audio religiosos: al transcribir con vocabulario especializado, los embeddings de texto resultantes permiten recuperar fragmentos por termino, tratado o comentarista.
- Investigacion academica sobre discurso rabinico: permite construir corpus textuales a partir de grabaciones para analisis linguistico del hebreo y el arameo talmudico.
- Accesibilidad para personas con discapacidad auditiva: transcripcion de contenido educativo religioso en hebreo con mayor fidelidad terminologica que un ASR generico.
- Archivado y preservacion digital: conversion masiva de cintas y archivos de audio historicos de estudio talmudico a texto buscable, con revision humana posterior.
- Asistentes de estudio con recuperacion aumentada: combinado con un LLM, el texto transcrito alimenta un RAG que responde preguntas sobre el contenido de las clases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate) sobre conjuntos de evaluacion talmudicos ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6-2 GB para los pesos, mas memoria para activaciones y buffers de audio; en la practica, 4-6 GB de VRAM son suficientes para lotes pequenos.
- En cuantizacion int8: alrededor de 0,8-1 GB de pesos, apto para GPUs de gama media.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas de VRAM en fp16, y en GPUs integradas o CPU con cuantizacion y paciencia.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), vLLM no aplica de forma nativa a ASR, llama.cpp no soporta Whisper de forma directa, faster-whisper y whisper.cpp requieren conversion de pesos, TGI no soporta Whisper, endpoints de Hugging Face compatibles segun los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada; en large-v3-turbo se espera un factor de tiempo real inferior a 1 en GPUs modernas, pero no hay mediciones publicadas para este fine-tuning.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| portal-daf-yomi/whisper-large-v3-turbo | 808,9 M | 30 s por segmento | hebreo | cc-by-4.0 | restringido (gated) |
| ivrit-ai/whisper-large-v3-turbo | 808,9 M | 30 s por segmento | hebreo | no disponible en la informacion proporcionada | publico (segun el repositorio base) |
| openai/whisper-large-v3-turbo | 809 M | 30 s por segmento | multilingue (99 idiomas) | MIT (modelo original de OpenAI) | publico |
| openai/whisper-large-v3 | 1.550 M | 30 s por segmento | multilingue | MIT | publico |

El modelo se diferencia de ivrit-ai/whisper-large-v3-turbo por el fine-tuning adicional sobre el corpus talmudico, y de los modelos de OpenAI por su especializacion en hebreo y terminologia rabinica, a costa de perder cobertura multilingue general. No se dispone de comparaciones de WER entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones del autor en Hugging Face antes de descargar los pesos, lo que puede limitar la reproducibilidad y el despliegue automatizado.
- Especializacion estrecha: el fine-tuning esta orientado a hebreo talmudico; su rendimiento en hebreo coloquial, otros registros o cualquier otro idioma puede degradarse respecto al modelo base.
- Ventana de audio de 30 segundos: las grabaciones largas requieren segmentacion y encadenamiento, con riesgo de errores en las fronteras entre segmentos.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible en silencios, ruido o audio de baja calidad, especialmente en pasajes con musica o habla superpuesta.
- Sesgos: el corpus de entrenamiento esta centrado en un registro religioso y academico concreto; el vocabulario y las construcciones fuera de ese dominio pueden transcribirse de forma sesgada.
- Sin benchmarks publicados: no hay metricas de WER que permitan estimar la calidad real frente al modelo base ni frente a alternativas.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base ivrit-ai y del original de OpenAI (MIT) para cumplir con todas las obligaciones de atribucion.
- Sin documentacion de entrenamiento: no se detallan horas de audio, composicion del dataset ni hiperparametros, lo que dificulta evaluar la cobertura y los sesgos del fine-tuning.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/portal-daf-yomi/whisper-large-v3-turbo
- Modelo base: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/portal-daf-yomi/portal-daf-yomi-whisper-talmud-dataset
- Whisper large-v3-turbo de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de Whisper en GitHub: https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
