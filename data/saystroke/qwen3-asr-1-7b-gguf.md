# Saystroke/qwen3-asr-1.7b-gguf

## Resumen

Qwen3-ASR 1.7B es un modelo de reconocimiento automatico del habla (ASR) de 2.038 millones de parametros (aproximadamente 2.0 B) desarrollado por Qwen y redistribuido en formato GGUF por Saystroke. Convierte audio en texto en 30 codigos de idioma, con deteccion automatica de idioma, y se ejecuta localmente mediante el runtime transcribe.cpp dentro de la aplicacion Saystroke. La ficha cubre la cuantizacion Q8_0, que ocupa 2,19 GB en disco.

El modelo resuelve la transcripcion posterior a la grabacion: el usuario detiene la grabacion y obtiene el transcrito, con toda la inferencia en su propio equipo. Es relevante para desarrolladores que necesitan ASR local, sin dependencia de API externa y con cobertura multilingue amplia (chino, ingles, cantonés, arabe, espanol, aleman, frances, portugues, coreano, ruso, japones, hindi, entre otros).

La licencia es Apache 2.0, heredada del modelo base Qwen/Qwen3-ASR-1.7B, y los pesos se distribuyen en un unico archivo GGUF Q8_0. Saystroke redistribuye sin cambios la conversion GGUF realizada por handy-computer, por lo que la calidad de la cuantizacion depende de ese trabajo previo y no de una validacion independiente de Saystroke.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3-ASR-1.7B; arquitectura interna no especificada en la informacion) |
| Parametros totales | 2.038.078.608 (~2.0 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada en este repo) |
| Idiomas soportados | 30 codigos: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qwen3-ASR-1.7B-Q8_0.gguf, SHA-256 9a0d81792dfea2d5f278b8a63deb3ea6e02139ce42c2301f32ea19c4f77526b7) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3-ASR-1.7B: no se especifica si usa un encoder de audio seguido de un decoder autoregresivo, ni el numero de capas, dimensiones o si emplea tecnicas como attention lineal o decodificacion especulativa. Lo que si consta es que es un modelo de speech-to-text de aproximadamente 2.0 B de parametros, con pipeline automatic-speech-recognition y deteccion automatica de idioma como funcionalidad destacada.

Tampoco hay datos sobre el corpus de entrenamiento (numero de horas de audio, composicion por idioma, si hubo etapas de RLHF o DPO). El repo de Saystroke es una redistribucion de la conversion GGUF de handy-computer, sin modificaciones, por lo que cualquier detalle de entrenamiento habria que consultarlo en la model card del modelo base Qwen/Qwen3-ASR-1.7B. No se mencionan innovaciones tecnicas adicionales en la informacion disponible.

## Capacidades

- Transcripcion automatica de voz (speech-to-text) con pipeline automatic-speech-recognition.
- Deteccion automatica del idioma del audio.
- Cobertura de 30 codigos de idioma, incluidos zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu y mk.
- Funcionamiento local: la inferencia se ejecuta en el ordenador del usuario mediante transcribe.cpp.
- Flujo de uso orientado a "transcripcion tras grabar": se detiene la grabacion y se obtiene el transcrito.
- No se indica soporte de tool calling, function calling, agentes, modo de razonamiento (thinking), vision ni audio bidireccional en la informacion disponible.

## Casos de uso

