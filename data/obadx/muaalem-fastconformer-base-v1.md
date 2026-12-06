# obadx/muaalem-fastconformer-base-v1

## Resumen

muaalem-fastconformer-base-v1 es un modelo de reconocimiento automatico del habla (ASR) especializado en la evaluacion de la recitacion del Coran (tajwid), desarrollado por el usuario obadx y publicado en Hugging Face. Se trata de un fine-tuning de una arquitectura FastConformer cache-aware, disenada para inferencia en streaming, lo que permite procesar audio de forma incremental con un estado de cache persistente entre fragmentos. El modelo tiene 110.179.670 parametros y se distribuye en formato safetensors, con soporte adicional para exportacion a TFLite y LiteRT.

El modelo no es un ASR generico: su salida no es texto transcrito, sino una prediccion de error fonetico (PER, phoneme error rate) sobre una serie de reglas de recitacion coranica, como ghonna, qalqla, safeer, tafkheem/taqeeq, shidda/rakhawa, istitala, itbaq, tafashie, tikraar y la distincion de hamza, yaa o yim. Esto lo convierte en una herramienta de evaluacion automatica para estudiantes y profesores de tajwid, no en un transcriptor de uso general.

Es relevante ahora porque combina una arquitectura de streaming eficiente con una tarea muy especializada y con metricas de evaluacion publicadas por el autor, lo que permite medir su comportamiento en cada regla de recitacion de forma independiente. La model card esta generada automaticamente por el Trainer y contiene poca documentacion descriptiva, por lo que gran parte de los datos de entrenamiento y del uso previsto no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware (streaming) |
| Parametros totales | 110.179.670 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y exportaciones TFLite/LiteRT) |
| Idiomas soportados | arabe (recitacion coranica); no disponible lista formal |
| Licencia | qml-1.0 (license: other, con LICENSE propio) |
| Formato de pesos | safetensors, TFLite, LiteRT |
| Tamano del repo | 1.0 GB |
| Descargas | 13 |
| Likes | 0 |
| Creado | 2026-09-01 |
| Actualizado | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer, una variante de Conformer optimizada para ASR que reduce el coste computacional mediante downsampling de la secuencia de entrada y atencion por bloques. La etiqueta "cache-aware" indica que la atencion mantiene una cache de estados pasados, lo que habilita inferencia en streaming con latencia acotada y sin necesidad de reprocesar todo el audio. El modelo se ha fine-tuneado a partir de un checkpoint base no identificado en la model card (el campo de modelo base aparece vacio).

El entrenamiento se realizo con AdamW (betas 0.9 y 0.999, epsilon 1e-08), learning rate 1e-4, scheduler coseno, batch de entrenamiento de 4, batch de evaluacion de 32, semilla 10 y 15 epocas. El conjunto de datos de entrenamiento no esta documentado ("None dataset" en la model card). El modelo declara metricas de PER por regla de tajwid, lo que sugiere una cabeza de clasificacion multitarea sobre representaciones foneticas, aunque la model card no detalla la funcion de perdida ni la composicion del dataset. No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Evaluacion de recitacion coranica: predice tasas de error fonetico por regla de tajwid (ghonna, qalqla, safeer, tafkheem/taqeeq, shidda/rakhawa, istitala, itbaq, tafashie, tikraar).
- Deteccion de errores de pronunciacion: distingue hamza, yaa y yim, y mide la calidad de la articulacion.
- Inferencia en streaming: la variante cache-aware permite procesar audio en tiempo real por fragmentos.
- Exportacion a TFLite y LiteRT: orientado a despliegue en dispositivos moviles y entornos embebidos.
- Procesamiento de audio en arabe: el modelo esta especializado en el arabe de la recitacion coranica.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso; el modelo es un clasificador/estimador de errores, no un modelo generativo.

## Casos de uso

