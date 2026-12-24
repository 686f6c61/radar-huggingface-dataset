# sl-hapy/Salist-Pocket-2B-litert-lm

## Resumen

Salist-Pocket-2B-litert-lm es una distribucion optimizada para LiteRT-LM (ejecucion en dispositivo) del modelo multimodal Salist-Pocket-2B, desarrollado por Salist Labs (sl-hapy) y orientado a dispositivos moviles. El modelo cubre la tarea image-text-to-text, con capacidades declaradas de vision, tool calling y razonamiento con etiquetas think, y enfasis en persian (farsi) junto con ingles. El repositorio pesa 27,7 GB y los metadatos del Hub registran 1.881.825.088 parametros de pesos completos (aproximadamente 1,88 mil millones), lo que concuerda con la denominacion "2B" del nombre.

Su relevancia actual radica en el nicho que ocupa: modelos pequenos (sub-2B) con vision, tool calling y modo de razonamiento pensados para ejecutarse localmente en movil mediante LiteRT-LM, con soporte nativo de persian, un idioma poco cubierto por los modelos open weights de esta escala. La libreria declarada es gguf y el pipeline es image-text-to-text. La ficha no aporta informacion sobre arquitectura interna, datos de entrenamiento ni longitud de contexto, por lo que esas especificaciones se marcan como no disponibles en este documento.

El modelo se publico el 13 de diciembre de 2026 y se actualizo el 23 de diciembre de 2026; acumula 5205 descargas y 0 likes en el Hub. La licencia es Polyform Strict 1.0.0, no una licencia open source aprobada por la OSI, hecho que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag de pipeline es image-text-to-text; el tag de libreria es gguf y el de ejecucion es litert-lm) |
| Parametros totales | 1.881.825.088 (segun metadatos de pesos completos del Hub) |
| Parametros activos | no disponible (no consta que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo declara libreria gguf y formato LiteRT-LM, sin detallar niveles de cuantizacion) |
| Idiomas soportados | persian (fa) e ingles (en) |
| Licencia | Polyform Strict 1.0.0 (etiqueta "other" en el Hub) |
| Formato de pesos | GGUF y LiteRT-LM (tags de libreria y ejecucion); safetensors no consta |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna (transformer denso, MoE, hibrido u otra), el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La unica informacion estructural disponible proviene de los metadatos del Hub: pipeline image-text-to-text, libreria gguf, formato de ejecucion LiteRT-LM para on-device y un recuento de 1.881.825.088 parametros de pesos completos. Los tags confirman capacidades de vision, tool calling, razonamiento con etiquetas think y despliegue movil/en dispositivo.

Como innovacion destacable en la informacion disponible figura la integracion con LiteRT-LM, el runtime de Google para ejecutar modelos de lenguaje en dispositivos, que condiciona el empaquetado del modelo hacia moviles. El autor referencia un dataset propio de evaluacion, sl-hapy/salist-persian-benchmarks, asi que la intencion declarada es medir rendimiento en persian; sin embargo, no se detalla ni el entrenamiento ni los resultados.

## Capacidades

- Generacion de texto conversacional (tag conversational) en persian e ingles.
- Comprension de imagenes: el pipeline es image-text-to-text, con tag vision y multimodal.
- Tool calling / function calling: declarado en los tags del repositorio.
- Razonamiento con modo think: el repositorio incluye el tag thinking; la model card no describe su funcionamiento ni los formatos de prompt.
- Ejecucion en dispositivo (on-device) y movil mediante LiteRT-LM, con empaquetado GGUF.
- No hay declaracion de capacidades de audio, agentes multi-paso, matematicas avanzadas ni generacion de codigo en la informacion disponible.

## Casos de uso

