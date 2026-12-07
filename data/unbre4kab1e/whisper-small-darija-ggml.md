# unbre4kab1e/whisper-small-darija-ggml

## Resumen

Whisper small darija ggml es una distribucion lista para usar del modelo de reconocimiento automatico del habla `Anass-Srk/fine-tuned-whisper-small-darija`, un Whisper small de OpenAI afinado sobre darija marroqui (الدارجة المغربية) y convertido al formato ggml para el runtime whisper.cpp. Lo publica el usuario unbre4kab1e bajo el paraguas de MyDeveloper, que lo utiliza como motor del modelo darija de Kalam, una aplicacion Android de teclado de voz y transcripcion totalmente offline.

El interes practico del artefacto no esta en la arquitectura, heredada integramente de Whisper small (transformer encoder-decoder de aproximadamente 244 millones de parametros), sino en el empaquetado: un unico binario ggml cuantizado a q5_1 de 190 MB que se ejecuta sin Python y sin GPU en telefonos y portatiles. Frente a los Whisper genericos, que sobre darija arrojan tasas de error por palabra superiores al 90 % en la evaluacion del autor, este modelo reporta un 19,3 % de WER y un 10,2 % de CER, una diferencia de un orden de magnitud.

Es relevante ahora porque cubre un nicho mal atendido, el habla dialectal arabe sin recursos estandarizados, con un formato de despliegue en el borde (on-device) y una licencia permisiva Apache 2.0. La contrapartida es una evaluacion con advertencias serias de fuga de datos y un alcance estrictamente limitado a darija en escritura arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small de OpenAI) |
| Parametros totales | aproximadamente 244 millones (Whisper small) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (ventana nativa de Whisper) |
| Tipos de cuantizacion | q5_1 (unica publicada en este repositorio) |
| Idiomas soportados | arabe (ar) y darija marroqui (ary); salida en escritura arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | ggml (binario whisper.cpp); origen en safetensors via Hugging Face Transformers |
| Tamano del repositorio | 0,2 GB |
| Tamano del fichero | 190.085.504 bytes (q5_1) |
| Frecuencia de muestreo de entrada | 16 kHz mono |
| Version de whisper.cpp | v1.9.6 |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper small sin modificaciones estructurales: un encoder-decoder transformer con atencion completa, entrenado originalmente por OpenAI para transcripcion y traduccion multilingue sobre ventanas de audio de 30 segundos. El autor del artefacto no altera pesos, solo el formato: parte de `Anass-Srk/fine-tuned-whisper-small-darija`, lo convierte a ggml en f16 con `models/convert-h5-to-ggml.py` de whisper.cpp y lo cuantiza a q5_1 con `whisper-quantize`.

El ajuste fino original se realizo sobre el corpus DVoice Darija v2.0, un conjunto de habla darija con licencia CC-BY-4.0. No se detallan en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; en un modelo de ASR ese tipo de alineamiento no es habitual. La innovacion tecnica del artefacto es de despliegue, no de modelado: la cuantizacion q5_1 reduce el modelo a 190 MB manteniendo una calidad que el autor considera suficiente para uso en produccion movil.

## Capacidades

- Transcripcion de voz a texto en darija marroqui escrita en alfabeto arabe.
- Ejecucion totalmente offline en Android, iOS, escritorio y linea de comandos mediante whisper.cpp.
- Carga directa con la API estandar de whisper.cpp (`whisper_init_from_file_with_params`) fijando `params.language = "ar"`.
- Procesamiento de audio de 16 kHz mono; acepta notas de voz de mensajeria una vez convertidas con ffmpeg.
- Transcripcion por segmentos con decodificacion greedy.
- No soporta tool calling ni function calling: es un modelo de ASR puro.
- No dispone de modo de razonamiento, vision ni audio generativo.
- Capacidad multilingue practicamente nula: el autor desaconseja explicitamente su uso para frances, ingles o arabizi.

## Casos de uso

- Teclado de voz offline en Android: es el caso de uso nativo del artefacto, integrado en la aplicacion Kalam. El modelo cabe en 190 MB y se ejecuta en CPU, por lo que permite dictado en darija sin conexion ni envio de audio a servidores externos.
- Transcripcion de notas de voz de mensajeria: el autor documenta el flujo con ffmpeg (`-ar 16000 -ac 1`) para convertir audios de WhatsApp y similares a WAV compatible antes de pasarlos por `whisper-cli`.
- Subtitulado de contenido audiovisual en darija: con la ventana de 30 segundos por segmento de Whisper, se puede segmentar y transcribir entrevistas, podcasts o videos cortos para generar subtitulos en escritura arabe.
- Digitalizacion de archivos orales: transcripcion por lotes de grabaciones de campo, entrevistas o material docente en darija para su indexacion y busqueda textual.
- Asistentes de voz locales con requisitos de privacidad: al no requerir red ni GPU, encaja en despliegues donde el audio no puede salir del dispositivo, como entornos sanitarios o administrativos.
- Prototipado e investigacion en ASR dialectal arabe: sirve como linea base cuantizada para comparar con modelos mayores, como el propio `whisper-large-v3-turbo-darija-ggml` del mismo autor, en tareas de reconocimiento de darija.
- Integracion en aplicaciones de escritorio multiplataforma: cualquier programa que enlace whisper.cpp puede cargar el binario ggml y ofrecer dictado en darija sin dependencias de Python.