- Evaluacion automatica de estudiantes de tajwid: el modelo procesa una grabacion de recitacion y devuelve el PER por regla, permitiendo al profesor identificar que reglas necesitan refuerzo sin escuchar la grabacion completa.
- Aplicaciones moviles de aprendizaje del Coran: gracias a la exportacion a TFLite/LiteRT y a la arquitectura cache-aware, puede ejecutarse en dispositivos con recursos limitados y dar retroalimentacion en tiempo real mientras el usuario recita.
- Plataformas de correccion de recitacion en linea: integrado en un servicio de streaming, evalua fragmentos de audio conforme llegan y genera un informe de errores por regla.
- Investigacion en fonetica arabe: las metricas por regla (ghonna, qalqla, etc.) permiten estudiar patrones de error en corpus de recitacion y comparar escuelas de recitacion.
- Herramientas de autoevaluacion para memorizadores del Coran (huffaz): el modelo puede senalar errores de pronunciacion que el oido humano no detecta de forma consistente, como la duracion de la ghonna o la intensidad de la qalqla.
- Control de calidad en la produccion de audiolibros coranicos: verificacion automatica de la pronunciacion antes de publicar una grabacion.
- Investigacion en ASR especializado: sirve como punto de partida para fine-tuning en otras variedades de arabe o en otras tareas de evaluacion fonetica.

## Benchmarks y rendimiento

La model card declara resultados en el conjunto de evaluacion, pero el model-index oficial no contiene entradas (`results: []`). Los datos disponibles son las metricas de validacion del autor:

| Metrica | Valor |
|---|---|
| Average PER | 0.8430 |
| Loss | 0.3115 |
| Per Ghonna | 0.8932 |
| Per Hams or Jahr | 0.9602 |
| Per Istitala | 0.8115 |
| Per Itbaq | 1.0 |
| Per Phonemes | 0.0693 |
| Per Qalqla | 0.9862 |
| Per Safeer | 0.9972 |
| Per Shidda or Rakhawa | 0.9966 |
| Per Tafashie | 0.6659 |
| Per Tafkheem or Taqeeq | 0.9323 |
| Per Tikraar | 0.9607 |
| Silence PER | 0.0004 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Los valores de PER cercanos a 1.0 en varias reglas indican una tasa de error muy alta en esas categorias, mientras que el PER fonetico global es bajo (0.0693).

## Requisitos de hardware

- VRAM estimada para inferencia: con 110 millones de parametros, en fp32 ocupa aproximadamente 440 MB; en fp16 unos 220 MB; en int8 unos 110 MB. El repo de 1.0 GB incluye los pesos y exportaciones adicionales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede usar una RTX 3060, RTX 4090, A100 o H100 sin problemas. El modelo es muy ligero.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (libreria declarada), TFLite y LiteRT para movil/embebido. No se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles. La arquitectura cache-aware sugiere latencia baja en streaming, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Existen modelos ASR para arabe (como variantes de Whisper o Wav2Vec2), pero no se han publicado comparaciones directas con este modelo en la informacion disponible.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muaalem-fastconformer-base-v1 | 110 M | no disponible | Evaluacion de tajwid | qml-1.0 | Hugging Face |
| Alternativas ASR para arabe | no disponible | no disponible | Transcripcion | no disponible | no disponible |

## Limitaciones y advertencias

- La model card esta generada automaticamente y carece de documentacion sobre el dataset de entrenamiento, el modelo base y el uso previsto.
- El modelo no es un transcriptor: su salida son metricas de error fonetico por regla de tajwid, no texto.
- Los valores de PER por regla son muy altos en varias categorias (itbaq 1.0, safeer 0.9972, shidda/rakhawa 0.9966), lo que sugiere que la deteccion de esas reglas es poco fiable.
- El PER fonetico global (0.0693) es bajo, pero no se especifica como se calcula ni sobre que conjunto de evaluacion.
- La licencia qml-1.0 es propia ("other") y no se detallan las restricciones de uso comercial; es necesario revisar el archivo LICENSE del repositorio.
- Solo se documenta soporte para arabe y recitacion coranica; no hay informacion sobre otros idiomas o dominios.
- Riesgo de alucinacion: al ser un modelo discriminativo, el riesgo se traduce en falsos positivos o negativos en la deteccion de errores de pronunciacion.
- No se documentan sesgos conocidos, pero el modelo puede estar sesgado hacia las escuelas de recitacion presentes en su dataset de entrenamiento.
- El numero de descargas (13) y likes (0) indica una adopcion muy baja y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/obadx/muaalem-fastconformer-base-v1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
