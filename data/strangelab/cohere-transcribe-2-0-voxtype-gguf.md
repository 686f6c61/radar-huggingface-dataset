# strangelab/Cohere-Transcribe-2.0-Voxtype-GGUF

## Resumen

Cohere Transcribe 2.0 Voxtype GGUF es una cuantizacion mixta en formato GGUF del modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 (CohereLabs), preparada por Strange Lab para su uso directo con Voxtype, una herramienta de dictado local para Linux. El archivo empaqueta el modelo de 2B parametros en un unico fichero de 1,59 GB con precision mixta Q4_K/Q8_0, pensado para equipos con poca memoria que no pueden cargar la variante Q8 completa de 2,35 GB.

La relevancia practica del modelo reside en que permite dictado multilingue (ingles, aleman, frances y espanol) completamente local, sin servidor de transcripcion separado, y con una huella de memoria de aproximadamente 1,8 GiB de pico residente segun las mediciones del autor. No se trata de un paquete de llama.cpp server, sino de un fichero consumido por el motor nativo de Voxtype.

El modelo base tiene 2.147.302.279 parametros, licencia Apache 2.0 y esta orientado exclusivamente a automatic-speech-recognition, no a generacion de texto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automatico del habla (ASR); detalles de arquitectura interna no disponibles en la informacion proporcionada |
| Parametros totales | 2.147.302.279 (2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de audio no especificada) |
| Tipos de cuantizacion | GGUF con precision mixta Q4_K/Q8_0 (104 tensores Q5_K sustituidos por Q8_0, 1.675 tensores verificados frente a Q4_K_M) |
| Idiomas soportados | Ingles (en), aleman (de), frances (fr), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 1,59 GB) |

## Arquitectura y entrenamiento

El modelo base es CohereLabs/cohere-transcribe-2.0, un sistema de reconocimiento automatico del habla con 2.147 millones de parametros. La informacion disponible no detalla la arquitectura interna (tipo de encoder/decoder, mecanismo de atencion ni datos de entrenamiento), por lo que estos datos deben considerarse no disponibles.

La version publicada por Strange Lab no implica reentrenamiento alguno: parte de la conversion Q4_K_M de Handy (handy-computer/cohere-transcribe-2.0-gguf) y sustituye los 104 tensores de tipo Q5_K, que Voxtype 1.4.2 rechaza (tensor type 13), por tensores Q8_0 equivalentes. Los 1.675 tensores restantes se verificaron frente a la conversion Q4_K_M original. El resultado es un fichero de precision mixta que el motor nativo de Voxtype puede cargar en CPU.

## Capacidades

- Transcripcion de voz a texto en cuatro idiomas: ingles, aleman, frances y espanol.
- Dictado local en Linux sin necesidad de servidor de transcripcion externo.
- Integracion con Voxtype 1.4.2 mediante motor nativo en CPU.
- Seleccion explicita del idioma hablado mediante configuracion (`en`, `de`, `fr`, `es`).
- Transcripcion desde fichero de audio (WAV mono a 16 kHz) mediante el comando `voxtype transcribe`.
- Soporte de insercion de texto mediante xdotool y fallback a portapapeles con xclip.
- Tags del repositorio orientados a ARM64 y Linux.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo exclusivamente ASR.

## Casos de uso

- Dictado en editores de texto en Linux: configurar Voxtype con el modelo y dictar directamente en el cursor del editor; el modelo transcribe la voz y la herramienta inserta el texto. Adecuado por su bajo consumo de memoria (1803 MiB de pico medidos).
- Transcripcion de audiolibros y grabaciones cortas: el autor lo evaluo con lecturas de audiolibros de 4 a 20 segundos; sirve para convertir notas de voz en texto en equipos ARM64.
- Entornos con poca RAM: con un pico de 1,8 GiB frente a 2,76 GiB de la variante Q8 2B, es la opcion intermedia entre la variante Q8 y el modelo Nano (697 MiB de pico) para maquinas limitadas.
- Flujos de trabajo multilingues en oficina: dictado en espanol, frances, aleman o ingles cambiando el parametro `language` en config.toml.
- Automatizacion por linea de comandos: procesar ficheros WAV mono a 16 kHz con `voxtype transcribe` dentro de scripts de conversion de audio a texto.
- Pruebas y prototipos en CPUs ARM64 virtuales: el autor valido el modelo en tres CPUs ARM64 virtuales con 6 GiB de RAM, lo que lo hace util para entornos de desarrollo con recursos restringidos.
- Alternativa sin servidor en infraestructura de escritorio: elimina la necesidad de desplegar un servicio de transcripcion dedicado en equipos individuales.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por terceros). La evaluacion se realizo con Voxtype 1.4.2 en tres CPUs ARM64 virtuales con 6 GiB de RAM, sobre 48 clips (12 por idioma) de audiolibros: LibriSpeech clean validation para ingles y Multilingual LibriSpeech dev para frances, aleman y espanol.

| Idioma | Palabras de referencia | Errores mezcla Q4_K/Q8_0 | Errores Q8 2B | Errores Nano |
|---|---:|---:|---:|---:|
| Ingles | 258 | 0 | 0 | 0 |
| Frances | 457 | 17 | 17 | 22 |
| Aleman | 374 | 7 | 7 | 8 |
| Espanol | 405 | 8 | 9 | 12 |
| Total | 1.494 | 32 | 33 | 42 |

