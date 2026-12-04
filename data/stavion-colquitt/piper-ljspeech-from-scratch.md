# Stavion-Colquitt/piper-ljspeech-from-scratch

## Resumen

piper-ljspeech-from-scratch es un modelo de sintesis de voz (text-to-speech) de un solo hablante en ingles estadounidense, entrenado integramente desde cero por Stavion-Colquitt sobre la arquitectura Piper VITS. A diferencia de la mayoria de voces Piper publicadas, que parten de checkpoints preentrenados o de fine-tuning sobre voces existentes, este modelo arranca de inicializacion aleatoria, lo que lo convierte en un caso de referencia util para quien quiera reproducir el pipeline completo de entrenamiento de una voz.

El modelo se distribuye como un unico fichero ONNX de 60,6 MiB (63.516.050 bytes) acompanado de su configuracion JSON, pensado para el runtime piper-tts. Genera audio mono a 22.050 Hz a partir de texto convertido a fonemas mediante espeak-ng con la voz `en-us` y un mapa de 166 identificadores de fonema. El repositorio ocupa 0,1 GB e incluye seis muestras WAV de prueba.

Su relevancia es doble: por un lado demuestra que es viable entrenar una voz Piper inteligible en un unico GPU de consumo domestico (2.209 epocas, unas 854 iteraciones por epoca); por otro, documenta de forma transparente el proceso, las metricas y las limitaciones, algo poco habitual en voces TTS de este segmento. La licencia GPL-3.0, heredada del codigo de entrenamiento de Piper, condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper, piper1-gpl), entrenamiento desde cero |
| Parametros totales | no disponible (pesos ONNX de 60,6 MiB, sin desglose publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase; entrada de texto linea a linea) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (en), variante en-US |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`en_US-ljspeech-scratch.onnx`) + JSON de configuracion |
| Frecuencia de muestreo | 22.050 Hz, mono, 16 bits |
| Voces | una sola hablante (femenina) |
| Fonemas | espeak-ng, voz `en-us`, mapa de 166 fonemas |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es una implementacion VITS dentro del framework Piper (repositorio OHF-Voice/piper1-gpl, commit `6565650f47648de2fb053f622544e46e32c9d0e7`). VITS es un modelo generativo condicional de extremo a extremo que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un decoder acustico neuronal con discriminadores adversarios en el entrenamiento. La salida se sintetiza directamente a forma de onda a 22.050 Hz sin vocoder externo. La entrada de texto se convierte a fonemas con espeak-ng, lo que fija el inventario fonetico y explica el comportamiento ante nombres propios desconocidos.

El entrenamiento se realizo desde inicializacion aleatoria, sin checkpoint preentrenado ni fine-tuning. Los datos son un subconjunto fijo de aproximadamente 8 horas de LJSpeech 1.1 (5.287 clips, dominio publico, una hablante femenina, ingles estadounidense, 22.050 Hz), construido una sola vez con `make_subset.py` (semilla 0, clips de 1 a 12 segundos) y congelado en `metadata_8h.csv`. Se completaron 2.209 epocas a unas 854 iteraciones por epoca en una unica GPU de consumo, con checkpoint final en la epoca 2208. La exportacion se hizo con `python -m piper.train.export_onnx`. No se documenta uso de RLHF ni DPO, algo coherente con un pipeline TTS supervisado de esta familia.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida WAV mono a 22.050 Hz.
- Conversion texto-fonema mediante espeak-ng con la voz `en-us`, lo que permite control indirecto de pronunciacion mediante respelling fonetico.
- Ejecucion en CPU sin GPU: factor de tiempo real medido de aproximadamente 0,2 en x86 (un segundo de computo por cada cinco de audio).
- Integracion directa con el runtime piper-tts 1.9.0 mediante el modulo `python -m piper`.
- Procesamiento por frases: el texto se introduce por stdin, una frase por linea.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.
- No dispone de control de estilo, emocion, velocidad por SSML avanzado ni cambio de hablante.

## Casos de uso

- Narracion de audiolibros y contenido largo: el modelo esta entrenado sobre LJSpeech, cuyo dominio es precisamente lectura de estilo audiolibro, por lo que encaja en la sintesis de parrafos narrativos en ingles con una voz femenina consistente.
- Asistentes de voz embebidos en dispositivos de bajo consumo: el factor de tiempo real de 0,2 en CPU y el peso de 60,6 MiB permiten ejecutarlo en una Raspberry Pi 5 (objetivo declarado por el autor, pendiente de benchmark oficial) sin acelerador.
- Generacion de avisos y locuciones en aplicaciones de escritorio: la integracion con piper-tts via CLI facilita invocar la sintesis desde scripts o servicios ligeros para leer notificaciones, correos o estados del sistema.
- Pruebas de accesibilidad y lectores de pantalla: al ser offline y no requerir GPU, sirve para prototipar lectura en voz alta en entornos sin conectividad o con requisitos de privacidad.
- Material educativo y demos de TTS: los seis WAV de muestra y el pipeline reproducible del repositorio companero permiten usar el modelo como referencia didactica de entrenamiento VITS desde cero.
- Generacion de voces para videojuegos o prototipos: util para placeholders de dialogo en ingles durante fases de desarrollo, con la salvedad de la licencia GPL-3.0.
- Investigacion en sintesis de voz: sirve como linea base reproducible para comparar tecnicas de entrenamiento desde cero frente a fine-tuning sobre voces Piper existentes.

