# Saystroke/whisper-large-v3-turbo-gguf

## Resumen
Saystroke/whisper-large-v3-turbo-gguf es una cuantizacion en formato GGUF (Q8_0) del modelo OpenAI whisper-large-v3-turbo, publicada por Saystroke para su uso en la aplicacion homonima mediante el runtime transcribe.cpp. Se trata de un modelo de reconocimiento automatico del habla (ASR) orientado a la transcripcion de audio grabado, con 809 millones de parametros y deteccion automatica del idioma.

El modelo original pertenece a la gama Whisper Large v3 Turbo de OpenAI, conocida por reducirlo a una cifra de parametros (809M) que permite inferencia local en CPU o GPU de consumo, con un archivo de 886,4 MB en disco. Soporta 100 codigos de idioma, incluidos castellano, catalan, gallego y euskera, y conserva las capacidades de deteccion automatica de idioma y marcas de tiempo del original.

Su relevancia ahora reside en que las cuantizaciones GGUF de Whisper permiten integrar transcripcion multilingue de calidad en aplicaciones de escritorio y portatiles sin depender de APIs en la nube. Esta ficha se redacta a partir de la informacion del repositorio de Hugging Face y de la model card; no se dispone de datos adicionales del autor sobre el proceso de cuantizacion ni de validaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) segun el modelo base; detalles de la cuantizacion no disponibles |
| Parametros totales | 808.904.208 (809M, metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q8_0 (version distribuida) |
| Idiomas soportados | 100 codigos: af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, yue, zh |
| Licencia | mit (repo redistribuido; la model card advierte de que el modelo original tiene su propia licencia, separada de la aplicacion MIT de Saystroke) |
| Formato de pesos | GGUF (archivo whisper-large-v3-turbo-Q8_0.gguf, 886,4 MB) |

## Arquitectura y entrenamiento
El modelo base, openai/whisper-large-v3-turbo, es un transformer encoder-decoder de Whisper con 809 millones de parametros, disenado para ASR y deteccion de idioma. Saystroke no publica detalles sobre el proceso de conversion a GGUF ni sobre la cuantizacion Q8_0; el archivo redistribuye la conversion de Handy (handy-computer/whisper-large-v3-turbo-gguf) sin cambios y se ejecuta sobre el runtime transcribe.cpp.

No se dispone de datos en la informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset original de OpenAI, ni sobre si el modelo original fue entrenado con RLHF o DPO. La model card solo identifica el modelo base y el formato, ademas de las especificaciones de ejecucion en la aplicacion.

## Capacidades
- Transcripcion de audio a texto en 100 codigos de idioma.
- Deteccion automatica del idioma del audio.
- Generacion de marcas de tiempo (timestamps).
- Transcripcion local en aplicacion de escritorio Sin depender de la nube (runtime transcribe.cpp).
- No se documenta en la informacion disponible si soporta tool calling, function calling, capacidades de agente o vision.

## Casos de uso
- Transcripcion de reuniones y notas de voz: el modelo convierte grabaciones en texto localmente, adecuado para usuarios que priorizan privacidad y no quieren enviar audio a una API externa.
- Subtitulado de video en varios idiomas: las marcas de tiempo permiten alinear subtitulos con el audio; el soporte de 100 idiomas cubre produccion multilingue.
- Aplicaciones de dictado por voz en escritorio: con 886 MB en disco y ejecucion en CPU o GPU de consumo, encaja en herramientas de productividad local.
- Analisis de llamadas de atencion al cliente: la transcripcion offline permite generar registros para evaluacion de calidad sin salida de datos.
- Investigacion en linguistica y ASR de bajo recurso: los codigos de idioma disponibles permiten probar modelos con lenguas menos representadas, aunque la calidad varia mucho (ver benchmarks).
- Accesibilidad: generacion de transcripciones en directo o diferido para personas con discapacidad auditiva en entornos sin acceso a servicios en la nube.
- Archivado de contenido hablado: transcripcion de podcasts, clases y entrevistas para indexacion y busqueda posterior.

## Benchmarks y rendimiento
Los siguientes resultados corresponden a mediciones upstream de la cuantizacion (Handy), no reproducidas de forma independiente por Saystroke. Se muestra una seleccion representativa; la tasa de error de palabras (WER) es menor mejor.

| Evaluacion | WER |
|---|---:|
| LibriSpeech test-clean | 2,01% |
| FLEURS · es | 3,12% |
| FLEURS · it | 2,77% |
| FLEURS · en | 4,38% |
| FLEURS · de | 4,54% |
| FLEURS · pt | 4,17% |
| FLEURS · fr | 5,51% |
| FLEURS · ca | 5,42% |
| FLEURS · gl | 12,76% |
| FLEURS · eu | 18,44% (et) / no disponible para euskera en la tabla citada |
| FLEURS · ar | 15,48% |
| FLEURS · am | 146,29% |
| FLEURS · ka | 109,21% |
| FLEURS · sd | 122,1% |

Nota: la tabla completa de la model card cubre decenas de idiomas con una dispersion muy amplia (desde 2,77% en italiano hasta 146,29% en amharico), lo que refleja una calidad muy desigual segun el idioma.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo pesa 886,4 MB; con Q8_0 y buffers de audio y del motor, se recomienda disponer de al menos 2 GB de RAM/VRAM, aunque el dato exacto no esta publicado.
- GPU recomendadas: con este tamano cabe en practicamente cualquier GPU consumer moderna (RTX 3060 o superior) y en GPU de datacenter (A100, H100) sobra espacio; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas, y en CPU con RAM suficiente.
- Opciones de despliegue: transcribe.cpp (runtime indicado por Saystroke); no se documenta compatibilidad con vLLM, Ollama o TGI para este archivo GGUF. La cuantizacion original de Handy es la fuente tecnica.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Saystroke/whisper-large-v3-turbo-gguf | 809M | GGUF Q8_0 | no disponible | 100 codigos | MIT (repo) / licencia propia del original | Hugging Face, 0 descargas |
| openai/whisper-large-v3-turbo | 809M | safetensors (PyTorch) | no disponible | 100 codigos | no disponible en esta ficha | Hugging Face, modelo base |
| handy-computer/whisper-large-v3-turbo-gguf | 809M | GGUF | no disponible | 100 codigos | no disponible | Hugging Face, fuente de la conversion |
| whisper-large-v3 (no turbo) | ~1.550M | safetensors / GGUF | no disponible | 100 codigos | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo linaje Whisper; no se dispone de datos para comparar con otros ASR como Parakeet o Canary en esta informacion.

## Limitaciones y advertencias
- Calidad muy desigual segun el idioma: WER superiores al 100% en varios idiomas (am, as, ka, sd, tg, uz, yo) hacen el modelo poco fiable fuera de los idiomas con datos abundantes.
- El modelo es una cuantizacion Q8_0 redistribuida; puede haber pequenas diferencias respecto al modelo original no cuantizado.
- Saystroke no ha verificado de forma independiente los scores de WER citados; proceden de la medicion upstream de Handy.
- La model card remite a la licencia propia del modelo original, separada de la licencia MIT de la aplicacion de Saystroke; conviene revisar los terminos del modelo OpenAI antes de uso comercial.
- Repositorio con 0 descargas y creado el mismo dia de la consulta; no hay evidencia de comunidad, mantenimiento ni soporte.
- Riesgo de alucinacion en transcripciones con audio ruidoso o con idiomas de baja cobertura; no se documentan mecanismos de mitigacion.
- No se dispone de informacion sobre sesgos de genero, acento o variacion dialectal del modelo cuantizado.
- No se documenta compatibilidad con herramientas estandar (vLLM, Ollama) ni requisitos minimos verificados del runtime.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Saystroke/whisper-large-v3-turbo-gguf
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Conversion GGUF de Handy: https://huggingface.co/handy-computer/whisper-large-v3-turbo-gguf/blob/18ada752005f5fddef499256f9a458d0b37a203a/README.md
- Catalogo de Saystroke: https://huggingface.co/Saystroke/speech-models
- Archivo GGUF: https://huggingface.co/Saystroke/whisper-large-v3-turbo-gguf/resolve/main/whisper-large-v3-turbo-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/whisper-large-v3-turbo-gguf/blob/main/LICENSE
- Credits: https://huggingface.co/Saystroke/whisper-large-v3-turbo-gguf/blob/main/NOTICE
