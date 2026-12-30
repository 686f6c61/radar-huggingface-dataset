# Strive-ai/asr-ewe-2

## Resumen

`Strive-ai/asr-ewe-2` es un modelo de reconocimiento automatico del habla (ASR) para el idioma ewe, una lengua gbe hablada en Ghana y Togo. Lo desarrolla el usuario de Hugging Face Strive-ai y se basa en la arquitectura Whisper Small de OpenAI, adaptada mediante ajuste fino al conjunto de datos NBLL, cuyo subconjunto etiquetado es BibleTTS_Ewe-Bible. El modelo resuelve la transcripcion de audio en ewe a texto, un caso de uso de baja cobertura en los sistemas ASR multilingues habituales.

El peso total del checkpoint es de 241.734.912 parametros, coherente con la variante Small de Whisper, y el repositorio ocupa 1.0 GB con los pesos en formato safetensors. Se publica bajo licencia Apache 2.0, lo que permite uso comercial y redistribucion con atribucion. Su relevancia actual es limitada pero concreta: cubre una lengua de bajos recursos con un modelo pequeno, desplegable en hardware modesto, aunque los datos publicados sobre su rendimiento son escasos y la evaluacion reportada procede del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos propia de Whisper; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | ewe (`ewe`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper Small de OpenAI: un transformer encoder-decoder con encoder de audio y decoder de texto, preentrenado originalmente por OpenAI sobre datos multilingues y posteriormente ajustado por Strive-ai para el idioma ewe. La model card indica que el ajuste se realizo sobre el dataset NBLL en su subconjunto BibleTTS_Ewe-Bible, un corpus de audio y transcripciones de lectura biblica.

No se detallan en la informacion disponible el numero de tokens de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; en ASR supervisado estos metodos no son habituales y la model card no los menciona. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, destilacion, etc.). Los unicos datos de entrenamiento publicados son la loss final (0.1021) y el WER reportado en el conjunto de evaluacion (10.0950).

## Capacidades

- Transcripcion de voz a texto en ewe desde ficheros de audio mediante la pipeline `automatic-speech-recognition` de Transformers.
- Reconocimiento de habla en un unico idioma (ewe); no se documenta soporte multilingue ni cambio de idioma.
- Generacion de texto con el decoder de Whisper a partir de las representaciones del encoder de audio.
- Uso mediante `transformers.pipeline`, tanto cargando el repositorio local como desde el Hub.
- No se documentan capacidades de traduccion, diarizacion de hablantes, marcas de tiempo ni tool calling.
- No se documentan modos de pensamiento ni etiquetas think; el modelo es unicamente de voz a texto.

## Casos de uso

- Transcripcion de sermones y lecturas biblicas: el modelo se ajusto sobre BibleTTS_Ewe-Bible, por lo que su dominio mas alineado es el registro religioso leido; resulta adecuado para digitalizar archivos de audio de iglesias y radios comunitarias.
- Subtitulado de contenido audiovisual en ewe: la pipeline de ASR devuelve texto plano que puede volcarse a un fichero SRT tras procesar segmentos de audio, aunque el modelo no genera marcas de tiempo de forma nativa.
- Servicios de atencion ciudadana en zonas gbe: un asistente que transcriba consultas orales en ewe para su posterior traduccion o clasificacion; el tamano Small (241,7 M de parametros) permite ejecutarlo en servidores modestos o en el borde.
- Investigacion linguistica sobre lenguaje hablado en ewe: generacion de transcripciones automaticas para construir corpus, analisis fonetico o entrenamiento de modelos de la familia; la licencia Apache 2.0 facilita la redistribucion de los resultados.
- Integracion en aplicaciones moviles o de bajo consumo: con cuantizacion a int8 y despliegue via llama.cpp/whisper.cpp o CTranslate2, cabe en dispositivos con pocos gigabytes de memoria, aunque estos formatos no se distribuyen en el repositorio y habria que generarlos.
- Prototipado academico de ASR para lenguas de bajos recursos: sirve como punto de partida para ajustar Whisper a otras lenguas gbe o para evaluar tecnicas de aumentacion de datos con un modelo de referencia pequeno.
- Accesibilidad: dictado de notas o documentos en ewe para usuarios que no escriben la lengua, usando la pipeline de Transformers en un backend con GPU barata.

