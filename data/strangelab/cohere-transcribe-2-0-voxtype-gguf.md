# strangelab/Cohere-Transcribe-2.0-Voxtype-GGUF

## Resumen

Cohere-Transcribe-2.0-Voxtype-GGUF es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla Cohere Transcribe 2.0, publicada por el usuario strangelab y empaquetada especificamente para su uso con Voxtype, un motor de dictado local para Linux. El archivo principal, `cohere-transcribe-2.0-Q4_K-Q8_0.gguf`, ocupa 1,59 GB y esta pensado como alternativa al archivo Q8 de 2,35 GB cuando la memoria disponible es limitada, manteniendo el modelo base de 2.147 millones de parametros.

El modelo resuelve la transcripcion de voz a texto de forma totalmente local, sin servidor de transcripcion separado, y esta validado en Linux ARM64 con X11, incluyendo arquitecturas Apple M4 mediante Metal. Soporta cuatro idiomas: ingles, aleman, frances y espanol. Su relevancia actual radica en que permite dictado offline con un modelo de 2B en equipos de consumo, con un WER combinado declarado del 2,142 % en 48 clips de cuatro idiomas.

La ficha describe el artefacto cuantizado y su integracion en Voxtype; los datos de arquitectura interna y entrenamiento del modelo base CohereLabs/cohere-transcribe-2.0 no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR base de CohereLabs; artefacto distribuido en GGUF) |
| Parametros totales | 2.147.302.279 (2,147 B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixta Q4_K-Q8_0 (archivo de 1,59 GB); el autor menciona tambien una variante Q8 de 2,35 GB y una opcion Nano de menor memoria |
| Idiomas soportados | Ingles (en), aleman (de), frances (fr), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico `cohere-transcribe-2.0-Q4_K-Q8_0.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 ni sobre sus datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de ajuste (RLHF, DPO, etc.) en la informacion proporcionada. El artefacto publicado es una cuantizacion mixta Q4_K-Q8_0 de ese modelo base, con relacion `base_model:quantized` declarada en los metadatos.

El empaquetado esta orientado a Voxtype, un motor de dictado nativo para Linux que ejecuta la inferencia en CPU o en Metal segun la configuracion. El autor documenta una comparativa de rendimiento entre ambos motores en un Apple M4: con `--cpu`, el tiempo mediano por comando WAV (incluyendo carga) es de 0,985 s, frente a 5,435 s en Metal, lo que supone un 82,8 % de tiempo ahorrado por clip con CPU. En las 12 muestras inglesas probadas, las transcripciones de CPU y Metal fueron identicas en 12 de 12 casos.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en ingles, aleman, frances y espanol.
- Dictado local en Linux sin servidor de transcripcion independiente.
- Ejecucion en CPU nativa y en Metal; el autor reporta ventaja de CPU sobre Metal en su entorno de prueba (Apple M4).
- Deteccion automatica de idioma (`language = "auto"`) y seleccion explicita por idioma (`en`, `de`, `fr`, `es`).
- Integracion con el filtrado de muletillas de Voxtype (`filter_filler_words`), con reglas especificas para aleman que preservan *er*, *um* y *eh*.
- Procesamiento de audio mono a 16 kHz en formato WAV mediante el comando `voxtype transcribe`.
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Dictado de texto en escritorio Linux: con `language` configurado y el cursor en un editor vacio, Voxtype transcribe frases habladas directamente al editor; el modelo de 1,59 GB cabe en equipos con memoria limitada donde el Q8 de 2,35 GB no es viable.
- Transcripcion por lotes de archivos WAV: el comando `voxtype transcribe example.wav` permite procesar grabaciones mono de 16 kHz sin levantar un servidor, util en scripts de linea de comandos.
- Dictado multilingue en entornos de desarrollo: soporte de en, de, fr y es con seleccion explicita de idioma, adecuado para equipos que alternan entre idiomas de trabajo.
- Uso en Linux ARM64 (por ejemplo, portatiles con SoC ARM): el autor valida el motor CPU nativo en Debian ARM64 con X11, lo que permite dictado en hardware sin GPU dedicada.
- Preservacion de palabras funcionales en aleman: con `[text] language = "de"` y `filter_filler_words = true`, el pipeline conserva *er*, *um* y *eh* reconocidos, relevante para dictado tecnico en aleman donde esas palabras forman parte de la frase ("um die Datenbank zu migrieren").
- Transcripcion de reuniones y audiolibros en ingles y aleman: el autor prueba dos extractos de reuniones AMI (ES2004b e IS1009b) y cuatro lecturas de audiolibros alemanes, escenario representativo de actas y subtitulado offline.
- Integracion en flujos de accesibilidad: dictado local sin enviar audio a la nube, con latencia inferior a 1 s por clip en CPU segun la medicion del autor.

## Benchmarks y rendimiento

Resultados declarados por el autor del artefacto (no verificados):

| Prueba | Metrica | Valor |
|---|---|---|
| LibriSpeech clean validation + MLS dev (48 clips, cuatro idiomas) | WER agrupado (%) | 2,142 |
| LibriSpeech clean validation (12 clips en, 12 hablantes, Blood Hex 4.0.0-beta.7, Apple M4) | Tiempo mediano comando WAV con `--cpu`, incluyendo carga (s) | 0,985 |
| Misma prueba | Tiempo mediano comando WAV en Metal, incluyendo carga (s) | 5,435 |
| Misma prueba | Tiempo ahorrado por clip con `--cpu` frente a Metal (%) | 82,8 |
| Misma prueba | Transcripciones identicas CPU/Metal | 12 de 12 |
| Misma prueba | WER en CPU sobre 190 palabras de referencia (%) | 0,526 |
| MLS aleman test (4 hablantes seleccionados, Voxtype 1.4.4 auto, Linux ARM64, editor GTK) | Objetivos reconocidos (*er* y *um*) de 6 pronunciados | 5 |
| Misma prueba | Retenidos con limpieza por defecto de 5 reconocidos | 0 |
| Misma prueba | Retenidos con filtro desactivado de 5 reconocidos | 5 |
| Misma prueba | Retenidos con limpieza alemana de 5 reconocidos | 5 |

Tabla complementaria de palabras que llegan al editor con ASR automatico:

| Palabras | Limpieza por defecto | Filtro desactivado | Limpieza alemana |
|---|---:|---:|---:|
| *er* y *um* alemanes | 0 | 5 | 5 |
| *uh* ingles | 0 | 5 | 0 |
| *um* ingles | 0 | 5 | 5 |

No hay datos de benchmarks del modelo base frente a otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: el archivo principal pesa 1,59 GB (cuantizacion mixta Q4_K-Q8_0); la variante Q8 ocupa 2,35 GB. El autor indica que el modelo de 2B es la opcion cuando el Q8 consume demasiada memoria y que la opcion Nano usa menos memoria aun.
- GPU recomendadas: no disponibles para CUDA; el autor solo documenta ejecucion en CPU y Metal (Apple M4).
- Cabe en hardware de consumo: si, segun el autor, en un Apple M4 y en Debian ARM64 con CPU nativa; no se especifican modelos de GPU NVIDIA.
- Opciones de despliegue: Voxtype (motor `engine = "cohere"`), instalacion manual con Hugging Face CLI (`hf download`). El autor advierte explicitamente de que "este archivo no es un paquete de servidor llama.cpp".
- Latencia y throughput: mediana de 0,985 s por comando WAV en CPU (incluyendo carga) y 5,435 s en Metal, sobre 12 clips ingleses de LibriSpeech clean validation en un Apple M4. No hay datos de throughput en tokens/s ni de VRAM medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/Cohere-Transcribe-2.0-Voxtype-GGUF (esta ficha) | 2,147 B | No disponible | WER 2,142 % en 48 clips de 4 idiomas; 0,526 % WER CPU en 12 clips ingleses | Apache 2.0 | Hugging Face, 2.843 descargas, 0 likes |
| Variante Q8 de Cohere Transcribe 2.0 para Voxtype | No disponible (mismo modelo base, 2,35 GB) | No disponible | No disponible | Apache 2.0 | Mencionada por el autor |
| Opcion Nano para Voxtype | No disponible (menor memoria) | No disponible | No disponible | No disponible | Mencionada por el autor |
| Whisper (instalado por defecto en Voxtype 1.4.2) | No disponible | No disponible | No disponible | No disponible | Incluido en Voxtype |

Comparativa cuantitativa con alternativas externas: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto es una cuantizacion mixta Q4_K-Q8_0, por lo que puede presentar perdida de precision frente al modelo base CohereLabs/cohere-transcribe-2.0; no se publican metricas comparativas entre cuantizaciones.
- La instalacion es manual: Voxtype 1.4.2 arranca con Whisper en un perfil limpio y este archivo debe descargarse e instalarse aparte.
- En Voxtype 1.4.4 la bandeja del sistema no ofrece selector de idioma para este archivo; el autor indica ejecutar `voxtype config select-model` y `voxtype config set cohere.language de` por separado y reiniciar.
- El filtrado por defecto de muletillas elimina palabras funcionales alemanas (*er*, *um*) y muletillas inglesas (*uh*, *um*); hay que configurar la limpieza alemana o desactivar `filter_filler_words`.
- En frases que mezclan idiomas, el autor reporta que el modo automatico renderizo parte de una frase en ingles como aleman en un ejemplo aleman-ingles.
- El WER de 2,142 % se mide sobre corpus de lectura limpia (LibriSpeech clean y MLS dev), lo que no representa condiciones de ruido, acentos o conversacion espontanea.
- El modelo cubre solo en, de, fr y es; no hay soporte de otros idiomas en los metadatos.
- Los resultados de benchmark estan declarados por el autor con `verified: false` y no han sido verificados de forma independiente.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion de avisos, pero no se han publicado datos del modelo base sobre sesgos, alucinacion o limitaciones de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-Voxtype-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset MLS: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Repositorio Voxtype (seleccion de idioma): https://github.com/peteonrails/voxtype
- Dataset ASR Code Switch (ejemplo aleman-ingles): https://huggingface.co/datasets/Perle-ai/ASR_Code_Switch
