# novatsingh9/NovaASR-Base-EN

## Resumen
NovaASR Base EN v1.5.0 es un checkpoint de reconocimiento automático de voz (ASR) en inglés, derivado por cuantización del modelo FUTO ACFT Whisper Base.en y empaquetado en un formato binario propio para un motor de inferencia nativo llamado NovaASR, desarrollado por el usuario novatsingh9. No introduce entrenamiento nuevo: su aportación es el runtime, la compresión INT8 y la política de decodificación, con foco en transcripción offline en CPU. El objetivo es ofrecer ASR en inglés ligero y ejecutable localmente sin dependencias de Transformers ni de los cargadores estándar de Whisper, que no pueden abrir el archivo de pesos directamente.

Técnicamente se trata de un transformer encoder-decoder estilo Whisper base: seis capas de encoder de audio, seis capas de decoder autorregresivo, anchura 512, ocho cabezas de atención y 51.864 filas de tokens. El checkpoint lógico contiene 72.602.624 elementos tensoriales (72.244.736 tras truncar las tablas de posición) y el archivo de pesos ocupa 77.046.440 bytes (aproximadamente 0,1 GB de repositorio). Es relevante para desarrolladores que necesitan un ASR inglés de bajo consumo de memoria que funcione en CPU en tiempo de más de 60× con un único worker.

La evaluación publicada por el autor se basa en 3.305 clips y 9,45 horas de audio de benchmarks públicos de Open ASR, medidos en CPU con un worker de cuatro núcleos lógicos, batch 16 y AVX-512 VNNI, con WER entre 3,65 % y 26,62 % según el conjunto de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder estilo Whisper base (6 capas de encoder de audio, 6 capas de decoder autorregresivo, anchura 512, 8 cabezas de atencion) |
| Parametros totales | 72.602.624 elementos tensoriales logicos (72.244.736 tras truncar tablas de posicion); el archivo de pesos pesa 77.046.440 bytes |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; Whisper base usa ventanas de audio de 30 s y 448 posiciones de texto, pero la model card solo indica que las tablas de posicion se han acortado |
| Tipos de cuantizacion | INT8 por bloques con escalas FP16 (`novaasr-q8.bin`); precision especifica con arrays auxiliares |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (con atribucion a FUTO; avisos de Whisper/OpenAI en los archivos de licencia) |
| Formato de pesos | Binario propietario de NovaASR (`novaasr-q8.bin`), incompatible con Transformers y con los cargadores estandar de Whisper |

## Arquitectura y entrenamiento
El modelo subyacente es FUTO ACFT Whisper Base.en, un fine-tuning de OpenAI Whisper para contexto dinamico de audio. NovaASR v1.5 no realiza entrenamiento nuevo y reutiliza el checkpoint convertido de la version v1.4; su contribucion propia es el runtime nativo, la compresion, la planificacion y la politica de decodificacion. El layout logico corresponde a seis capas de audio transformer y seis capas de decoder autorregresivo con anchura 512, ocho cabezas de atencion y 51.864 filas de tokens.

Las modificaciones respecto al modelo fuente incluyen cuantizacion INT8 por bloques con escalas FP16, arrays auxiliares especificos por precision, tablas de posicion mas cortas y un vocabulario compartido con 143.366 correcciones dispersas que recuperan exactamente los embeddings cuantizados previos. La cuantizacion es lossy. El runtime incorpora un estimador de cobertura preexistente de 19.968 pesos que ayuda a marcar posibles omisiones, y el motor ASR compara rutas de tokens alternativas y redecodifica tramos seleccionados. No combina transcripciones de reconocedores distintos. Los detalles de procedencia y composicion del dataset de entrenamiento no estan disponibles; el autor advierte de que no se puede descartar solapamiento con audio de evaluacion.

