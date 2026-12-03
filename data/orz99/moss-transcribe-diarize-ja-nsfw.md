# orz99/MOSS-Transcribe-Diarize-JA-NSFW

## Resumen

MOSS-Transcribe-Diarize-JA-NSFW es un ajuste fino (fine-tune) del modelo OpenMOSS-Team/MOSS-Transcribe-Diarize, un modelo de 0,9 mil millones de parametros especializado en reconocimiento automatico del habla (ASR) y diarizacion de hablantes. El autor del ajuste es el usuario de Hugging Face orz99, y el modelo esta pensado para transcribir audio en japones de dominio adulto (dialogo realista de accion real) manteniendo etiquetas de hablante (S01–S04) y marcas de tiempo precisas, sin degradar la transcripcion de japones cotidiano (SFW).

El modelo resuelve un problema concreto: los modelos ASR genericos tienden a sustituir vocabulario adulto explicito por eufemismos o a fallar en su reconocimiento, lo que arruina la transcripcion de material de ese dominio. Este fine-tune eleva la tasa de acierto en vocabulario explicito del 59,6 % (modelo base) al 97,3 % en audio real no visto, y reduce drasticamente las confusiones eufemisticas. Ademas mejora la diarizacion limitando el numero de hablantes por fragmento a un maximo de cuatro.

Arquitectura y contexto: se trata de un modelo transformer multimodal audio-texto de 908.513.280 parametros (BF16), con licencia Apache 2.0 y soporte exclusivo del idioma japones. Se distribuye en formato safetensors para transformers y existen cuantizaciones GGUF publicadas por terceros. Es relevante ahora porque cubre un nicho de transcripcion de audio de larga duracion con diarizacion robusta en un idioma y dominio muy especificos, donde los modelos generalistas fallan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal audio-texto (moss_transcribe_diarize) |
| Parametros totales | 908.513.280 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q4_K_M (GGUF, repo de terceros); BF16 nativo en safetensors |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF (BF16, F16, Q8_0, Q6_K, Q4_K_M) con mmproj-BF16 / mmproj-F16 |

## Arquitectura y entrenamiento

El modelo base MOSS-Transcribe-Diarize es un transformer multimodal que procesa audio (entrada a 16 kHz mono) y genera texto con marcas de tiempo y etiquetas de hablante. El fine-tune parte de ese modelo de 0,9B en BF16 y lo adapta al dominio adulto japones mediante ajuste supervisado sobre audio real de dialogo. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

Las innovaciones destacables documentadas son de inferencia y de comportamiento: diarizacion limitada a un maximo de cuatro hablantes por fragmento (el modelo base llegaba a sobre-segmentar hasta 8), higiene de texto anti-bucle a nivel de fuente, y preservacion del rendimiento SFW (cero falsos positivos NSFW en pruebas SFW no vistas, con perdida minima en JSUT y ReazonSpeech). Se recomienda decodificacion greedy con `repetition_penalty=1.10` y fragmentacion de 60–180 s.

## Capacidades

- Reconocimiento automatico del habla en japones de larga duracion con marcas de tiempo.
- Diarizacion de hablantes con etiquetas S01–S04 y limite de cuatro hablantes por fragmento.
- Reconocimiento reforzado de vocabulario adulto explicito japones (97,3 % de recall en audio real no visto).
- Transcripcion de japones cotidiano (SFW) sin falsos positivos NSFW.
- Procesamiento de audio a 16 kHz mono en WAV o FLAC.
- Generacion de texto condicionada por audio mediante plantilla de chat (audio + instruccion de texto).
- No se documenta soporte de tool calling, function calling, agentes ni vision.

## Casos de uso

- Transcripcion de material audiovisual adulto japones: el modelo mantiene el vocabulario explicito y evita eufemismos, lo que permite subtitular o archivar contenido de ese dominio con fidelidad.
- Diarizacion de conversaciones multi-hablante de hasta cuatro personas: util para separar intervenciones en entrevistas, podcasts o grabaciones de estudio con etiquetas S01–S04.
- Generacion de subtitulos con marcas de tiempo: la salida incluye timestamps que se pueden volcar directamente a formatos SRT o VTT.
- Analisis de audio de larga duracion por fragmentos de 60–180 s: el modelo tolera el troceado con decodificacion greedy y penalizacion de repeticion.
- Archivado y busqueda de contenido en japones: transcribir grandes volumenes de audio para indexacion y busqueda textual posterior.
- Control de calidad de transcripciones SFW: verificar que el ajuste no introduce falsos positivos NSFW en audio cotidiano (JSUT, ReazonSpeech).
- Investigacion en ASR de dominio: servir como punto de partida o referencia para estudiar adaptacion de dominio en japones con diarizacion.