## Benchmarks y rendimiento

Los unicos datos publicado por el autor en la model card son los del conjunto de evaluacion interno:

| Metrica | Valor | Conjunto |
|---|---|---|
| Loss | 0.1021 | Evaluacion interna (no especificado) |
| WER | 10.0950 | Evaluacion interna (no especificado) |

No se han publicado resultados de benchmarks estandar (FLEURS, Common Voice, MMLU, etc.) en la informacion disponible, ni comparaciones con otros modelos. El WER de 10.0950 corresponde al formato habitual del entrenador de Hugging Face (WER en porcentaje multiplicado por 100), lo que equivaldria aproximadamente a un 10,1 % de error, pero la model card no lo aclara y no se especifica el conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos, mas activaciones; en la practica cabe en GPUs consumer de gama baja y media.
- En fp16/bf16: alrededor de 0,5 GB de pesos; recomendable GPU con >= 4 GB de VRAM.
- Cuantizado a int8 (via CTranslate2 o whisper.cpp): menos de 0,3 GB de pesos; ejecutable en CPU.
- GPUs adecuadas: cualquier RTX 3060/4060 o superior, T4, L4, A10, A100 u H100 para lotes grandes; tambien funciona en CPU con latencia mayor.
- Opciones de despliegue: `transformers` (pipeline), vLLM no aplica a Whisper Small de forma estandar; se puede exportar a CTranslate2 (`faster-whisper`) o a GGUF/whisper.cpp; Tambien es posible servir con TGI si se adapta, pero no se documenta soporte oficial.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strive-ai/asr-ewe-2 | 241,7 M | no disponible (ventana Whisper de 30 s por defecto) | ewe | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | ventana de 30 s | multilingue (99 idiomas, ewe no confirmado) | Apache 2.0 | Hugging Face |
| whisper-small ajustado a ewe (otros autores) | ~244 M | ventana de 30 s | ewe | variable | no disponible en la informacion |

La alternativa mas directa es el Whisper Small original de OpenAI, con un tamano casi identico y la misma arquitectura; este modelo anade ajuste fino a ewe, pero los datos publicados no permiten cuantificar la mejora frente al original. No se dispone de informacion sobre otros modelos ASR para ewe (como adaptaciones de Wav2Vec2 o MMS de Meta) en el material proporcionado, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Entrenado unicamente sobre BibleTTS_Ewe-Bible (NBLL), un corpus de lectura biblica: es previsible un sesgo de dominio hacia el registro religioso y peor rendimiento en habla conversacional, ruido ambiental o dialectos del ewe distintos.
- El WER reportado (10.0950) procede del conjunto de evaluacion del propio autor, sin especificar su composicion; no es directamente comparable con benchmarks publicos.
- Solo soporta ewe; no traduce, no detecta idioma y no maneja mezclas de codigo con ingles u otros idiomas.
- No se documentan marcas de tiempo, diarizacion ni puntuacion; la salida es texto plano.
- Riesgo de alucinacion tipico de Whisper en segmentos de silencio, ruido o audio fuera de dominio: puede generar texto plausible que no corresponde al habla.
- No se proporcionan pesos cuantizados ni formatos GGUF; habria que generarlos para despliegues en CPU o movil.
- La licencia Apache 2.0 permite uso comercial, pero el dataset BibleTTS puede tener condiciones propias que no se detallan en la model card; conviene revisarlas antes de productos comerciales.
- El modelo tiene 0 descargas y 1 "like" en el Hub, lo que sugiere escasa validacion comunitaria.
- No se documentan procesos de seguridad, filtrado de contenido ni evaluacion de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Strive-ai/asr-ewe-2
- Repositorio base de la arquitectura (Whisper, OpenAI): https://github.com/openai/whisper
- Biblioteca Transformers (pipeline ASR): https://huggingface.co/docs/transformers/main/en/task_pipeline/automatic_speech_recognition
- Datasets referenciados en los tags: NBLL y BibleTTS (no se proporcionan URL especificas en la informacion disponible)