## Capacidades
- Transcripcion de voz a texto en ingles de forma offline y local.
- Deteccion y decodificacion de audio en MP3 o WAV PCM16 mono a 16 kHz en el runtime.
- Compresion INT8 con escalas FP16 para reducir memoria y permitir ejecucion en CPU.
- Comparacion de rutas de tokens alternativas y redecodificacion selectiva de tramos dentro del motor.
- Estimador interno de cobertura para marcar posibles omisiones de reconocimiento.
- Ejecucion mediante un binario de linea de comandos multiplataforma (Windows y Linux) con una sola orden.
- No soporta diarizacion, traduccion, tool calling, agentes ni vision segun la informacion disponible.

## Casos de uso
- Transcripcion de notas de voz en escritorio: el modelo puede procesar grabaciones cortas en MP3 o WAV de 16 kHz mono mediante `./novaasr novaasr-q8.bin speech.wav > transcript.txt`, con un consumo de RAM de en torno a 130-150 MiB por worker en CPU, adecuado para portatiles modestos.
- Subtitulado y archivado de reuniones en ingles: con 3,99 % de WER en VoxPopuli limpiado y 12,69 % en prefijos de AMI, sirve para generar transcripciones de actas y audio de reuniones donde se revisa el texto final.
- Dictado en aplicaciones de escritorio: el binario nativo y el formato binario compacto permiten integrarlo como proceso hijo invocado desde un editor o IDE sin cargar una pila de Python.
- Procesado por lotes de audio historico o corpora en CPU: el rendimiento medido de 55× a 74× RTFx con cuatro nucleos logicos y batch 16 lo hace viable para reprocesar horas de audio en servidores sin GPU.
- Revisión de audio financiero o empresarial en inglés: con 3,65 % de WER en SPGISpeech y 16,21 % en Earnings22, puede usarse para indexar llamadas de resultados y entrevistas, siempre con verificacion humana de cifras y nombres.
- Evaluacion reproducible de ASR en entornos restringidos: su protocolo publicado con hash SHA-256 del checkpoint, batch fijo y ajustes de decoder concretos permite comparar resultados en maquinas CPU compartidas tipo AMD EPYC.
- Transcripcion de audio con acentos indios en ingles: con 9,00 % de WER en prefijos de Monsoon English India, es una opcion para soporte y contenidos de ese dominio con revision posterior.

## Benchmarks y rendimiento
Resultados locales en CPU publicados por el autor (3.305 clips, 9,45 horas; un worker NovaASR, batch 16, AVX-512 VNNI, AMD EPYC 9V74). RTFx es duracion total de audio dividida por tiempo de pared de transcripcion.

| Conjunto de prueba | Clips | WER ↓ | Velocidad ↑ | RAM pico por worker |
|---|---:|---:|---:|---:|
| URGENT 2024 Clean | 1.000 | 9,45 % | 64,9× | 127,9 MiB |
| URGENT 2024 | 1.000 | 26,62 % | 62,7× | 128,0 MiB |
| VoxPopuli Cleaned AA | 628 | 3,99 % | 74,3× | 144,2 MiB |
| Earnings22 Cleaned AA | 341 | 16,21 % | 59,9× | 147,4 MiB |
| AMI Cleaned (prefijo) | 64 | 12,69 % | 62,7× | 141,9 MiB |
| GigaSpeech Cleaned (prefijo) | 64 | 6,74 % | 61,6× | 139,4 MiB |
| SPGISpeech (prefijo) | 64 | 3,65 % | 69,1× | 129,3 MiB |
| Monsoon English India (prefijo) | 64 | 9,00 % | 55,4× | 115,8 MiB |
| VoiceCodeBench (prefijo) | 16 | 12,53 % | 58,3× | 185,9 MiB |
| Voice Arena Entity (prefijo) | 64 | 21,16 % | 58,6× | 157,5 MiB |

Notas del autor: los prefijos parciales se seleccionaron en orden de repositorio y no deben usarse en promedios oficiales de leaderboard; Voice Arena Entity usa mapas oficiales de entidades con una puntuacion estricta de entidades del 42,05 %; no se ejecuto el juez CTEM de VoiceCodeBench; las dos pistas de entidades se excluyen del WER promedio por defecto; URGENT Clean es un split diagnostico; la duracion total incluye dos versiones de URGENT y no representa audio unico. No hay media oficial ni rango en leaderboards.

