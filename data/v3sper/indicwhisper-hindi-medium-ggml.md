# V3SPER/indicwhisper-hindi-medium-ggml

## Resumen
IndicWhisper Hindi (Vistaar, Whisper medium) en formato GGML es una conversión no oficial del checkpoint `whisper-medium-hi_alldata_multigpu` de AI4Bharat, un modelo de reconocimiento automático del habla (ASR) especializado en hindi y afinado a partir de `openai/whisper-medium`. Lo publica el usuario V3SPER en Hugging Face con el objetivo de que pueda ejecutarse en `whisper.cpp` y en aplicaciones construidas sobre esa librería, sin modificar los pesos más allá de la conversión de formato y la cuantización.

El modelo mantiene la arquitectura Whisper medium de OpenAI, con 769 millones de parámetros, y produce transcripciones en hindi escritas en alfabeto devanagari. Su relevancia práctica radica en que permite desplegar ASR en hindi en dispositivos con recursos limitados (incluidos móviles) mediante ficheros GGML cuantizados de entre 539 MB y 1,53 GB, algo que el checkpoint original en PyTorch no ofrece de forma directa.

La conversión incluye tres variantes (Q5_0, Q8_0 y F16) con hashes SHA-256 publicados, y el autor documenta de forma detallada un modo de decodificación concreto (sin timestamps, idioma forzado a hindi) y una limitación conocida en ventanas largas y densas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper medium (transformer encoder-decoder de ASR) |
| Parametros totales | 769 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos (limite estandar de Whisper); limite de decodificacion de 220 pasos de muestreo por ventana en whisper.cpp |
| Tipos de cuantizacion | Q5_0, Q8_0, F16 |
| Idiomas soportados | Hindi (`hi`), salida en devanagari |
| Licencia | MIT |
| Formato de pesos | GGML (`.bin` para whisper.cpp) |

## Arquitectura y entrenamiento
El modelo es un Whisper medium estandar de OpenAI, afinado por AI4Bharat sobre datos de hindi como parte del proyecto Vistaar, descrito en el articulo "Vistaar: Diverse Benchmarks and Training Sets for Indian Language ASR" (Bhogale et al., Interspeech 2023). El checkpoint original se denomina `whisper-medium-hi_alldata_multigpu` y fue entrenado con el conjunto "alldata" de AI4Bharat para hindi.

La conversión a GGML no altera los pesos: solo cambia el formato y aplica cuantizacion. Un detalle técnico importante documentado por el autor es que el checkpoint fue afinado con la etiqueta think `<|notimestamps|>`, de modo que el modo con timestamps produce caracteres basura y texto repetido (en torno al 40 % de WER en las pruebas del autor). Por tanto, la decodificación debe realizarse siempre sin timestamps y forzando el idioma hindi.

## Capacidades
- Reconocimiento automático del habla en hindi con salida en escritura devanagari.
- Transcripcion de audio de 16 kHz mono (la CLI de whisper.cpp convierte la entrada automaticamente; las APIs de libreria esperan muestras float a 16 kHz mono).
- Ejecucion en `whisper.cpp`, `whisper.rn` (con matices, ver mas abajo) y `transcribe.cpp` v0.5.2.
- Funcionamiento en movil con el fichero Q8_0, recomendado por el autor para telefonos.
- No soporta generacion de timestamps fiables (el modelo no puede producirlos en el modo de decodificacion correcto).
- No dispone de traduccion a otros idiomas en este checkpoint; el autor indica forzar siempre hindi.

## Casos de uso
- Transcripcion de audio en hindi en aplicaciones moviles: con el fichero Q8_0 (823 MB) y `whisper.rn` o una build de whisper.cpp con `no_timestamps = true`, el modelo puede integrarse en apps Android/iOS para dictado o subtitulado de voz en hindi sin depender de la nube.
- Subtitulado de contenido en hindi en servidores modestos: usando el fichero Q5_0 (539 MB) o Q8_0 en CPU con whisper.cpp, se pueden procesar grabaciones divididas en pausas mediante VAD (por ejemplo, Silero VAD) para obtener transcripciones con marcas temporales aproximadas basadas en los limites de cada fragmento.
- Atencion al cliente en hindi: transcripcion de llamadas o mensajes de voz para su posterior analisis o enrutamiento, aprovechando que el modelo esta afinado especificamente sobre datos de hindi (incluidos dominios como Gram Vaani, con WER de 26,8 en el articulo original).
- Archivado y busqueda de grabaciones: transcripcion por lotes de audio en hindi para indexar contenido y permitir busqueda textual, con la precaucion de dividir el audio en fragmentos de menos de 18-20 segundos para evitar el corte de texto en ventanas densas.
- Investigacion en ASR para idiomas indios: reproduccion de los resultados del articulo Vistaar en un entorno ligero (GGML) sin necesidad de GPU ni de PyTorch, util para comparar cuantizaciones o segmentaciones.
- Prototipado de pipelines de voz en local: integracion en scripts o herramientas de escritorio que usen `whisper-cli` con `-l hi -nt -mc 0`, por ejemplo para generar actas o notas de reuniones en hindi sin enviar audio a servicios externos.
- Evaluacion de calidad de conversion GGML: el repositorio incluye hashes y pruebas de humo (9 clips de FLEURS en hindi) que permiten verificar que la conversion no degrada el modelo original de forma significativa.