## Benchmarks y rendimiento

| Metrica | Valor | Nota |
|---|---|---|
| val_mos (UTMOS, no reference) | 4,378 | Predictor neuronal automatico sobre audio de validacion; no es un test de escucha humana |
| Factor de tiempo real (RTF) | ~0,2 | Medido en CPU x86 dentro de la imagen Docker de entrenamiento; sin GPU |
| Latencia de ejemplo | 3,065 s de audio generados en 2,3 s | Incluye arranque, piper-tts 1.9.0, ejecucion limpia |
| MOS humano | no disponible | No se realizo evaluacion humana de inteligibilidad |
| Benchmarks en Raspberry Pi 5 | no disponible | Objetivo declarado pero no medido |

No se han publicado resultados de benchmarks comparativos (tipo MMLU, HumanEval o GSM8K) porque no aplican a un modelo TTS. La unica metrica objetiva es el UTMOS de validacion y el RTF en CPU.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia; el modelo corre en CPU. El fichero ONNX ocupa 60,6 MiB, por lo que la memoria RAM necesaria es del orden de unos cientos de MiB incluyendo el runtime.
- GPU recomendadas: no se requiere GPU. Cualquier GPU moderna (RTX 4090, A100, H100) aceleraria la sintesis pero no es el objetivo del modelo.
- GPU de consumo: cabe en cualquier equipo; el autor lo entreno en una unica GPU de consumo domestica no especificada.
- Despliegue: piper-tts 1.9.0 o superior (`pip install piper-tts`), invocacion `python -m piper -m en_US-ljspeech-scratch.onnx -c en_US-ljspeech-scratch.onnx.json -f out.wav`. Tambien puede integrarse via ONNX Runtime en aplicaciones propias.
- Latencia y throughput: RTF de aproximadamente 0,2 en CPU x86; generacion de 3,065 s de audio en 2,3 s incluyendo arranque. En Raspberry Pi 5 no hay cifras publicadas.
- Almacenamiento: repositorio de 0,1 GB; el modelo ONNX solo pesa 60,6 MiB.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Voces | Frecuencia | Licencia | Entrenamiento |
|---|---|---|---|---|---|---|
| piper-ljspeech-from-scratch | VITS (Piper) | en-US | 1 | 22.050 Hz | GPL-3.0 | Desde cero, 8 h LJSpeech |
| Voces Piper oficiales (p. ej. en_US-lessac-medium) | VITS (Piper) | en-US | 1 | 22.050 Hz | GPL-3.0 / MIT segun voz | Fine-tuning sobre checkpoints preentrenados |
| Coqui TTS (modelos VITS) | VITS | Multiples | Variable | 22.050 Hz | MPL-2.0 / otras | Preentrenados y fine-tuning |
| Kokoro TTS | StyleTTS2 / ISTFTNet | en y otros | Multiples | 24.000 Hz | Apache-2.0 | Preentrenado, mayor calidad |

La comparativa con voces Piper oficiales es la mas directa: comparten runtime y arquitectura, pero este modelo se distingue por el entrenamiento desde cero y por una documentacion de proceso mas exhaustiva. Frente a Coqui o Kokoro, la diferencia principal es la licencia (GPL-3.0 frente a permisivas) y el enfoque minimalista en CPU.

## Limitaciones y advertencias

- Nombres propios poco comunes se pronuncian mal: el autor documenta que "Stavion" suena como "Stahvion" porque espeak-ng adivina los fonemas. Solucion: respelling fonetico en la entrada (por ejemplo, "Stayvion").
- Solo ingles estadounidense y una unica hablante; no hay control de estilo, emocion ni cambio de voz.
- Dominio limitado a habla leida tipo audiolibro (LJSpeech); no se valido en otros registros (conversacional, susurros, gritos, dominios tecnicos).
- La metrica val_mos de 4,378 procede de un predictor UTMOS automatico y no de una prueba de escucha humana; no debe presentarse como MOS real.
- Riesgo de artefactos y pronunciaciones erroneas en texto fuera del vocabulario fonetico de espeak-ng; no se ha medido la tasa de error de palabra.
- Licencia GPL-3.0: el uso en productos propietarios o distribuidos sin liberar el codigo puede quedar restringido por las obligaciones de copyleft. Revisar el fichero NOTICE del repositorio para la lista completa de terceros (Piper, espeak-ng, LJSpeech).
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.
- No se ha publicado benchmark en Raspberry Pi 5 pese a ser el objetivo declarado; el RTF de 0,2 es una cifra x86 y puede no trasladarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stavion-Colquitt/piper-ljspeech-from-scratch
- Repositorio companero (codigo de entrenamiento, Dockerfile, export): https://github.com/Stavion-Colquitt/tts-from-scratch
- Piper (piper1-gpl, piper-tts): https://github.com/OHF-Voice/piper1-gpl
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- LJSpeech 1.1: https://keithito.com/LJ-Speech-Dataset/
