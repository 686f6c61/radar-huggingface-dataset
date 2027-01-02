# Saystroke/parakeet-ultra-gguf

## Resumen

Parakeet Ultra GGUF es una redistribucion en formato GGUF del modelo de reconocimiento automatico del habla (ASR) moondream/parakeet-ultra, publicada por el usuario Saystroke para su uso con el runtime transcribe.cpp dentro de la aplicacion Saystroke. El modelo base tiene 627 millones de parametros y realiza transcripcion de audio a texto con deteccion automatica de idioma y marcas de tiempo, cubriendo 25 codigos de idioma, principalmente europeos.

El problema que resuelve es la transcripcion local de grabaciones sin depender de servicios en la nube: el paquete GGUF ocupa 740,4 MB en disco (cuantizacion Q8_0) y esta pensado para ejecutarse en el ordenador del usuario tras finalizar la grabacion. Su relevancia practica radica en que ofrece una via sencilla de despliegue de un modelo ASR multilingue de tamano medio (627M) en hardware de consumo, con licencia CC BY 4.0.

Esta ficha describe la version cuantizada publicada por Saystroke; los datos de calidad proceden de mediciones upstream del autor de la conversion GGUF (handy-computer) y no han sido reproducidos de forma independiente por Saystroke.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automatico del habla del base moondream/parakeet-ultra; la model card no detalla la arquitectura interna) |
| Parametros totales | 627.265.543 (627M) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica variante publicada en este repo) |
| Idiomas soportados | 25 codigos: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (archivo parakeet-ultra-Q8_0.gguf, 740,4 MB en disco) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base moondream/parakeet-ultra ni sobre el proceso de entrenamiento (datos, numero de tokens, composicion del dataset, tecnicas de alineacion o ajuste). Lo unico documentado es que se trata de un modelo de pipeline automatic-speech-recognition con 627M de parametros, con funciones de deteccion automatica de idioma y generacion de marcas de tiempo.

Esta publicacion concreta es una conversion a GGUF Q8_0 realizada por handy-computer a partir del modelo original y redistribuida sin cambios por Saystroke para el runtime transcribe.cpp. La model card no indica si la conversion aplico tecnicas de cuantizacion especificas mas alla del formato Q8_0, ni documenta modificaciones al modelo base.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) sobre grabaciones de audio.
- Deteccion automatica del idioma entre los 25 codigos soportados.
- Generacion de marcas de tiempo en la transcripcion.
- Cobertura multilingue de 25 idiomas, con especial atencion a lenguas europeas (germanicas, romanicas, eslavas, balticas, fino-ugricas y griego, entre otras).
- Ejecucion local en el ordenador del usuario mediante el runtime transcribe.cpp, sin envio de audio a la nube.
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso: el modelo es exclusivamente ASR.

## Casos de uso

- Transcripcion de notas de voz y reuniones en local: el modelo convierte grabaciones en texto tras finalizar la grabacion, con marcas de tiempo que permiten navegar por la transcripcion; es adecuado porque el paquete de 740,4 MB cabe en equipos de consumo y no requiere conectividad.
- Actas y resumenes de reuniones multilingues: al detectar automaticamente el idioma y cubrir 25 codigos, permite transcribir reuniones con participantes de distintos paises europeos sin configurar el idioma manualmente.
- Subtitulado y archivado de contenido audiovisual: las marcas de tiempo facilitan la generacion de subtitulos sincronizados para videos internos o grabaciones de formacion.
- Flujos de trabajo de periodismo y entrevistas: transcripcion local de entrevistas en castellano u otros idiomas europeos (WER en FLEURS es de 3,06% para es y 4,26% para en) sin subir material sensible a servicios externos.
- Integracion en aplicaciones de escritorio de dictado o toma de notas: la distribucion GGUF con runtime transcribe.cpp facilita empaquetar el modelo en herramientas de escritorio, como hace la propia aplicacion Saystroke.
- Atencion al cliente con grabaciones telefonicas: transcripcion posterior de llamadas para analitica de calidad o busqueda de texto, con la ventaja de que los datos permanecen en infraestructura propia.
- Documentacion clinica o legal dictada: al ejecutarse en local, ayuda a cumplir requisitos de confidencialidad en la transcripcion de dictados, siempre que se valide la calidad en el idioma y dominio concretos.

