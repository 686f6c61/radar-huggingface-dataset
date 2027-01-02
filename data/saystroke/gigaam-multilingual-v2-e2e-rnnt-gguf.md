# Saystroke/gigaam-multilingual-v2-e2e-rnnt-gguf

## Resumen

GigaAM Multilingual v2 E2E-RNN-T es una cuantización en formato GGUF del modelo de reconocimiento automático del habla (ASR) ai-sage/GigaAM-Multilingual-v2, publicada por el usuario Saystroke para su uso con el motor transcribe.cpp. Se trata de un modelo end-to-end basado en RNN-T (Recurrent Neural Network Transducer) con 776 millones de parámetros, capaz de transcribir audio en 21 idiomas (ruso, inglés, kazajo, kirguís, uzbeko, bielorruso, francés, español, vasco, georgiano, armenio, rumano, turcomano, azerbaiyano, tayiko, alemán, italiano, neerlandés, polaco, portugués y tártaro) y de generar marcas de tiempo.

La relevancia de esta publicación radica en que permite ejecutar un modelo ASR multilingüe de calidad competitiva de forma completamente local, sin depender de servicios en la nube, gracias a la cuantización Q8_0 (827,5 MB en disco) y al runtime transcribe.cpp. El modelo base procede de ai-sage (Sber) y la conversión a GGUF fue realizada originalmente por handy-computer; Saystroke la redistribuye sin cambios bajo licencia MIT.

El modelo está pensado para la transcripción de grabaciones una vez finalizadas ("transcription after recording"), y su perfil de errores es especialmente bajo en idiomas europeos y del espacio postsoviético, con excepciones notables como el uzbeko (28,9 % WER en FLEURS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E2E RNN-T (Recurrent Neural Network Transducer) |
| Parametros totales | 776.083.099 (~776 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base ai-sage/GigaAM-Multilingual-v2) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura end-to-end RNN-T, un esquema transducer que combina un encoder acústico, un predictor (red de predicción lingüística) y una red conjunta que produce la distribución sobre el vocabulario de salida sin necesidad de un modelo de lenguaje externo ni de alineamiento forzado. Esta arquitectura permite transcribir audio de forma directa y, además, emitir marcas de tiempo, capacidad que la model card declara explícitamente ("Features: timestamps").

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en ASR). Tampoco se documentan innovaciones técnicas adicionales más allá del propio esquema RNN-T y del soporte multilingüe de 21 idiomas. El modelo base es ai-sage/GigaAM-Multilingual-v2; la versión aquí descrita es una conversión a GGUF Q8_0 realizada por handy-computer y redistribuida sin cambios por Saystroke.

## Capacidades

- Reconocimiento automático del habla (ASR) end-to-end en 21 idiomas, con especial cobertura de lenguas eslavas, túrquicas y del Cáucaso, además de las principales lenguas europeas.
- Generación de marcas de tiempo (timestamps) junto con la transcripción.
- Transcripción de grabaciones completas ("transcription after recording"), orientada a audio ya almacenado más que a streaming de baja latencia.
- Inferencia 100 % local mediante transcribe.cpp, sin llamadas a servicios externos.
- Ejecución dentro de la aplicación Saystroke (flujo: Models → buscar el modelo → Download → Use).
- Soporte multilingüe con códigos de idioma explícitos para los 21 idiomas listados.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas almacenadas: el modelo procesa el audio grabado una vez finalizada la reunión y devuelve texto con marcas de tiempo, lo que facilita la generación de actas y la localización de fragmentos concretos en la grabación.
- Subtitulado de vídeo en varios idiomas: gracias a las marcas de tiempo y a su cobertura de 21 idiomas (incluido español con 2,93 % WER en FLEURS), puede generar subtítulos sincronizados para contenido en ruso, inglés, francés, alemán, italiano, portugués o español.
- Investigación cualitativa y periodismo: transcripción local de entrevistas en lenguas minoritarias o de la región postsoviética (kazajo, kirguís, georgiano, armenio, tártaro) sin enviar datos sensibles a la nube.
- Archivística y digitalización de fondos orales: procesamiento por lotes de grabaciones históricas o de archivo, con marcas de tiempo que permiten indexar el contenido y enlazar fragmentos con documentos.
- Aplicaciones de privacidad por diseño: al ejecutarse con transcribe.cpp en el equipo del usuario, es adecuado para entornos sanitarios, legales o corporativos donde el audio no puede salir de la infraestructura propia.
- Herramientas de accesibilidad: generación de transcripciones y subtítulos para vídeos educativos o institucionales en varios idiomas europeos con un único modelo de 827,5 MB en disco.
- Integración en pipelines de análisis de audio: al ser un GGUF consumible por transcribe.cpp, puede incrustarse en scripts que conviertan grabaciones a texto estructurado con timestamps para su posterior análisis.

