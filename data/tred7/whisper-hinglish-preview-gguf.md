# tred7/whisper-hinglish-preview-gguf

## Resumen

Whisper Hinglish preview en formato GGUF es una cuantización en un único fichero del modelo de reconocimiento automático de voz (ASR) Trelis/whisper-hinglish-preview, desarrollado originalmente por Trelis a partir de Whisper large-v3 de OpenAI y de un modelo de hindi de ARTPARK (IISc, proyecto Vaani). El modelo transcribe voz que mezcla hindi e inglés dentro de una misma frase (code-switching, o "hinglish"), detectando automáticamente el idioma de cada segmento y escribiendo el hindi en escritura devanagari y el inglés en alfabeto latino.

La contribución de esta variante, publicada por tred7, no es el entrenamiento sino la conversión: empaqueta los pesos en GGUF (~1,1 GB frente a los 6,2 GB del modelo base) y los redondea a 5 bits (Q5_0) para el motor transcribe.cpp, que no requiere Python. Además añade el token de código mixto (`mixedcode`, token 51866) y reasigna dos tokens especiales para que la interfaz del motor coincida con la que espera el modelo.

Es relevante porque reduce drásticamente el peso en disco y la VRAM necesaria para un modelo de ~1.540 millones de parámetros, y porque demuestra una práctica de conversión reproducible y documentada —con tablas de tasas de error por palabra (WER) y avisos explícitos— para modelos ASR multilingües. El autor advierte de que es un research preview de Trelis y que esta copia no está avalada por Trelis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) heredada de Whisper large-v3 |
| Parametros totales | 1.543.517.968 (~1,54 mil millones, según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible. Aviso del autor: máximo de 18 segundos de audio por pasada (el motor corta a 256 tokens) |
| Tipos de cuantizacion | GGUF Q5_0 (5 bits). No se ofrece GGUF Q8_0; el autor indica que con 8 bits hizo el mismo número de errores |
| Idiomas soportados | Hindi (hi) e inglés (en), incluyendo mezcla de ambos en una misma frase (hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`whisper-hinglish-preview-Q5_0.gguf`, 1.093.344.320 bytes, SHA-256 `88fb4862...`) |
| Libreria / motor | transcribe.cpp (probado con verse 0.6.0); incompatible con el formato de whisper.cpp |
| Tamano del repositorio | 1,1 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper: un transformer encoder-decoder orientado a ASR, heredada concretamente de Whisper large-v3 de OpenAI (proc. ~1.540 M de parámetros). Trelis partió a su vez de ARTPARK-IISc/whisper-large-v3-vaani-hindi, el modelo de hindi del proyecto Vaani, y lo afinó para transcribir habla híbrida hindi-inglés añadiendo un token especial de código mixto (`mixedcode`).

Esta copia GGUF no realizó entrenamiento alguno: sólo se convirtieron los pesos de Trelis (`Trelis/whisper-hinglish-preview`, commit `eab1188...`) a GGUF y se redondearon a Q5_0; la configuración y el vocabulario provienen del fichero de Whisper large-v3 de handy-computer. Se añadió el token `<|mixedcode|>` como token 51866 y se renombraron/reasignaron dos tokens especiales para que la secuencia que pide el motor (`<|transcribe|>` seguido de `<|notimestamps|>`) se corresponda con la que el modelo espera (`<|mixedcode|>` antes de `<|transcribe|>`). Un efecto colateral documentado: una palabra rusa ("пожалуйста") quedó sin significado semántico y se usa como prefijo para forzar puntos de corte de frase; sin ese prefijo, 53 de 60 textos ingleses terminaron con punto frente a 57 de 60 con él. Sin el token de código mixto, la tasa de error en palabras mixtas pasó del 7,3 % al 20 % (según el propio autor).

## Capacidades

- Reconocimiento automático de voz (ASR) sobre audio que mezcla hindi e inglés, incluso dentro de una misma oración.
- Detección automática del idioma por segmento: escribe hindi en devanagari e inglés en alfabeto latino sin configuración manual.
- Transcripción de inglés estadounidense, inglés indio, hindi cotidiano con anglicismos y habla mixta hindi-inglés.
- VAD implícita en la aplicación de dictado (cortes en pausas) descrita en las pruebas; el modelo corta a los 256 tokens por pasada.
- Ejecución sin Python mediante transcribe.cpp; no soporta tool calling, razonamiento multi-paso ni agentes (es un modelo puramente ASR).
- No incluye visión, audio de salida ni modo de pensamiento (etiquetas think inexistentes).
- Multilingüe limitado a los dos idiomas etiquetados (hi, en); el autor no documenta otros.

## Casos de uso

- Dictado en oficinas indias con terminología técnica en inglés: el modelo detecta el cambio de idioma por segmento y escribe la parte inglesa en latín y la hindi en devanagari, evitando transliteraciones erróneas.
- Subtitulado y transcripción de podcasts o entrevistas bilingües hindi-inglés con partición por pausas (VAD) externa antes de llamar al modelo, respetando el límite de 18 s por pasada.
- Atención al cliente en centros de contacto en India: transcripciones de llamadas donde el agente alterna hindi e inglés, con una tasa de error medida del 5,1 % sobre 753 clips de hindi cotidiano con palabras inglesas.
- Evaluación y carga de trabajo offline en portátiles sin GPU: el fichero Q5_0 ocupa 1,1 GB y el autor reporta 14–17 s para 8 s de audio en CPU, suficiente para transcripción diferida no interactiva.
- Despliegue en GPU de consumo (VRAM ~1,4 GB según el autor): aplicaciones de escritorio de dictado, transcripción de notas de voz o integración en editores con accent-latency baja.
- Pipeline para investigación ASR en code-switching: el repositorio sirve como base reproducible (GGUF + SHA-256 + avisos de reasignación de tokens) para comparar cuantizaciones o medir WER frente a Whisper large-v3 completo.
- Reconocimiento de voz en dispositivos con almacenamiento limitado: 1,1 GB frente a 6,2 GB permite embarcar el modelo en entornos con límite de espacio o de ancho de banda de descarga.

## Benchmarks y rendimiento

El autor reporta tasas de error en palabras (WER) medidas con este fichero Q5_0 en una aplicación de dictado que corta el audio en pausas:

| Conjunto de evaluación | Clips | Palabras erroneas |
|---|---:|---:|
| Inglés estadounidense (VoiceArena/Dictation_Dataset) | 151 | 2,7 % |
| Inglés indio (MonsoonASR Open ASR leaderboard en-IN) | 200 | 4,1 % |
| Hindi cotidiano con palabras inglesas (MonsoonASR Open ASR leaderboard hi-IN) | 753 | 5,1 % |
| Hindi e inglés mezclados (Trelis/CoSHE-500) | 100 | 7,3 % |

Advertencia del autor: en hindi y habla mixta una palabra cuenta como correcta si suena igual en cualquiera de las dos escrituras, por lo que estas cifras no son directamente comparables con las publicadas por Trelis. Además, pasar a 8 bits no redujo el número de errores. No se han publicado comparativas con Whisper large-v3 u otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1,4 GB en GPU con el fichero Q5_0 (dato del autor). No hay cifra publicada para otras cuantizaciones.
- GPU recomendadas: el autor indica que el modelo está pensado para tarjeta gráfica; cualquier GPU con ≥2 GB de VRAM libre es suficiente por tamaño, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc. no aparecen en la información proporcionada).
- GPU de consumo: sí cabe en tarjetas de consumo de forma holgada por el tamaño del fichero (1,1 GB); el autor no publica cuáles probó.
- CPU: funciona, pero lento: 14–17 segundos por 8 segundos de audio en el procesador de un portátil.
- Opciones de despliegue: transcribe.cpp 0.6.0 con `transcribe-cli -m whisper-hinglish-preview-Q5_0.gguf recording.wav`. El autor advierte que whisper.cpp usa otro formato y no puede leer este fichero. No se documenta soporte de vLLM, Ollama ni TGI (son motores de LLM, no aplicables a Whisper en este formato).
- Latencia y throughput: sólo los dos datos citados (18 s de audio máximo por pasada; 14–17 s de cómputo para 8 s de audio en CPU de portátil). No hay cifras de throughput en GPU.
- Límite operativo importante: no superar los 18 segundos de audio por llamada, porque el motor corta a 256 tokens y el devanagari consume muchos tokens por palabra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio maximo | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| tred7/whisper-hinglish-preview-gguf (esta ficha) | ~1,54 M | 18 s por pasada (256 tokens) | Hindi, inglés, mezcla | Apache 2.0 | GGUF Q5_0 (1,1 GB) | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Trelis/whisper-hinglish-preview | ~1,54 M (según modelo base) | No disponible | Hindi, inglés, mezcla | Apache 2.0 | No disponible (repo de 6,2 GB) | Hugging Face, modelo base oficial |
| ARTPARK-IISc/whisper-large-v3-vaani-hindi | No disponible | No disponible | Hindi | No disponible en esta ficha | No disponible | Hugging Face (modelo del que partió Trelis) |
| openai/whisper-large-v3 | ~1,55 M (large-v3) | 30 s por ventana (estándar Whisper) | Multilingüe (amplio) | No disponible en esta ficha | No disponible | Hugging Face / OpenAI |

