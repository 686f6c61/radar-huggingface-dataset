# pitcany/VibeVoice-ASR

## Resumen

VibeVoice-ASR es un modelo unificado de reconocimiento automatico del habla (ASR) desarrollado por Microsoft Research, distribuido en Hugging Face a traves del repositorio `pitcany/VibeVoice-ASR`. Su propuesta central es procesar audio de formato largo —hasta 60 minutos— en una sola pasada, dentro de una ventana de 64K tokens, generando transcripciones estructuradas que indican quien habla, cuando lo hace y que dice. Frente a los pipelines clasicos que trocean el audio en segmentos cortos y pierden coherencia global, este modelo mantiene el seguimiento de hablantes y la consistencia semantica a lo largo de toda la grabacion.

El modelo integra en una sola arquitectura tres tareas que tradicionalmente se resolvian por separado: transcripcion (ASR), diarizacion de hablantes y alineamiento temporal (timestamps). Ademas admite hotwords personalizadas —nombres propios, terminos tecnicos o contexto de dominio— para mejorar la precision en vocabulario especializado, y cubre mas de 50 idiomas sin necesidad de configurar el idioma de forma explicita, incluyendo cambios de codigo (code-switching) dentro y entre intervenciones.

Con 8.674.021.857 parametros (aproximadamente 8,7 mil millones) y pesos en safetensors, se posiciona en la gama media-alta de modelos de audio, lo que lo hace desplegable en infraestructura de GPU unica. Su licencia MIT y su integracion con `transformers` y vLLM facilitan tanto la experimentacion como el uso en produccion. La relevancia actual radica en la demanda creciente de transcripcion de reuniones, subtitulado y analisis de audio conversacional de larga duracion con atribucion de hablante fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo unificado de speech-to-text; la model card no detalla la arquitectura interna) |
| Parametros totales | 8.674.021.857 (~8,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 64K tokens (hasta 60 minutos de audio en una sola pasada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | mas de 50, incluyendo en, zh, es, pt, de, ja, ko, fr, ru, id, sv, it, he, nl, pl, no, tr, th, ar, hu, ca, cs, da, fa, af, hi, fi, et, aa, el, ro, vi, bg, is, sl, sk, lt, sw, uk, kl, lv, hr, ne, sr, tl, yi, ms, ur, mn, hy, jv |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo (tipo de encoder de audio, decoder de texto, mecanismo de atencion o si emplea componentes de tipo transformer convencional o hibrido). Lo que si se documenta es su comportamiento funcional: un modelo unificado que recibe audio de hasta 60 minutos y produce una salida estructurada con hablante, marca temporal y contenido, todo ello dentro de una ventana de 64K tokens. Esta ventana extendida es la que permite mantener el contexto global del audio sin fragmentarlo.

Tampoco se especifican el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias. La model card incluye una grafica de distribucion de idiomas (referenciada como `language_distribution_horizontal.png`) que indica el reparto del entrenamiento entre las mas de 50 lenguas, pero los valores numericos no estan disponibles en el texto proporcionado. Como innovaciones destacables se documentan la admision de hotwords personalizadas para guiar el reconocimiento y el soporte nativo de code-switching, sin que se detallen los mecanismos tecnicos subyacentes.

## Capacidades

- Transcripcion de audio de formato largo: procesa hasta 60 minutos continuos en una sola pasada, manteniendo coherencia semantica y de hablante a lo largo de toda la grabacion.
- Diarizacion de hablantes integrada: identifica quien habla en cada momento y lo refleja en la salida estructurada.
- Alineamiento temporal: genera marcas de tiempo (timestamps) asociadas a cada intervencion y contenido.
- Salida estructurada "quien, cuando, que": combina ASR, diarizacion y timestamps en un unico resultado.
- Hotwords personalizadas: permite introducir nombres propios, terminos tecnicos o contexto de dominio para mejorar la precision en vocabulario especializado.
- Multilinguee sin configuracion explicita: cubre mas de 50 idiomas y detecta el idioma de forma implicita.
- Code-switching: maneja cambios de idioma dentro de una misma intervencion y entre intervenciones.
- Integracion con `transformers` y soporte documentado para vLLM.
- Capacidad de ajuste fino (finetuning) documentada en el repositorio de GitHub.

## Casos de uso

- Transcripcion de reuniones corporativas: el modelo procesa una hora completa de reunion en una sola pasada y devuelve la transcripcion con atribucion de hablante y marcas temporales, lo que permite generar actas automaticas y buscar por interviniente sin necesidad de postprocesar segmentos sueltos.
- Subtitulado de video de larga duracion: gracias a los timestamps y a la diarizacion, se pueden generar subtitulos que distinguen hablantes en documentales, entrevistas o clases, reduciendo el trabajo manual de sincronizacion.
- Analisis de llamadas de atencion al cliente: la diarizacion permite separar la voz del agente y del cliente, y las hotwords personalizadas mejoran el reconocimiento de nombres de productos o codigos internos.
- Documentacion clinica dictada: con hotwords cargadas de terminologia medica, el modelo puede transcribir consultas o informes dictados, manteniendo la estructura temporal de la grabacion.
- Investigacion cualitativa y entrevistas: transcripcion de entrevistas semiestructuradas de hasta una hora con separacion de entrevistador y entrevistado, lista para analisis posterior.
- Contenido multilingue y podcasts: el soporte de mas de 50 idiomas y de code-switching permite transcribir programas donde se alternan lenguas sin configurar el idioma manualmente.
- Generacion de actas y resumenes a partir de audio: al conservar el contexto global de la grabacion, la salida estructurada sirve como base para pipelines de resumen y extraccion de acciones.

## Benchmarks y rendimiento

La model card incluye graficas de evaluacion (DER, cpWER y tcpWER) que indican que se han medido metricas de diarizacion y de error de transcripcion con atribucion de hablante, pero los valores numericos no estan disponibles en la informacion proporcionada.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 8,7 mil millones de parametros, en precision de 16 bits los pesos ocupan aproximadamente 17,3 GB (coincide con el tamano del repositorio), por lo que se requiere una GPU con al menos 24 GB de VRAM para inferencia en FP16/BF16 sin cuantizar.
- GPU recomendadas: A100 (40/80 GB) o H100 para produccion con lotes grandes y contexto de 64K tokens; RTX 4090 (24 GB) para inferencia en FP16 ajustada; GPUs de 16 GB solo viables con cuantizacion, cuyos formatos no estan documentados.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16; en GPUs de 16 GB o menos requeriria cuantizacion no documentada.
- Opciones de despliegue: `transformers` (libreria declarada) y vLLM (documentado en el repositorio de GitHub); no se confirma soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numericos de este modelo ni de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VibeVoice-ASR | ~8,7 mil millones | 64K tokens (60 min de audio) | mas de 50 | MIT | safetensors |
| Alternativas de ASR de formato largo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo de ASR multilinguee, es previsible que el rendimiento varie segun el idioma y el acento, pero no se aportan datos al respecto.
- Riesgo de alucinacion en la transcripcion: como todo modelo generativo de speech-to-text, puede producir contenido no presente en el audio, especialmente con ruido de fondo o solapamiento de hablantes; no se documentan tasas de error.
- La longitud de contexto de 64K tokens limita el audio a unos 60 minutos por pasada; grabaciones mas largas requeriran segmentacion, lo que puede afectar a la coherencia de la diarizacion entre segmentos.
- El rendimiento por idioma no esta cuantificado; la lista de mas de 50 idiomas incluye lenguas con muy pocos recursos (por ejemplo, kl, aa, yi), donde la calidad podria ser notablemente inferior.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor recomienda contactar con el equipo para reportar comportamientos no deseados u ofensivos.
- No se documentan los tipos de cuantizacion soportados, lo que limita la planificacion de despliegues en hardware restringido.
- El repositorio `pitcany/VibeVoice-ASR` es una redistribucion; conviene verificar la procedencia y la version respecto al repositorio oficial de Microsoft antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/pitcany/VibeVoice-ASR
- Repositorio GitHub: https://github.com/microsoft/VibeVoice
- Demo: https://aka.ms/vibevoice-asr
- Informe tecnico (arXiv): https://arxiv.org/pdf/2601.18184
- Finetuning: https://github.com/microsoft/VibeVoice/blob/main/finetuning-asr/README.md
- vLLM: https://github.com/microsoft/VibeVoice/blob/main/docs/vibevoice-vllm-asr.md
- Documentacion de instalacion y uso: https://github.com/microsoft/VibeVoice/blob/main/docs/vibevoice-asr.md#installation
