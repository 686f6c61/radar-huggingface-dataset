# twmht/tw-lid-cmn-nan-hak

## Resumen

tw-lid-cmn-nan-hak es un modelo de identificacion de idioma (language identification, LID) para audio, desarrollado por el usuario twmht y publicado en Hugging Face. Se trata de un fine-tuning del modelo speechbrain/lang-id-voxlingua107-ecapa, que emplea la arquitectura ECAPA-TDNN de SpeechBrain, especializada en embeddings de locutor y clasificacion de audio. El modelo distingue entre tres variedades linguisticas siniticas: chino mandarin (zh), min nan (nan) y hakka (hak).

El problema que resuelve es la discriminacion automatica entre lenguas y variedades estrechamente emparentadas, un caso especialmente dificil dentro de la identificacion de idioma porque comparten inventario fonologico y lexico parcial. Un clasificador generico entrenado sobre VoxLingua107 tiende a confundir estas variedades; este fine-tuning las separa como clases explicitas.

Es relevante para investigadores en linguistica computacional, para el desarrollo de sistemas de transcripcion o subtitulado que necesitan enrutar audio hacia el modelo ASR adecuado, y para aplicaciones de archivado y busqueda de contenido audiovisual en comunidades sinofonas. El repositorio es pequeno (0,1 GB) y el acceso esta restringido, por lo que requiere aceptar condiciones en Hugging Face antes de su descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (SpeechBrain) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (mandarin), nan (min nan), hak (hakka) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de SpeechBrain, 0,1 GB) |

## Arquitectura y entrenamiento

El modelo se basa en ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time Delay Neural Network), una arquitectura de red neuronal convolucional con atencion por canales disenada originalmente para verificacion de locutor y reutilizada con exito en tareas de clasificacion de audio como la identificacion de idioma. ECAPA-TDNN opera sobre caracteristicas acusticas tipo MFCC o filtro-bank, agrega informacion temporal mediante pooling estadistico atencional y produce un embedding que se clasifica con una capa softmax.

El punto de partida es speechbrain/lang-id-voxlingua107-ecapa, entrenado sobre VoxLingua107 (un corpus de aproximadamente 107 idiomas recopilado de YouTube). El autor ha realizado un fine-tuning sobre ese checkpoint para especializarlo en las tres variedades siniticas indicadas. No se dispone de informacion sobre el volumen de datos de fine-tuning, la composicion exacta del dataset, la duracion del entrenamiento ni si se aplicaron tecnicas de aumento de datos o balanceo de clases. Tampoco consta si se emplearon datos de validacion independientes ni que metricas se obtuvieron.

## Capacidades

- Clasificacion de audio en tres clases de idioma: mandarin (zh), min nan (nan) y hakka (hak).
- Identificacion de variedades linguisticas estrechamente emparentadas, tarea mas fina que la LID multilingue generica.
- Procesamiento de segmentos de audio de entrada y salida de etiqueta de idioma con puntuacion de confianza (segun el pipeline audio-classification de Hugging Face).
- Integracion con la libreria SpeechBrain para inferencia y evaluacion.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: es un clasificador de audio, no un modelo generativo.
- Capacidades multilingues limitadas a las tres variedades siniticas listadas; no se documenta cobertura de otros idiomas.
- No dispone de modo de razonamiento, etiquetas think ni capacidades de agente.

## Casos de uso

- Enrutamiento en pipelines ASR multilingues: dado un audio en una comunidad sinofona, el modelo etiqueta el segmento como mandarin, min nan o hakka y lo deriva al modelo de reconocimiento de voz especifico de esa variedad, evitando transcripciones erroneas por desajuste de idioma.
- Archivado y catalogacion de fondos audiovisuales: bibliotecas y archivos sonoros con material en variedades siniticas pueden clasificar automaticamente grabaciones y generar metadatos de idioma para busqueda y preservacion.
- Moderacion y analisis de contenido en plataformas: deteccion de la variedad linguistica de videos subidos para aplicar politicas de contenido, subtitulado o recomendacion por comunidad linguistica.
- Investigacion en linguistica computacional: estudio de la discriminacion acustica entre variedades siniticas, evaluacion de representaciones ECAPA-TDNN sobre lenguas de bajos recursos y generacion de corpus etiquetados.
- Subtitulado automatico selectivo: en sistemas que ofrecen subtitulos solo en la variedad detectada, el clasificador evita generar subtitulos en mandarin para audio en min nan o hakka.
- Preprocesado de datasets de voz: filtrado y segmentacion de corpus multilingues para entrenar modelos ASR o TTS especificos, separando las tres clases antes del etiquetado manual.
- Analisis de audiencia y demografia linguistica: agregacion de estadisticas sobre la proporcion de cada variedad en un conjunto de emisiones o grabaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en FP32 para los pesos, sin contar activaciones).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, T4, A100 o H100 funcionan sin problema, aunque el modelo no aprovecha la capacidad de las GPU de gama alta.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: SpeechBrain (nativo), ONNX Runtime si se exporta, y contenedores Python con la libreria speechbrain. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; al ser un modelo convolucional pequeno se espera inferencia en tiempo real o superior en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tarea | Idiomas | Parametros | Licencia | Acceso |
|---|---|---|---|---|---|
| twmht/tw-lid-cmn-nan-hak | LID de variedades siniticas | zh, nan, hak | no disponible | no disponible | Restringido (gated) |
| speechbrain/lang-id-voxlingua107-ecapa | LID multilingue generica | 107 idiomas | no disponible | no disponible | Publico |
| whisper-large-v3 (deteccion de idioma) | LID integrada en ASR | ~99 idiomas | ~1.550 M | MIT (pesos) | Publico |
| facebook/mms-lid-256 | LID multilingue | 256 idiomas | no disponible | CC-BY-NC 4.0 | Publico |

El modelo de twmht se diferencia del checkpoint base de SpeechBrain por su especializacion en tres variedades siniticas, a costa de perder cobertura multilingue. Frente a detectores de idioma integrados en sistemas ASR como Whisper, ofrece una granularidad mayor en la distincion entre mandarin, min nan y hakka, aunque no proporciona transcripcion. La comparacion cuantitativa de precision no es posible porque no hay benchmarks publicados para este fine-tuning.

## Limitaciones y advertencias

- No se han publicado metricas de evaluacion, por lo que se desconoce la precision real del modelo en cada clase y el posible sesgo hacia una de las tres variedades.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar el despliegue automatizado.
- La licencia no esta disponible, lo que impide confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de integrarlo en produccion.
- Al derivar de VoxLingua107, el modelo puede heredar sesgos de ese corpus (predominio de audio de YouTube, desequilibrio por idioma y variedad, sesgos de genero y registro).
- La distincion entre min nan y hakka es acusticamente dificil y propensa a confusiones en audio ruidoso, con solapamiento de hablantes o segmentos muy cortos.
- No se documenta el volumen ni la procedencia de los datos de fine-tuning, lo que limita la evaluacion de su robustez y de su cobertura dialectal interna.
- El modelo solo clasifica; no transcribe ni traduce, por lo que necesita combinarse con un ASR especifico para cada variedad.
- No hay informacion sobre el rendimiento en audio de baja calidad, llamadas telefonicas o grabaciones con musica de fondo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twmht/tw-lid-cmn-nan-hak
- Modelo base: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Repositorio SpeechBrain: https://github.com/speechbrain/speechbrain
- Paper de ECAPA-TDNN (Desplanques et al., 2020): https://arxiv.org/abs/2005.07143
- Paper de VoxLingua107 (Valk y Alumae, 2021): https://arxiv.org/abs/2011.12998