No se dispone de datos de rendimiento ni de licencias concretas de las alternativas listadas más allá de lo referenciado en el model card de esta ficha, por lo que la comparativa es estructural y no de calidad.

## Limitaciones y advertencias

- Es una copia no oficial: el autor declara explícitamente que no la hizo ni aprobó Trelis; Trelis describe su modelo como research preview y esta copia queda congelada aunque se publique una versión posterior.
- Límite de audio de 18 segundos por pasada y tope de 256 tokens del motor: frases más largas deben trocearse previamente (por ejemplo, con VAD).
- El modelo deja de significar una palabra rusa ("пожалуйста"), que reutiliza como prefijo para insertar puntos de frase; si aparece al principio de la transcripción, hay que eliminarla manualmente.
- Reasignación de tokens especiales: el token `<|mixedcode|>` y el orden de `<|transcribe|>`/`<|notimestamps|>` han sido alterados respecto al modelo base; herramientas que esperen el vocabulario original pueden fallar.
- Incompatibilidad con whisper.cpp: sólo funciona con transcribe.cpp (probado con 0.6.0).
- Rendimiento en CPU bajo (14–17 s por 8 s de audio), lo que limita el uso interactivo sin GPU.
- Tasas de error medidas con conjunto de evaluación propio y criterio de "palabra correcta si suena igual" en hindi/mezcla; no son comparables con WER estándar publicados por terceros.
- Idiomas limitados a hindi e inglés; sin soporte documentado para otras lenguas.
- Riesgo de alucinación y sesgo: propio de modelos ASR (inserciones plausibles en silencios o audio ruidoso) y de un modelo afinado con datos de India; no se proporcionan análisis de sesgos.
- Uso comercial: la licencia Apache 2.0 lo permite en principio, pero el modelo base procede de Whisper large-v3 y de un modelo de Vaani; conviene verificar las condiciones agregadas en los repositorios originales antes de producción.
- Sin datos de benchmarks comparativos con Whisper large-v3 ni otras alternativas; 0 descargas y 0 likes, lo que indica ausencia de validación pública.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tred7/whisper-hinglish-preview-gguf
- Modelo base oficial: https://huggingface.co/Trelis/whisper-hinglish-preview
- Commit concreto de los pesos base de Trelis: https://huggingface.co/Trelis/whisper-hinglish-preview/tree/eab1188fd2d0e91f2584229b32b3bfe1901c896c
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Fichero de configuración de Whisper large-v3 para transcribe.cpp: https://huggingface.co/handy-computer/whisper-large-v3-gguf
- Modelo de hindi de ARTPARK-IISc (proyecto Vaani): https://huggingface.co/ARTPARK-IISc/whisper-large-v3-vaani-hindi
- Whisper large-v3 de OpenAI: https://huggingface.co/openai/whisper-large-v3
- Dataset VoiceArena/Dictation_Dataset: https://huggingface.co/datasets/VoiceArena/Dictation_Dataset
- Dataset MonsoonASR Open ASR leaderboard (en-IN): https://huggingface.co/datasets/VoiceArena/MonsoonASR-Open-ASR-leaderboard-en-IN
- Dataset MonsoonASR Open ASR leaderboard (hi-IN): https://huggingface.co/datasets/VoiceArena/MonsoonASR-Open-ASR-leaderboard-hi-IN
- Dataset Trelis/CoSHE-500: https://huggingface.co/datasets/Trelis/CoSHE-500
- Licencia Apache 2.0 del repositorio: https://huggingface.co/tred7/whisper-hinglish-preview-gguf/blob/main/LICENSE
- Aviso de atribución del repositorio: https://huggingface.co/tred7/whisper-hinglish-preview-gguf/blob/main/NOTICE