| Metrica | Valor |
|---|---|
| WER agrupado (pooled) mezcla Q4_K/Q8_0 | 2,142 % |
| WER agrupado Q8 2B | 2,21 % |
| WER agrupado Nano | 2,81 % |
| Coincidencia de texto exacta mezcla vs Q8 2B | 45 de 48 clips |
| Intervalo bootstrap 95 % (mezcla vs Q8) | -0,21 a 0,00 puntos porcentuales |
| Intervalo bootstrap 95 % (mezcla vs Nano) | -1,40 a 0,00 puntos porcentuales |
| Memoria residente pico mediana (mezcla) | 1.803 MiB |
| Memoria residente pico mediana (Q8 2B) | 2.764 MiB |
| Memoria residente pico mediana (Nano) | 697 MiB |

El autor advierte que un solo error de diferencia no establece una ventaja de precision y que el solapamiento con datos de entrenamiento es desconocido. No hay datos de latencia ni de throughput mas alla de estas mediciones.

## Requisitos de hardware

- Memoria: pico residente mediano de 1.803 MiB medido durante dictado (excluye arranque y no es un minimo de RAM); el fichero ocupa 1,59 GB en disco.
- CPU: probado con exito en tres CPUs ARM64 virtuales con 6 GiB de RAM usando el motor nativo de Voxtype en Debian ARM64.
- GPU: no disponible; el autor solo probo motor CPU nativo, no se documenta uso de GPU.
- Cabe en equipos de escritorio y portatiles con 4 GiB de RAM o mas; la variante Nano (697 MiB pico) queda para equipos con menos memoria.
- Despliegue: Voxtype 1.4.2 o superior en Linux (X11 probado). No es un paquete de llama.cpp server ni se documenta compatibilidad con vLLM, Ollama ni TGI.
- Dependencias de escritorio en X11: xdotool para escritura directa y xclip para fallback a portapapeles; sin xclip, los textos con caracteres no ASCII (frances, aleman, espanol) no se insertaron en las pruebas del autor.
- Latencia y throughput: no disponibles; solo se midio memoria y exactitud.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Pico de memoria medido | WER agrupado | Licencia | Uso |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Voxtype GGUF (Q4_K/Q8_0) | 2B | GGUF | 1.803 MiB | 2,142 % | Apache 2.0 | Voxtype en Linux |
| Cohere Transcribe 2.0 Q8 2B (misma base, cuantizacion Q8) | 2B | GGUF | 2.764 MiB | 2,21 % | Apache 2.0 | Voxtype en Linux |
| Cohere Transcribe 2.0 Nano (variante pequena) | No disponible | GGUF | 697 MiB | 2,81 % | Apache 2.0 | Voxtype en Linux |

Alternativas de otros desarrolladores (Whisper, etc.): no disponibles en la informacion proporcionada. Voxtype 1.4.2 arranca con Whisper por defecto en un perfil limpio, pero no se aportan datos comparativos de rendimiento.

## Limitaciones y advertencias

- Evaluacion limitada: solo 48 clips de audiolibros en cuatro idiomas, una muestra por hablante; no se probo conversacion general ni otras condiciones acusticas.
- Solapamiento con datos de entrenamiento desconocido; los WER pueden no ser representativos en dominios fuera de audiolibros.
- Requiere seleccionar el idioma explicitamente; no se documenta deteccion automatica de idioma.
- En X11, con xdotool solo, los textos con caracteres no ASCII (frances, aleman, espanol) no se insertaron; es necesario instalar xclip y configurar driver_order y fallback_to_clipboard.
- El fallback a portapapeles sustituye el contenido del portapapeles; precaucion con historial de portapapeles al dictar texto sensible.
- El detector de energia puede descartar grabaciones muy silenciosas; duplicar la amplitud recupero las palabras en la prueba, pero el exceso de ganancia puede saturar.
- No es un paquete de llama.cpp server; no se documenta uso con vLLM, Ollama ni TGI.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar NOTICE y LICENSE y las atribuciones a CohereLabs y a Handy.
- Los resultados de benchmarks fueron declarados por el autor y marcados como no verificados ("verified": false).

## Enlaces

- [Hugging Face: strangelab/Cohere-Transcribe-2.0-Voxtype-GGUF](https://huggingface.co/strangelab/Cohere-Transcribe-2.0-Voxtype-GGUF)
- [Modelo base: CohereLabs/cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- [Conversion Q4_K_M de Handy](https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf/tree/c5ee570b152bafdede71a08da15a10526d889209)
- [Dataset LibriSpeech clean validation](https://huggingface.co/datasets/openslr/librispeech_asr)
- [Dataset Multilingual LibriSpeech dev](https://huggingface.co/datasets/facebook/multilingual_librispeech)
- NOTICE y LICENSE incluidos en el repositorio del modelo
- SHA-256 del fichero: `b72ba444273b4f14499a51a831110c7a69acfb4eb751c14a65f9dc8e0c7aac06`