- Asistente movil en persian sin conexion: el modelo esta empaquetado para LiteRT-LM y orientado a movil, de modo que puede integrarse en una aplicacion nativa para responder en farsi con latencia local y sin enviar datos a la nube.
- Extraccion de informacion de fotos en aplicaciones de consumo: al soportar image-text-to-text, puede describir o responder preguntas sobre una imagen capturada con la camara del telefono y devolver texto en persian o ingles.
- Automatizacion con herramientas en el dispositivo: el soporte de tool calling permite que una app movil encadene llamadas a funciones locales (calendario, contactos, ubicacion) a partir de texto e imagen.
- Razonamiento previo a la respuesta en tareas de asistencia: el modo think declarado puede usarse para generar una traza de razonamiento antes de contestar en tareas de clasificacion, resumen o问答 sobre documentos cortos, aunque no se especifica la longitud de contexto.
- Prototipado con LiteRT-LM en Android o Linux embebido: el formato de ejecucion esta pensado para integrarse en pipelines de aplicaciones moviles, facilitando pruebas de concepto de modelos multimodales pequenos.
- Evaluacion de cobertura de persian mediante el dataset sl-hapy/salist-persian-benchmarks: investigadores interesados en lenguas de bajos recursos pueden usar el modelo junto con ese dataset como referencia reproducible.
- Uso educativo de vision por computador: por su tamano (~1,88B parametros) es viable para demostraciones en dispositivos modestos, como clasificacion de imagenes y preguntas visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia un dataset de evaluacion propio (sl-hapy/salist-persian-benchmarks), pero la ficha no incluye cifras comparables (MMLU, HumanEval, GSM8K u otros) ni resultados de referencia en persian o vision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se detallan niveles de cuantizacion. Como referencia orientativa, un modelo de ~1,88B parametros en FP16 ocupa unos 3,8 GB de pesos, y en cuantizaciones de 4-8 bits del orden de 1-2 GB, pero son estimaciones genericas y no cifras publicadas por el autor.
- GPU recomendadas: no disponible. El destino declarado es moviles y ejecucion en dispositivo mediante LiteRT-LM, no GPUs de servidor.
- Cabida en GPU de consumo: no confirmada por el autor; por tamano, es plausible en tarjetas de 8 GB o superiores, pero no hay datos publicados.
- Opciones de despliegue: LiteRT-LM (runtime declarado), empaquetado GGUF. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| Salist-Pocket-2B-litert-lm | 1,88B | no disponible | Si (vision) | fa, en | Polyform Strict 1.0.0 | LiteRT-LM, on-device, tool calling, think |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos en la informacion proporcionada |

No se dispone de informacion fiable en la fuente para comparar con otros modelos de la misma categoria (modelos multimodales sub-2B para movil con soporte de persian), por lo que no se ofrecen cifras de terceros.

## Limitaciones y advertencias

- Licencia Polyform Strict 1.0.0: no es una licencia open source aprobada; prohibe usos comerciales y de competicion segun los terminos del archivo LICENSE, lo que limita su despliegue en produccion sin autorizacion del titular.
- Cobertura linguistica restringida a persian e ingles; no consta soporte para castellano ni otros idiomas.
- Contexto y cuantizacion no publicados: complica estimar costes de memoria y capacidad para tareas de contexto largo.
- Riesgo de alucinacion: inherente a modelos pequenos (~1,88B) en tareas multimodales y de razonamiento; no hay evaluaciones publicadas que lo acoten.
- Sesgos: no se ha divulgado informacion sobre datos de entrenamiento ni evaluaciones de sesgo; cabe esperar los sesgos propios de los corpus en persian e ingles usados en entrenamiento.
- Modo "think": puede incrementar el consumo de tokens y la latencia en dispositivo; no se documenta el formato de prompt ni la parada de la traza.
- Compatibilidad: el paquete esta orientado a LiteRT-LM; el uso fuera de ese runtime y del formato GGUF no esta garantizado.
- El repositorio ocupa 27,7 GB, muy superior a lo que sugiere un modelo de ~1,88B parametros; no se explica en la informacion disponible el motivo (posibles variantes o ficheros adicionales).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sl-hapy/Salist-Pocket-2B-litert-lm
- README en ingles: https://huggingface.co/sl-hapy/Salist-Pocket-2B/blob/main/README_EN.md
- Dataset de benchmarks: https://huggingface.co/datasets/sl-hapy/salist-persian-benchmarks
- Repositorio GitHub: https://github.com/sl-HapY/salist-pocket
- Space demo: https://huggingface.co/spaces/sl-hapy/Salist-Pocket
- Web del autor: https://salist.ir
- Canal de Telegram: https://t.me/salistai
- Apoyo financiero (Daramet): https://daramet.com/salist