## Requisitos de hardware
- Inferencia en CPU: el archivo de pesos ocupa 77.046.440 bytes; el pico de RAM medido por worker esta entre 115,8 y 185,9 MiB segun el conjunto de prueba.
- Plataforma medida: host AMD EPYC 9V74 con Linux, cuatro nucleos logicos por worker y ruta AVX-512 VNNI.
- Rendimiento: entre 55,4× y 74,3× RTFx en las mediciones publicadas, incluyendo conversion a PCM.
- GPU: los objetivos GPU se compilaron pero no se probaron ni se publicaron mediciones; no hay requisitos de VRAM documentados.
- Windows: los binarios de Windows no se han probado en una maquina real segun el autor; Linux es la plataforma con evidencia de ejecucion.
- Despliegue: exclusivamente mediante el runtime nativo NovaASR (`NovaASR-1.5.0-runtime.zip`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni con cargadores de Transformers/Whisper.
- Inferencia automatica en el Hub: no soportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NovaASR Base EN v1.5.0 | 72,6 M elementos tensoriales logicos; INT8 | No disponible; Whisper base usa ventanas de 30 s | Apache 2.0 | Binario propietario con runtime propio | Solo ingles; sin diarizacion ni traduccion |
| Futo ACFT Whisper Base.en (modelo base) | 72,6 M segun conteo del autor (fuente) | No disponible en la informacion | No disponible en la informacion (avisos Apache/Whisper citeados) | Pesos en Hugging Face | Fuente directa del checkpoint cuantizado |
| OpenAI Whisper Base.en | 74 M aproximadamente, no confirmado en la informacion | Ventana de audio de 30 s (dato general, no de la model card) | MIT segun el proyecto Whisper, no citado aqui | Pesos estandar compatibles con Transformers | Whisper base.en es referencia habitual de ASR en ingles |

No se proporcionan comparativas directas de WER frente a otros sistemas en la model card; el autor indica que no combina transcripciones de otros reconocedores ni reclama rango en leaderboards.

## Limitaciones y advertencias
- Disenado solo para transcripcion en ingles; no ofrece traduccion ni diarizacion.
- Puede omitir frases completas y confundir acentos, nombres propios, numeros, siglas y voz con ruido.
- La model card recomienda verificar cualquier texto importante contra el audio.
- La cuantizacion INT8 es lossy; se recuperan exactamente los embeddings previos con 143.366 correcciones dispersas, pero puede haber perdida residual.
- La procedencia completa de los datos de entrenamiento no esta disponible y no se puede descartar solapamiento con audio de evaluacion.
- El formato de pesos es propietario: Transformers y los cargadores estandar de Whisper no pueden abrirlo; la inferencia automatica en el Hub no esta soportada.
- Los objetivos GPU se compilaron sin probarse y los binarios de Windows no se han validado en hardware real.
- No se reclama idoneidad para produccion por parte del autor.
- Las mediciones de WER se hicieron en un host CPU compartido; los tiempos varian con la carga y solo se registro una pasada valida por conjunto de datos.
- Restricciones de licencia: Apache 2.0 con atribucion a FUTO y avisos de Whisper/OpenAI; el codigo del runtime tiene avisos propios que hay que respetar.

## Enlaces
- Hugging Face: https://huggingface.co/novatsingh9/NovaASR-Base-EN
- Modelo base FUTO ACFT Whisper Base.en: https://huggingface.co/futo-org/acft-whisper-base.en
- Repositorio NovaASR: https://github.com/novatsingh/NovaASR
- Runtime 1.5.0 (Windows y Linux): https://github.com/novatsingh/NovaASR/raw/main/releases/NovaASR-1.5.0-runtime.zip
- Datos de benchmarks: https://github.com/novatsingh/NovaASR/blob/main/docs/results.csv
- Licencia ACFT: https://github.com/novatsingh/NovaASR/blob/main/licenses/LICENSE.ACFT
- Aviso de Whisper/OpenAI: https://github.com/novatsingh/NovaASR/blob/main/licenses/LICENSE.OpenAI