## Benchmarks y rendimiento

Resultados publicados por el autor (decodificacion greedy, `repetition_penalty=1.10`):

| Benchmark | Modelo | CER micro | CER medio | MAE hablantes | Max hablantes | Recall explicito / FP |
|---|---|---:|---:|---:|---:|---|
| Adulto real no visto (12 clips) | Base MOSS | 49,82 % | 55,50 % | 0,33 | 3 | 59,6 % (87/146) |
| Adulto real no visto (12 clips) | JA-NSFW | 43,15 % | 48,46 % | 0,25 | 3 | 97,3 % (142/146) |
| SFW multi-hablante no visto (4 clips) | Base MOSS | 56,70 % | 54,98 % | 0,75 | 6 | 0 FP |
| SFW multi-hablante no visto (4 clips) | JA-NSFW | 54,35 % | 53,73 % | 0,25 | 4 | 0 FP |
| Voz adulta publica (Eroge-V2, 4 streams) | Base MOSS | 24,77 % | 26,73 % | 1,25 | 8 | 26/42 |
| Voz adulta publica (Eroge-V2, 4 streams) | JA-NSFW | 22,69 % | 24,96 % | 0,25 | 4 | 28/42 |
| JSUT basic5000 (30 clips) | Base MOSS | 10,80 % | 11,90 % | — | 1 | — |
| JSUT basic5000 (30 clips) | JA-NSFW | 11,60 % | 12,64 % | — | 1 | — |
| ReazonSpeech (30 clips) | Base MOSS | 18,97 % | 23,34 % | — | 2 | — |
| ReazonSpeech (30 clips) | JA-NSFW | 19,54 % | 24,85 % | — | 2 | — |

Prueba ciega de larga duracion (4 escenas de 5 minutos, 20 minutos en total, fragmentacion de 180 s):

| Metrica (total 4 escenas) | Base MOSS | JA-NSFW |
|---|---:|---:|
| Aciertos de palabras clave explicitas | 23 | 72 (3,1x) |
| Confusiones eufemisticas | 40 | 7 (-82,5 %) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,8–2 GB para los pesos (908M parametros en BF16), mas overhead de activaciones y audio; en la practica cabe en GPUs consumer de 4 GB o mas.
- Cuantizaciones GGUF (Q4_K_M, Q6_K, Q8_0) reducen aun mas el requisito, permitiendo ejecucion en CPU o GPUs de gama baja.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090); A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer sin problema, incluidas portatiles con 4–8 GB.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp / Ollama mediante los GGUF de jaykwok; vLLM y TGI no estan documentados para esta arquitectura custom.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| orz99/MOSS-Transcribe-Diarize-JA-NSFW | 908M | no disponible | ja | Apache 2.0 | ASR + diarizacion, dominio adulto japones |
| OpenMOSS-Team/MOSS-Transcribe-Diarize (base) | 908M | no disponible | ja (y otros) | Apache 2.0 | ASR + diarizacion general |
| jaykwok/MOSS-Transcribe-Diarize-JA-Anime | 908M | no disponible | ja | Apache 2.0 | ASR + diarizacion, dominio anime/visual novel |

No se dispone de datos de benchmarks de modelos de otras familias en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- Modelo especializado en japones; no soporta otros idiomas.
- Entrenado para dialogo adulto realista; para anime o visual novel se recomienda la variante JA-Anime.
- El CER en audio adulto real sigue siendo alto (43,15 % micro), por lo que la transcripcion no es perfecta y requiere revision humana.
- Riesgo de alucinacion y de bucles de repeticion en segmentos intensos; el autor recomienda `repetition_penalty=1.10` y una guarda de repeticion de tokens recientes (ventana 160).
- Contenido NSFW: el modelo esta marcado como `not-for-all-audiences`; su uso debe cumplir la legislacion aplicable y las politicas de la plataforma.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede estar sujeto a restricciones legales segun la jurisdiccion.
- No se documentan sesgos especificos mas alla del dominio de entrenamiento.
- La diarizacion esta limitada a un maximo de cuatro hablantes por fragmento; conversaciones con mas participantes pueden fusionarse.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orz99/MOSS-Transcribe-Diarize-JA-NSFW
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Cuantizaciones GGUF: https://huggingface.co/jaykwok/MOSS-Transcribe-Diarize-JA-NSFW-GGUF
- Edicion Anime: https://huggingface.co/jaykwok/MOSS-Transcribe-Diarize-JA-Anime