## Benchmarks y rendimiento

Los datos de WER que aparecen a continuación proceden de mediciones upstream para esta cuantización, publicadas por handy-computer y reproducidas por Saystroke, que indica no haberlas reproducido de forma independiente. Menor WER es mejor.

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,96 % |
| FLEURS · ru | 4,03 % |
| FLEURS · en | 4,52 % |
| FLEURS · kk | 4,79 % |
| FLEURS · ky | 5,9 % |
| FLEURS · uz | 28,9 % |
| FLEURS · be | 4,43 % |
| FLEURS · fr | 4,36 % |
| FLEURS · es | 2,93 % |
| FLEURS · ka | 6,51 % |
| FLEURS · hy | 4,5 % |
| FLEURS · ro | 4,22 % |
| FLEURS · az | 6,67 % |
| FLEURS · tg | 8,0 % |
| FLEURS · de | 3,87 % |
| FLEURS · it | 2,04 % |
| FLEURS · nl | 4,58 % |
| FLEURS · pl | 4,64 % |
| FLEURS · pt | 4,44 % |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos ASR, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q8_0 ocupa 827,5 MB en disco; hay que añadir memoria para el motor transcribe.cpp y los buffers de audio, por lo que un presupuesto realista ronda 1,5–2 GB de RAM.
- GPU recomendadas: no disponible (la model card no especifica GPU concretas; el modelo está pensado para ejecución local en CPU mediante transcribe.cpp).
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por tamaño, el modelo cabe holgadamente en cualquier GPU de consumo con más de 2 GB de VRAM si el runtime la aprovecha, pero no se documenta soporte GPU.
- Opciones de despliegue: transcribe.cpp (runtime declarado) y la aplicación Saystroke; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos frente a otros modelos ASR (como Whisper large-v3, MMS o SeamlessM4T) en parámetros, contexto, rendimiento o disponibilidad. Los únicos datos de referencia son los WER de la tabla anterior, sin valores de modelos alternativos para contrastar.

| Modelo | Parametros | Contexto | Rendimiento (WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM Multilingual v2 E2E-RNN-T (GGUF Q8_0) | 776 M | no disponible | 1,96 % LibriSpeech test-clean; 2,93 % FLEURS es; 4,03 % FLEURS ru | MIT | Hugging Face (Saystroke) |
| Modelos ASR alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad muy desigual entre idiomas: el uzbeko alcanza un 28,9 % de WER en FLEURS, frente a valores por debajo del 5 % en la mayoría de lenguas europeas; no es recomendable para producción en uzbeko sin una evaluación propia.
- Las métricas de WER provienen de mediciones upstream del conversor y Saystroke declara no haberlas reproducido de forma independiente.
- No se documentan datos sobre sesgos por acento, género, edad o dominio; el rendimiento en audio ruidoso, con solapamiento de hablantes o con jerga técnica no está caracterizado.
- Riesgo de alucinación típico de los modelos ASR: en segmentos ininteligibles o con música puede generar texto plausible pero incorrecto; conviene validar en el dominio de uso.
- Orientado a transcripción de grabaciones completas, no a streaming de baja latencia; no hay datos de latencia publicados.
- La licencia del modelo base ai-sage/GigaAM-Multilingual-v2 puede ser distinta de la MIT de la aplicación Saystroke; la model card advierte de que el modelo tiene su propia licencia, separada de la de la app. Antes de un uso comercial conviene verificar la licencia del modelo base.
- La model card no documenta el mecanismo de selección de idioma ni si el modelo detecta el idioma automáticamente; los 21 códigos de idioma se listan como soportados, pero no se detalla su uso.
- El modelo de Saystroke tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2027-01-01; se trata de una redistribución reciente sin validación comunitaria.
- Requiere el runtime transcribe.cpp o la aplicación Saystroke; no es directamente compatible con ecosistemas como llama.cpp, vLLM u Ollama según la información disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Saystroke/gigaam-multilingual-v2-e2e-rnnt-gguf
- Descarga directa del GGUF Q8_0: https://huggingface.co/Saystroke/gigaam-multilingual-v2-e2e-rnnt-gguf/resolve/main/gigaam-multilingual-v2-e2e-rnnt-Q8_0.gguf?download=true
- Licencia en el repo: https://huggingface.co/Saystroke/gigaam-multilingual-v2-e2e-rnnt-gguf/blob/main/LICENSE
- Créditos en el repo: https://huggingface.co/Saystroke/gigaam-multilingual-v2-e2e-rnnt-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Conversión GGUF original de handy-computer: https://huggingface.co/handy-computer/gigaam-multilingual-v2-e2e-rnnt-gguf/blob/900498822f139362454a97a487a9e9778ca57b01/README.md
- Perfil del autor en Hugging Face: https://huggingface.co/Saystroke
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
