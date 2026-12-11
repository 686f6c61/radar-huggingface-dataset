# twmht/cohere-transcribe-2.0-nano-hakka-zh-tw

## Resumen

`twmht/cohere-transcribe-2.0-nano-hakka-zh-tw` es un ajuste fino (finetune) del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0-nano`, publicado por el usuario twmht en Hugging Face. El modelo parte de la arquitectura propietaria de Cohere para ASR (etiquetada como `cohere_asr_v2`) y se ha especializado en la transcripcion de hakka (codigo de idioma `hak`) y chino (`zh`), con un enfasis declarado en el contexto de Taiwan (`zh-tw`). El repositorio tiene un tamano de 0,9 GB y contiene pesos en formato safetensors con 458.871.159 parametros totales.

El modelo resuelve un problema concreto: la mayoria de los sistemas ASR comerciales y open source funcionan bien en mandarin estandar pero degradan su precision en variedades minoritarias como el hakka, hablado por comunidades de Taiwan, Guangdong y la diaspora. Este finetune busca cubrir esa carencia combinando el corpus `twmht/tw-mandarin-hokkien-asr-corpus` con la base multilingue del modelo de Cohere. Es relevante ahora porque el ecosistema ASR open source apenas dispone de modelos especializados en lenguas sinica minoritarias, y este checkpoint se ofrece bajo licencia Apache 2.0.

El acceso al modelo esta restringido (gated): es necesario aceptar las condiciones en la pagina de Hugging Face antes de descargarlo. El repositorio presenta cero descargas y cero likes en el momento de la consulta, lo que indica que se trata de una publicacion reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cohere_asr_v2 (transformer encoder-decoder para ASR, segun la etiqueta del modelo base; detalles internos no disponibles) |
| Parametros totales | 458.871.159 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | hak (hakka), zh (chino, con enfasis zh-tw) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia `cohere_asr_v2` del modelo base `CohereLabs/cohere-transcribe-2.0-nano`, un sistema de reconocimiento automatico del habla de aproximadamente 459 millones de parametros. No se dispone de documentacion publica en la informacion proporcionada sobre el numero de capas, la dimension del modelo, el tipo de atencion ni la estrategia de tokenizacion acustica; la etiqueta indica unicamente la familia arquitectonica y la tarea (`automatic-speech-recognition`).

El entrenamiento consiste en un finetune supervisado sobre el corpus `twmht/tw-mandarin-hokkien-asr-corpus`, que combina material de mandarin, hokkien y presumiblemente hakka de Taiwan. No se especifican en la informacion disponible el volumen de horas de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o aumentacion de datos. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.) mas alla de la propia del modelo base.

## Capacidades

- Transcripcion de voz a texto en hakka y chino (con orientacion a la variante de Taiwan).
- Reconocimiento de habla multilingue dentro del par hak/zh, lo que permite cierta mezcla de codigos en una misma locucion.
- Salida de texto plano alineada con la tarea `automatic-speech-recognition`.
- No se documenta soporte de tool calling ni function calling (no aplicable a un modelo ASR).
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio generativo ni modo thinking.
- Capacidad de traduccion: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de archivos audiovisuales en hakka para archivos de patrimonio cultural: el modelo permite digitalizar entrevistas y grabaciones de tradicion oral de comunidades hakka de Taiwan, un material que los ASR genericos suelen transcribir con alta tasa de error.
- Subtitulado automatico de contenido en chino taiwanes: util para plataformas de video que necesitan subtitulos en `zh-tw` con terminologia y pronunciacion local, aprovechando el finetune sobre el corpus de Taiwan.
- Investigacion linguistica de campo: los linguistas pueden transcribir corpus de habla hakka de forma semiautomatica y revisar manualmente, reduciendo el coste de transcripcion manual de horas de audio.
- Atencion al cliente en comunidades hakka-parlantes: integrable en un pipeline ASR + LLM para atender consultas telefonicas de usuarios que se expresan en hakka o en una mezcla de hakka y mandarin.
- Archivado y busqueda de reuniones: transcripcion de reuniones internas en chino taiwanes para generar indices de busqueda sobre el texto resultante.
- Accesibilidad: generacion de subtitulos en directo para personas con discapacidad auditiva en entornos donde se habla hakka o chino de Taiwan, siempre que la latencia del despliegue lo permita.
- Investigacion comparativa de ASR de bajos recursos: servir de checkpoint de referencia para estudiar el rendimiento de finetunes sobre lenguas minoritarias sinicas frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,9-1,0 GB solo para pesos, mas memoria para activaciones y buffers de audio; en la practica, entre 2 y 4 GB dependiendo de la longitud del audio y del tamano de lote.
- VRAM estimada en cuantizacion INT8: alrededor de 0,5 GB para pesos; no se documentan archivos GGUF oficiales, por lo que la cuantizacion requeriria conversion manual.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; tambien funciona en CPU para audios cortos.
- Cabe holgadamente en GPU consumer con 4 GB o mas de VRAM.
- Opciones de despliegue: al ser un modelo de la familia `cohere_asr_v2`, no se garantiza compatibilidad directa con vLLM, llama.cpp u Ollama; lo mas probable es desplegarlo con la libreria `transformers` de Hugging Face o con un servidor de inferencia compatible con la arquitectura Cohere ASR. La informacion disponible no confirma soporte en TGI ni en motores especificos de ASR.
- Latencia y throughput: no disponibles. Con 459 millones de parametros se espera una latencia baja por segmento de audio, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| twmht/cohere-transcribe-2.0-nano-hakka-zh-tw | 458,9 M | hak, zh | no disponible | Apache 2.0 | Restringido (gated) |
| CohereLabs/cohere-transcribe-2.0-nano (base) | ~459 M | multilingue (segun modelo base) | no disponible | no disponible en esta ficha | no disponible |
| Whisper large-v3 (OpenAI) | 1.550 M | multilingue (99 idiomas) | 30 s por ventana | MIT | Abierto |
| Whisper small (OpenAI) | 244 M | multilingue | 30 s por ventana | MIT | Abierto |

La comparativa con Whisper es orientativa en cuanto a tamano y categoria de tarea, pero no se dispone de datos de rendimiento comparativo entre este finetune y Whisper en hakka o chino taiwanes. El modelo base de Cohere se incluye como referencia directa del punto de partida.

## Limitaciones y advertencias

- El acceso esta restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de la descarga, lo que anade friccion a pipelines automatizados.
- El repositorio tiene cero descargas y cero likes, por lo que no hay evidencia publica de calidad ni validacion por parte de la comunidad.
- No se han publicado metricas de WER/CER en la informacion disponible; no es posible afirmar que supere al modelo base en hakka o zh-tw.
- El entrenamiento se basa en un unico corpus (`twmht/tw-mandarin-hokkien-asr-corpus`), lo que puede introducir sesgos de dominio, de acento y de registro (posiblemente material de Taiwan, con cobertura limitada de otras variedades de hakka).
- Riesgo de alucinacion en ASR: ante audio ruidoso, silencios largos o habla no cubierta, el modelo puede generar texto plausible pero incorrecto.
- Cobertura limitada a dos idiomas; no es un modelo ASR generalista y no deberia usarse fuera de hakka y chino.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Cohere y del corpus de entrenamiento antes de un uso comercial a gran escala.
- No se documentan limitaciones de longitud de audio ni de contexto; se desconoce el maximo de segundos por inferencia.
- La fecha de creacion del repositorio (2026-12-11) y la ausencia de documentacion sugieren un proyecto personal sin mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twmht/cohere-transcribe-2.0-nano-hakka-zh-tw
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset de entrenamiento: https://huggingface.co/datasets/twmht/tw-mandarin-hokkien-asr-corpus
