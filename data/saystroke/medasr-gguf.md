# Saystroke/medasr-gguf

## Resumen

Saystroke/medasr-gguf es una conversion al formato GGUF del modelo google/medasr, un sistema de reconocimiento automatico del habla (ASR) especializado en dominio medico desarrollado originalmente por Google. El repositorio lo publica el usuario Saystroke con el objetivo de permitir la ejecucion local de la transcripcion de audio clinico mediante runtimes compatibles con GGUF (llama.cpp, Ollama y similares), algo que el formato original del modelo base no facilita.

El modelo cuenta con aproximadamente 105,3 millones de parametros de pesos completos y esta orientado exclusivamente al ingles ("en"), con una licencia especifica de dominios de IA para la salud (health-ai-developer-foundations) y acceso restringido en el Hub. El repo ocupa unos 0,1 GB, lo que indica cuantizaciones de baja precision pensadas para hardware modesto. Ahora mismo registra 0 descargas y 0 likes, y fue creado el 1 de enero de 2027.

Su relevancia radica en que cubre un nicho concreto: transcripcion de dictado medico y conversaciones clinicas en entornos con requisitos de privacidad, donde desplegar ASR en local (en vez de enviar audio a una API) puede ser un requisito regulatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/medasr; no se detalla en la informacion proporcionada) |
| Parametros totales | 105.316.112 (metadatos completos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF; cuantizaciones concretas no detalladas) |
| Idiomas soportados | Ingles (en) |
| Licencia | health-ai-developer-foundations (acceso restringido / gated) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en los metadatos proporcionados. El pipeline declarado es automatic-speech-recognition y el modelo base es google/medasr, que presumiblemente emplea una arquitectura de tipo encoder-decoder de audio (probablemente basada en conformer o transformer de audio, aunque este dato no se confirma en la informacion disponible). El repo GGUF es una derivacion cuantizada del modelo base: no aporta informacion sobre el entrenamiento original, el numero de horas de audio, la composicion del corpus clinico ni si se aplicaron tecnicas de ajuste como RLHF o adaptacion supervisada.

Tampoco se documentan innovaciones tecnicas especificas del proceso de cuantizacion (metodo de cuantizacion, tolerancias de error, etc.). Todo lo relativo a entrenamiento debe consultarse en la ficha del modelo original google/medasr.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles, orientado a audio de dominio medico (dictado clinico, conversaciones paciente-profesional, notas de voz).
- Transcripcion de audio a texto como tarea principal del pipeline.
- Ejecucion local en runtimes GGUF (llama.cpp, Ollama y derivados), lo que facilita el despliegue en entornos aislados.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision, tool calling, agentes o modo "thinking" en la informacion disponible.
- No se documenta soporte multilingue: unicamente ingles.

## Casos de uso

- Dictado medico en consulta: transcribir notas dictadas por el facultativo a texto para integrarlas en la historia clinica, ejecutando el modelo en local para no enviar audio con datos de paciente a servicios externos.
- Generacion de notas clinicas automaticas: convertir la grabacion de una entrevista medico-paciente en texto sobre el que aplicar despues plantillas o LLM de resumen, manteniendo el audio dentro del perimetro sanitario.
- Documentacion en telemedicina: procesar grabaciones de videoconsultas y obtener transcripciones en ingles para revision posterior o para sistemas de indexacion.
- Entornos con requisitos de privacidad estricta: hospitales o clinicas que exigen que el procesamiento de datos personales de salud ocurra en infraestructura propia; el formato GGUF permite desplegar en servidores on-premise.
- Prototipado para desarrolladores de software sanitario: integrar ASR en aplicaciones de escritorio o embebidas gracias al tamano reducido del repositorio (0,1 GB) y al peso de ~105 M de parametros.
- Transcripcion de audio de investigacion: procesar colecciones de grabaciones clinicas en estudios academicos con pipelines reproducibles y sin coste por llamada a API.
- Asistencia a la accesibilidad en ambito sanitario: conversion de instrucciones verbales de profesionales a texto para pacientes con discapacidad auditiva en entornos que ya operan en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 105,3 M de parametros, las cuantizaciones GGUF de baja precision (por ejemplo, 4-8 bits, aunque la informacion no detalla que variantes incluye el repo de 0,1 GB) deberian ocupar una franja muy reducida, del orden de decenas a unos pocos cientos de megabytes; el dato exacto por variante no esta disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, es previsible que cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superiores) pueda ejecutarlo con holgura, pero esto no se confirma en la ficha del repo.
- Cabe en GPU consumer: si, previsiblemente cualquier GPU consumer con unos pocos GB de VRAM libre, e incluso en CPU; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; no se documenta soporte de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/medasr-gguf | 105,3 M | no disponible | no disponible | health-ai-developer-foundations (gated) | GGUF en HF, acceso restringido |
| google/medasr (base) | no disponible | no disponible | no disponible | no disponible | HF, modelo original |
| Whisper (variantes de tamano similar) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: solo ingles; no apto para audio en castellano ni otros idiomas.
- Dominio: orientado a audio medico; su rendimiento fuera de ese dominio no esta documentado y podria degradarse.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que condiciona su uso en pipelines automatizados.
- Licencia health-ai-developer-foundations: impone condiciones especificas para uso en salud; es imprescindible revisar los terminos antes de cualquier despliegue clinico o comercial.
- Cuantizacion GGUF: al ser una derivacion cuantizada de un modelo base, puede sufrir perdida de precision (WER superior) frente al modelo original; no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinacion en transcripcion: como todo sistema ASR, puede generar texto plausible pero incorrecto, especialmente con ruido, acentos o jerga; en contexto clinico esto es critico y exige revision humana.
- Sin datos de contexto maximo: no se conoce la duracion maxima de audio por inferencia, lo que afecta al diseno de pipelines de audio largo.
- Repo sin traccion: 0 descargas y 0 likes; no hay evidencia de comunidad que haya validado la calidad de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Saystroke/medasr-gguf
- Modelo base: https://huggingface.co/google/medasr (referenciado en los metadatos como base_model)
