# Saystroke/breeze-asr-25-gguf

## Resumen

Breeze-ASR-25 GGUF es una redistribucion en formato GGUF de la cuantizacion Q8_0 del modelo de reconocimiento automatico del habla MediaTek-Research/Breeze-ASR-25, publicada por Saystroke para su uso con el runtime transcribe.cpp. El modelo resuelve la transcripcion de audio a texto en chino y en ingles, con 1.543.321.440 parametros (1,5B) y un unico archivo de pesos Q8_0 de 1,67 GB dentro de un repositorio de 1,7 GB.

Su relevancia practica reside en que permite inferencia local de ASR sin GPU dedicada de gran tamano, integrándose en la aplicacion Saystroke (transcripcion posterior a la grabacion) o en cualquier pipeline que consuma GGUF mediante transcribe.cpp. Saystroke no ha reproducido independientemente las metricas; los datos de calidad proceden de la conversion previa de handy-computer, que a su vez cita mediciones del modelo original.

La ficha se centra en el artefacto GGUF publicado: la arquitectura interna, los datos de entrenamiento y el proceso de alineacion del modelo base no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento automatico del habla; arquitectura interna no documentada en la informacion disponible) |
| Parametros totales | 1.543.321.440 (1,5B segun la model card) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada en el repositorio) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Breeze-ASR-25-Q8_0.gguf`, 1,67 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base MediaTek-Research/Breeze-ASR-25 ni su proceso de entrenamiento: no se indican horas de audio, composicion del dataset, tokens, ni si hubo etapas de ajuste supervisado o preferencias. Lo unico documentado es que el artefacto es una conversion a GGUF en cuantizacion Q8_0 realizada originalmente por handy-computer y redistribuida sin cambios por Saystroke, con ejecucion mediante transcribe.cpp.

Como innovacion tecnica destacable del artefacto, la model card cita capacidades de deteccion automatica de idioma, traduccion y marcas de tiempo en la salida de transcripcion, ademas de la propia cuantizacion Q8_0 que reduce el peso en disco a 1,67 GB. El archivo se distribuye con SHA-256 `1650c163cd1623d13b585368ffd87d7e669c5ff23014511e0fa91bb4ce994756`, lo que permite verificar la integridad de la descarga.

## Capacidades

- Transcripcion de audio a texto en chino e ingles.
- Deteccion automatica del idioma del audio.
- Traduccion (segun la model card; el par de idiomas concreto de la traduccion no se especifica en la informacion disponible).
- Generacion de marcas de tiempo en la transcripcion.
- Modo de transcripcion posterior a la grabacion en la aplicacion Saystroke: el usuario graba, detiene la grabacion y obtiene el transcrito.
- Inferencia local en el equipo del usuario, sin dependencia de API externa.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ingles o chino: el modelo convierte la grabacion en texto con marcas de tiempo, y su tamano de 1,67 GB en Q8_0 permite ejecutarlo en portatiles sin GPU dedicada mediante transcribe.cpp.
- Subtitulado y actas en entornos sin conexion: al ser inferencia local, encaja en escenarios con requisitos de confidencialidad o sin acceso a red, donde enviar audio a servicios en la nube no es aceptable.
- Automatizacion de soporte en chino: grabaciones de llamadas o mensajes de voz de clientes se transcriben con deteccion automatica de idioma, lo que simplifica pipelines que reciben audio mixto zh/en.
- Indexacion y busqueda de archivos de audio: las marcas de tiempo permiten segmentar y alinear la transcripcion con el audio para construir buscadores sobre archivos existentes.
- Traduccion asistida de contenido hablado: combinando la capacidad de traduccion declarada con la transcripcion, se pueden generar versiones en el otro idioma soportado para revision humana.
- Prototipado de aplicaciones de accesibilidad: integracion del GGUF en un runtime C++ (transcribe.cpp) para dictado o lectura de transcripciones en herramientas de escritorio.
- Evaluacion comparativa de cuantizaciones: el archivo Q8_0 sirve como referencia de calidad (WER de 2,27% en LibriSpeech test-clean y 8,1% en FLEURS zh) frente a cuantizaciones menores del mismo modelo base.

## Benchmarks y rendimiento

Los datos proceden de las mediciones del upstream citadas en la model card (conversion de handy-computer), no reproducidas por Saystroke. Corresponden a esta cuantizacion Q8_0 y se evaluan a nivel de modelo, no de una aplicacion concreta.

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 2,27% |
| FLEURS · zh | 8,1% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos ASR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q8_0 ocupa 1,67 GB en disco; la model card indica que hay que reservar memoria adicional para el motor y los buffers de audio, por lo que un presupuesto practico razonable parte de unos 2-3 GB de memoria disponible (estimacion, no dato publicado).
- GPU recomendadas: no se especifican en la informacion disponible; el runtime objetivo es transcribe.cpp, orientado a ejecucion local tambien en CPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 3 GB o mas de VRAM, asi como en CPU con RAM suficiente (estimacion basada en el tamano del archivo, no verificada en la model card).
- Opciones de despliegue: transcribe.cpp (runtime indicado por el autor) y la aplicacion Saystroke; no se documenta soporte de vLLM, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breeze-ASR-25 GGUF Q8_0 (Saystroke) | 1,5B | no disponible | WER 2,27% LibriSpeech test-clean; 8,1% FLEURS zh | Apache 2.0 | GGUF en Hugging Face |
| MediaTek-Research/Breeze-ASR-25 | 1,5B (modelo base) | no disponible | no disponible en esta informacion | Apache 2.0 | Hugging Face |
| handy-computer/Breeze-ASR-25-gguf | 1,5B | no disponible | misma medicion citada, WER 2,27% / 8,1% | no disponible en esta informacion | Hugging Face |

El modelo base y las otras cuantizaciones del mismo proyecto comparten esencialmente las mismas metricas; la diferencia entre ellos es el formato y el runtime. No se han identificado en la informacion disponible alternativas de otros proyectos para comparar.

## Limitaciones y advertencias

- Solo admite chino e ingles; cualquier otro idioma queda fuera del alcance declarado.
- La cuantizacion Q8_0 puede degradar ligeramente la precision respecto a los pesos originales; Saystroke advierte explicitamente de que no ha reproducido los WER publicados.
- Riesgo de alucinacion en audio ruidoso, con solapamiento de hablantes o con vocabulario tecnico y nombres propios; el WER de 8,1% en FLEURS zh indica un margen de error apreciable en chino.
- La licencia Apache 2.0 del modelo es independiente de la licencia MIT de la aplicacion Saystroke; el uso comercial del modelo se rige por Apache 2.0 con sus obligaciones de atribucion.
- El modelo solo transcribe audio ya grabado (no se documenta transcripcion en streaming).
- No hay datos sobre longitud de contexto, latencia, throughput ni requisitos minimos verificados, lo que dificulta dimensionar despliegues en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni soporte evidenciable.
- La conversion se redistribuye "sin cambios" desde otro repositorio; conviene descargar el archivo desde la fuente original o verificar el SHA-256 (`1650c163cd1623d13b585368ffd87d7e669c5ff23014511e0fa91bb4ce994756`) antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/breeze-asr-25-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/breeze-asr-25-gguf/resolve/main/Breeze-ASR-25-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/breeze-asr-25-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/breeze-asr-25-gguf/blob/main/NOTICE
- Perfil del autor: https://huggingface.co/Saystroke
- Catalogo de modelos de voz: https://huggingface.co/Saystroke/speech-models
- Modelo base: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Conversion GGUF de handy-computer (mediciones citadas): https://huggingface.co/handy-computer/Breeze-ASR-25-gguf/blob/1e5e8d7295110e1e14e305e9cf7411d82711beaa/README.md