## Benchmarks y rendimiento

La model card recoge mediciones upstream para esta cuantizacion (procedentes de handy-computer), no reproducidas de forma independiente por Saystroke. Los valores son tasas de error de palabras (WER); menor es mejor.

| Evaluacion | WER |
|---|---:|
| LibriSpeech test-clean | 1,8% |
| FLEURS · en | 4,26% |
| FLEURS · de | 4,58% |
| FLEURS · fr | 4,66% |
| FLEURS · es | 3,06% |
| FLEURS · it | 2,34% |
| FLEURS · pt | 4,16% |
| FLEURS · ru | 5,63% |
| FLEURS · uk | 5,71% |
| FLEURS · nl | 6,7% |
| FLEURS · pl | 6,16% |
| FLEURS · sk | 7,83% |
| FLEURS · ro | 10,12% |
| FLEURS · cs | 11,04% |
| FLEURS · bg | 11,04% |
| FLEURS · fi | 11,14% |
| FLEURS · hr | 11,3% |
| FLEURS · sv | 12,83% |
| FLEURS · hu | 13,09% |
| FLEURS · et | 14,44% |
| FLEURS · da | 15,98% |
| FLEURS · mt | 17,01% |
| FLEURS · lt | 17,06% |
| FLEURS · lv | 18,04% |
| FLEURS · sl | 18,98% |
| FLEURS · el | 32,25% |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo GGUF Q8_0 ocupa 740,4 MB en disco y la model card indica que hay que reservar memoria adicional para el motor y los buffers de audio.
- GPU recomendadas: no disponible (no se especifican modelos de GPU soportados).
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; por el tamano del paquete (menos de 1 GB) es plausible que se ejecute en GPU de consumo o en CPU, pero no hay datos oficiales.
- Opciones de despliegue: runtime transcribe.cpp (soportado explicitamente); la aplicacion Saystroke lo integra con descarga y uso directo desde su menu de modelos. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos ASR en la informacion disponible, por lo que no es posible construir una comparativa con parametros, contexto, rendimiento y licencia de alternativas. Como referencia interna, el propio repo cita el modelo original moondream/parakeet-ultra (mismo modelo, sin cuantizar a GGUF) y la conversion de handy-computer de la que esta publicacion es una redistribucion sin cambios.

## Limitaciones y advertencias

- Diferencias grandes de calidad entre idiomas: el WER en FLEURS va de 2,34% en italiano a 32,25% en griego, con valores superiores al 15% en letrado, lituano, esloveno, maltes, danes y estonio; no es adecuado para produccion en esos idiomas sin evaluacion previa.
- Los resultados de reconocimiento son mediciones upstream no reproducidas independientemente por Saystroke; conviene validarlos en el dominio y el idioma de uso.
- Sesgos conocidos: no disponible; la model card no documenta sesgos de acento, genero o dominio.
- Riesgo de alucinacion: no documentado para este modelo ASR, pero la transcripcion automatica puede producir inserciones o errores en audio con ruido, solapamiento de voces o acentos no representados en el entrenamiento.
- Longitud de contexto y duracion maxima de audio: no disponibles; no se especifica el maximo de audio procesable por inferencia.
- Restricciones de licencia: el modelo se distribuye bajo CC BY 4.0, que permite uso comercial con atribucion; la model card advierte de que la licencia del modelo es independiente de la licencia MIT de la aplicacion Saystroke. Es obligatorio mantener la atribucion y los avisos (NOTICE).
- Detalles de la arquitectura interna y del entrenamiento no documentados, lo que dificulta evaluar su comportamiento fuera de los benchmarks publicados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/Saystroke/parakeet-ultra-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/parakeet-ultra-gguf/resolve/main/parakeet-ultra-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/parakeet-ultra-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/parakeet-ultra-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Conversion GGUF upstream (handy-computer): https://huggingface.co/handy-computer/parakeet-ultra-gguf/blob/39eeb55181f0d354fd934f06e92fd8d5037fed8e/README.md
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