- Transcripcion local de reuniones y notas de voz: el modelo permite grabar una reunion en el equipo y obtener el transcrito en local, sin enviar el audio a servicios externos, gracias al runtime transcribe.cpp y a los 30 idiomas soportados.
- Subtitulado de contenido en varios idiomas: al abarcar 30 codigos de idioma, es adecuado para generar subtitulos de videos cortos en espanol, ingles, chino, arabe, japones o hindi en un mismo flujo de trabajo.
- Dictado en aplicaciones de escritorio: integrable en el flujo de Saystroke (buscar modelo, descargar y usar) para dictar texto en editores o campos de entrada locales.
- Procesamiento de audio confidencial: escenarios legales, sanitarios o de RRHH donde no se puede enviar el audio a la nube; el modelo corre en local y el audio nunca sale del equipo.
- Transcripcion de podcasts y entrevistas multilingues: la deteccion automatica de idioma simplifica el tratamiento de episodios con invitados que hablan en lenguas distintas.
- Analisis de llamadas y atencion al cliente con requisitos de privacidad: transcripcion offline de grabaciones ya almacenadas, sin coste por minuto de API.
- Archivado y busqueda de grabaciones historicas: convertir lotes de audio a texto para indexar y buscar contenido, aprovechando las cuantizaciones de bajo peso y la ejecucion en CPU cuando no hay GPU disponible.

## Benchmarks y rendimiento

Los datos publicados en la model card provienen de mediciones del repositorio de handy-computer (upstream) para esta cuantizacion; Saystroke indica que no las ha reproducido de forma independiente.

| Evaluacion | Word error rate |
|---|---|
| LibriSpeech test-clean | 1,61 % |

No hay mas resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Como se trata de un modelo ASR, la metrica relevante es el WER; compara siempre resultados sobre el mismo idioma y el mismo conjunto de test.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q8_0 ocupa 2,19 GB en disco; hay que sumar memoria para el motor transcribe.cpp y los buffers de audio, por lo que se recomienda disponer de al menos 3-4 GB de memoria libre en total.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU con 4 GB o mas de VRAM deberia ser suficiente.
- GPU de consumo: por el tamano de la cuantizacion (2,19 GB), cabe en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas; en tarjetas con menos de 4 GB habria que comprobar el consumo real del runtime.
- Opciones de despliegue: el runtime documentado es transcribe.cpp, integrado en la aplicacion Saystroke (flujo Models, Download, Use). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables (parametros, contexto, rendimiento o licencia de alternativas) en la informacion disponible, por lo que la comparativa queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-ASR 1.7B (GGUF, esta ficha) | ~2,0 B | no disponible | Apache 2.0 | Hugging Face (Saystroke y handy-computer) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos ASR en audio con ruido, acentos marcados o solapamiento de hablantes; no se aportan tasas de error por idioma.
- Cobertura de idiomas: aunque se listan 30 codigos, el unico WER publicado es para LibriSpeech test-clean (ingles); el rendimiento en el resto de idiomas no esta documentado en esta ficha.
- Licencia: Apache 2.0 para el modelo; Saystroke indica que el modelo tiene su propia licencia, separada de la licencia MIT de su aplicacion. El uso comercial esta permitido por Apache 2.0, pero conviene revisar NOTICE y LICENSE del repo.
- Cuantizacion: solo se publica Q8_0; no hay variantes Q4/Q5 para equipos con menos memoria. La cuantizacion es una redistribucion de handy-computer sin validacion independiente por parte de Saystroke.
- Contexto y arquitectura: la longitud de contexto no esta documentada; para audios largos habra que trocear la entrada.
- Estado del repo: 0 descargas y 0 likes en el momento de la consulta, y actualizacion inmediata tras la creacion; conviene verificar integridad por SHA-256 antes de desplegar.
- No se documentan capacidades de diarizacion de hablantes, marcas de tiempo ni traduccion; el modelo es de transcripcion, no de traduccion.

## Enlaces

- Hugging Face: https://huggingface.co/Saystroke/qwen3-asr-1.7b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Conversion GGUF de handy-computer: https://huggingface.co/handy-computer/Qwen3-ASR-1.7B-gguf/blob/92282af1610a2db19d66f2bef1e260f5deca782d/README.md
- Descarga directa GGUF: https://huggingface.co/Saystroke/qwen3-asr-1.7b-gguf/resolve/main/Qwen3-ASR-1.7B-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/qwen3-asr-1.7b-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/qwen3-asr-1.7b-gguf/blob/main/NOTICE
- Perfil del autor: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