## Benchmarks y rendimiento

Evaluacion del autor sobre 80 clips muestreados aleatoriamente (semilla 42) del split de test de DVoice Darija v2.0, transcritos con whisper.cpp con `-l ar` y decodificacion greedy. Texto normalizado antes de puntuar (sin diacriticos, tatweel, unificacion de formas de alef, ya, ta-marbuta y hamza, sin puntuacion).

| Modelo (ggml) | WER | CER |
|---|---|---|
| openai whisper base (q5_1) | 100,6 % | 61,6 % |
| openai whisper small (q5_1) | 94,4 % | 56,0 % |
| openai whisper large-v3-turbo (q5_0) | 93,1 % | 56,9 % |
| este modelo (q5_1) | 19,3 % | 10,2 % |

El propio autor advierte que la puntuacion es muy probablemente optimista: el modelo fuente se entreno sobre DVoice, el mismo corpus del conjunto de test, y sus salidas reproducen casi literalmente las transcripciones de referencia, incluidos errores evidentes de estas. Ademas, la darija carece de ortografia estandar, por lo que el WER penaliza variantes de escritura validas y el CER resulta mas significativo. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero q5_1 ocupa 190 MB y la inferencia en CPU necesita un margen adicional de memoria de trabajo, del orden de unos cientos de MB.
- GPU recomendadas: no aplica; whisper.cpp puede usar aceleracion opcional por CUDA, Metal o Vulkan, pero el modelo esta pensado para CPU.
- Cabe en cualquier GPU de consumo y, sobre todo, en telefonos Android e iOS y en portatiles modestos.
- Opciones de despliegue: whisper.cpp (CLI `whisper-cli` y API embebida), y cualquier aplicacion que enlace la libreria whisper.cpp; no se distribuye en formato GGUF para llama.cpp ni en otros runtimes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del dispositivo y del hardware de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER en darija (test del autor) | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-small-darija-ggml (este) | aprox. 244 M | 30 s por segmento | 19,3 % | Apache 2.0 | ggml q5_1 |
| openai/whisper-small | aprox. 244 M | 30 s por segmento | 94,4 % | Apache 2.0 | safetensors, ggml |
| openai/whisper-large-v3-turbo | aprox. 809 M | 30 s por segmento | 93,1 % | Apache 2.0 | safetensors, ggml |
| whisper-large-v3-turbo-darija-ggml (mismo autor) | aprox. 809 M | 30 s por segmento | no disponible | Apache 2.0 | ggml |

Los Whisper genericos, pese a ser multilingues, no reconocen darija de forma util: sus WER superan el 90 % en el mismo test. El modelo grande afinado a darija del mismo autor se recomienda para habla espontanea por producir grafias mas naturales, pero no publica cifras en la informacion disponible.

## Limitaciones y advertencias

- Solo darija en escritura arabe: no es adecuado para frances, ingles ni arabizi (darija en alfabeto latino).
- Es obligatorio forzar el idioma con `-l ar`; con deteccion automatica el modelo tiende a escribir otros idiomas foneticamente en letras arabes.
- Predominio de habla leida en el entrenamiento: se esperan mas errores en habla rapida, con ruido o con cambio de codigo.
- Riesgo de alucinacion de texto en silencios o musica, comun a todos los modelos Whisper; conviene recortar silencios y filtrar segmentos de baja confianza en produccion.
- La evaluacion publicada presenta fuga de datos entre entrenamiento y test, por lo que el 19,3 % de WER no debe tomarse como referencia de habla espontanea real.
- La ausencia de ortografia estandar en darija hace que el WER sobrestime el error; el CER es la metrica mas fiable.
- Licencia Apache 2.0 permisiva para uso comercial, heredada del modelo base de OpenAI; el runtime whisper.cpp es MIT y el corpus DVoice es CC-BY-4.0, que conviene citar.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay validacion comunitaria independiente del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unbre4kab1e/whisper-small-darija-ggml
- Modelo fuente afinado: https://huggingface.co/Anass-Srk/fine-tuned-whisper-small-darija
- Modelo base de OpenAI: https://huggingface.co/openai/whisper-small
- Runtime y herramientas de conversion whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Dataset de evaluacion DVoice Darija v2.0: https://huggingface.co/datasets/BrunoHays/DVOICEv2.0-Darija
- Modelo grande alternativo del mismo autor: https://huggingface.co/unbre4kab1e/whisper-large-v3-turbo-darija-ggml