## Benchmarks y rendimiento
El autor publica los WER del modelo original (articulo Vistaar, Tabla 3) para hindi:

| Conjunto | WER (%) |
|---|---|
| Kathbath | 10,3 |
| Kathbath-Hard | 12,0 |
| FLEURS | 11,4 |
| Common Voice | 15,0 |
| IndicTTS | 7,6 |
| MUCS | 12,0 |
| Gram Vaani | 26,8 |

Nota del autor: la Tabla 4 del articulo y la primera tabla del README de Vistaar intercambian las cifras de FLEURS y Common Voice (15,0 y 11,4).

Pruebas de humo de la conversion (FLEURS hindi, lectura):

| Configuracion | WER (%) |
|---|---|
| 9 clips, F16, ventanas fijas (original) | 10,47 |
| 9 clips, F16, cortes `prev-end` con Silero VAD | 7,09 |
| 9 clips, F16, cortes en punto medio | 12,84 |
| Clip unico de 80,6 s, F16, cortes en punto medio | 4,64 (original: 5,30) |
| 9 clips, F16, con `-mc 0` y limite de tokens elevado | 11,15 (frente a 13,85 sin elevar el limite) |
| Modo con timestamps (referencia del autor) | ~40 |

El autor indica que las tres cuantizaciones obtuvieron resultados similares en la prueba de humo en PC, pero Q5_0 fue peor que Q8_0 en telefono. No se publican cifras de latencia ni throughput.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: entre 539 MB (Q5_0), 823 MB (Q8_0) y 1,53 GB (F16) de pesos; el consumo total depende del runtime y del audio procesado.
- GPU recomendadas: no se especifican; whisper.cpp puede ejecutarse en CPU y en GPU compatibles con GGML. No hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo y en telefonos: el autor recomienda Q8_0 para moviles; Q5_0 es la opcion mas pequena.
- Opciones de despliegue: `whisper.cpp` (CLI `whisper-cli` y libreria), `whisper.rn` (0.7.4 no expone `no_timestamps`, por lo que requiere una build que lo active) y `transcribe.cpp` v0.5.2 (`--timestamps none -l hi`).
- Latencia y throughput: no disponibles. El autor advierte que `transcribe.cpp` limita la decodificacion a 256 tokens por ventana, por lo que el problema de ventanas largas aparece algo mas tarde.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| IndicWhisper Hindi medium GGML (este) | 769 M | Ventanas de 30 s | Hindi | MIT | GGML | Conversion no oficial de AI4Bharat; sin timestamps fiables |
| openai/whisper-medium | 769 M | Ventanas de 30 s | Multilingue | MIT | PyTorch, GGML (conversiones de terceros) | Modelo base; menos preciso en hindi que el afinado |
| AI4Bharat IndicWhisper Hindi (original) | 769 M | Ventanas de 30 s | Hindi | MIT (segun el repo de origen) | PyTorch | Checkpoint fuente; requiere entorno PyTorch |
| Whisper large-v3 | 1,55 B | Ventanas de 30 s | Multilingue | MIT | PyTorch, GGML | Mayor tamano y coste; no afinado especificamente en hindi |

No se dispone de comparativas directas con otros modelos ASR en hindi (por ejemplo, modelos de NVIDIA o de otras iniciativas) en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo fue afinado con la etiqueta think `<|notimestamps|>`: en modo con timestamps produce caracteres basura y texto repetido (en torno al 40 % de WER). Hay que desactivar timestamps y forzar hindi siempre.
- Limitacion conocida en ventanas largas y densas: whisper.cpp permite como maximo 220 pasos de muestreo por ventana de 30 s; el hindi en devanagari es denso en tokens (unos 11 tokens por segundo), por lo que en ventanas densas se pierde el final del habla. Se recomienda dividir el audio en pausas con VAD (limite de fusion de 18 s) o elevar el limite en la build de whisper.cpp.
- `whisper.rn` 0.7.4 no expone `no_timestamps`, que por defecto es `false`; `tokenTimestamps: false` no equivale a desactivar la decodificacion de timestamps.
- `transcribe.cpp` v0.5.2 limita la decodificacion a 256 tokens por ventana, por lo que el problema anterior aparece algo mas tarde.
- En telefono, Q5_0 obtuvo peor resultado que Q8_0; el autor recomienda Q8_0 para moviles.
- El modelo no puede producir timestamps propios; las marcas temporales solo pueden aproximarse a partir de los limites de los fragmentos generados por VAD.
- Es una conversion no oficial y no cuenta con el respaldo de AI4Bharat ni de OpenAI.
- No se han publicado datos sobre sesgos, tasa de alucinacion en dominios ruidosos ni comportamiento en audio rapido o sin pausas (el autor indica que los workarounds aun necesitan mas pruebas en esos escenarios).
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la calidad en produccion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/V3SPER/indicwhisper-hindi-medium-ggml
- Proyecto Vistaar (AI4Bharat): https://github.com/AI4Bharat/vistaar
- Articulo Vistaar (Interspeech 2023): https://www.isca-archive.org/interspeech_2023/bhogale23_interspeech.pdf
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Modelo base: https://huggingface.co/openai/whisper-medium
