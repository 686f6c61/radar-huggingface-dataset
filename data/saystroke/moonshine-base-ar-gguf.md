# Saystroke/moonshine-base-ar-gguf

## Resumen

Moonshine Base Arabic es una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) `moonshine-base-ar`, desarrollado originalmente por Moonshine AI y distribuido en el Hub como `UsefulSensors/moonshine-base-ar`. Esta variante, publicada por Saystroke como `Saystroke/moonshine-base-ar-gguf`, empaqueta los pesos en cuantización Q8_0 (77,5 MB en disco) para su uso con el runtime `transcribe.cpp` dentro de la aplicación Saystroke. El modelo está especializado exclusivamente en árabe (`ar`) y su tarea es transcribir audio grabado una vez finalizada la grabación, no streaming en tiempo real.

Con 61.513.920 parámetros (62M), es un modelo compacto pensado para inferencia local en equipos de consumo, sin depender de servicios en la nube. Su relevancia radica en que ofrece una alternativa ligera y offline para transcripción en árabe, un idioma con menos cobertura en modelos ASR pequeños que el inglés u otras lenguas europeas, y en que su tamaño permite integrarlo en aplicaciones de escritorio o móviles.

La licencia es la Moonshine AI Community License, que restringe el uso comercial salvo cumplimiento de requisitos de registro y elegibilidad. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 1 de enero de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Moonshine AI; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | 61.513.920 (62M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica variante publicada en este repo) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | moonshine-community-license (Moonshine AI Community License) |
| Formato de pesos | GGUF (archivo `moonshine-base-ar-Q8_0.gguf`, 77,5 MB) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico conocido es que se trata de un modelo ASR de 62M de parametros, derivado de `UsefulSensors/moonshine-base-ar`, y que esta variante es una cuantizacion Q8_0 en GGUF realizada por Handy (`handy-computer/moonshine-base-ar-gguf`) y redistribuida sin cambios por Saystroke. El runtime objetivo es `transcribe.cpp`.

El modelo base pertenece a la familia Moonshine de Moonshine AI. Cualquier innovacion tecnica especifica (por ejemplo, decodificacion especulativa o atencion lineal) no aparece documentada en la informacion disponible y no debe asumirse. Tampoco se indica si hubo etapas de ajuste fino o preferencia tras el entrenamiento base.

## Capacidades

- Reconocimiento automatico del habla en arabe, orientado a transcripcion de audio grabado (post-grabacion), no a transcripcion en streaming.
- Generacion de transcripciones de texto a partir de audio en un unico idioma (`ar`).
- Inferencia local mediante el runtime `transcribe.cpp`, integrable en la aplicacion Saystroke (flujo: Models > buscar "Moonshine Base Arabic" > Download > Use, y detener la grabacion para obtener la transcripcion).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio bidireccional ni modo de pensamiento.
- No se documentan capacidades multilingues: el modelo esta etiquetado solo para arabe.

## Casos de uso

- Transcripcion de notas de voz en arabe en una aplicacion de escritorio local: el usuario graba y, al detener la grabacion, el modelo genera el texto con inferencia en su propio equipo, sin enviar audio a servidores externos.
- Subtitulado de grabaciones cortas en arabe para contenidos internos: al ejecutarse con 77,5 MB de pesos, puede integrarse en herramientas ofimaticas o pipelines ligeros donde no es viable desplegar un modelo ASR grande.
- Digitalizacion de entrevistas o reuniones en arabe con fines no comerciales: el modelo ofrece transcripcion offline apropiada para entornos con requisitos de privacidad.
- Prototipos de investigacion en ASR arabe: al ser una cuantizacion Q8_0 de un modelo de 62M, sirve como linea base reproducible y ligera para comparar errores de palabra en conjuntos como FLEURS.
- Integracion en aplicaciones de accesibilidad para dictado en arabe en equipos modestos, donde el modelo cabe en memoria sin GPU dedicada.
- Evaluacion de cuantizaciones GGUF: el repositorio permite comparar el rendimiento de Q8_0 frente a otras cuantizaciones del mismo modelo base en tareas de reconocimiento de voz.

En todos estos casos debe tenerse en cuenta la restriccion de licencia: el uso comercial requiere verificar los requisitos de registro y elegibilidad de la Moonshine AI Community License.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de mediciones upstream citadas en la model card (no reproducidas de forma independiente por Saystroke):

| Evaluacion | Word error rate |
|---|---:|
| FLEURS · ar | 24,62% |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que por otra parte no aplican a un modelo ASR) ni comparaciones directas con otros modelos ASR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q8_0 ocupa 77,5 MB en disco; la model card advierte que hay que reservar memoria adicional para el motor (`transcribe.cpp`) y los buffers de audio. No se proporcionan cifras concretas de VRAM.
- GPU recomendadas: no disponible. Por el tamano (62M de parametros en Q8_0), la inferencia es viable en CPU y en GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: si, por el tamano reducido de los pesos, aunque no se documenta que GPUs concretas estan soportadas por `transcribe.cpp`.
- Opciones de despliegue: `transcribe.cpp` (runtime indicado en la model card) y la aplicacion Saystroke. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (mismo tamano o misma tarea) con parametros, contexto, rendimiento y licencia verificables. Por tanto:

| Modelo | Parametros | Contexto | Rendimiento (FLEURS ar) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine Base Arabic (este) | 62M | no disponible | WER 24,62% | Moonshine AI Community License | GGUF Q8_0 en Saystroke |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la Moonshine AI Community License limita el uso comercial; es necesario revisar los requisitos de registro y elegibilidad antes de cualquier despliegue comercial. La licencia del modelo es independiente de la licencia MIT de la aplicacion Saystroke.
- Modelo monoingue: solo soporta arabe (`ar`); no debe esperarse transcripcion correcta de otros idiomas.
- Calidad limitada: el WER de 24,62% en FLEURS arabe indica un margen de error sustancial; no es adecuado para transcripcion de alta precision sin revision humana.
- Mediciones no verificadas: los datos de WER provienen de mediciones upstream y Saystroke declara no haberlas reproducido de forma independiente.
- Orientado a post-grabacion: la model card lo describe como "Transcription after recording"; no se documenta soporte para streaming en tiempo real.
- Sin datos de sesgos, alucinacion o robustez acustica: la informacion disponible no incluye analisis de sesgos ni comportamiento ante ruido o acentos.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; conviene validar el modelo en el caso de uso concreto antes de adoptarlo en produccion.
- Huella y trazabilidad: el archivo GGUF tiene SHA-256 `0724aee48dc1ec95c6faf8249ebd5f4bf71dd709ec3ca33ccf6d9d466119da69`; es una redistribucion sin cambios de la conversion de Handy.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/moonshine-base-ar-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/moonshine-base-ar-gguf/resolve/main/moonshine-base-ar-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/moonshine-base-ar-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/moonshine-base-ar-gguf/blob/main/NOTICE
- Perfil del autor: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ar
- Mediciones upstream citadas: https://huggingface.co/handy-computer/moonshine-base-ar-gguf/blob/05f839ce58ee34eef666fb9725e2ef83dd81bb09/README.md
- Conversion GGUF de Handy: https://huggingface.co/handy-computer/moonshine-base-ar-gguf
