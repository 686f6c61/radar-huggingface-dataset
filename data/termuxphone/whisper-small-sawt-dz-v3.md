# Termuxphone/whisper-small-sawt-dz-v3

## Resumen

Sawt-DZ v3 es un modelo de reconocimiento automatico del habla (ASR) derivado de OpenAI Whisper Small, afinado por Tawfik Atti (usuario Termuxphone) sobre corpus de arabe argelino dialectal (darja) de varias regiones del pais. Su proposito es ofrecer transcripcion de voz en entornos sin conectividad, con especial enfasis en dispositivos Android de gama baja ejecutando whisper.cpp bajo Termux. El modelo parte de los 241,7 millones de parametros de whisper-small y se distribuye cuantizado en formato GGML Q5_0 con un peso de 174,61 MB, lo que lo hace viable en hardware movil modesto.

La relevancia del proyecto radica en la escasez de sistemas ASR publicos que cubran el darja argelino, una variedad oral sin ortografia estandarizada y con fuerte variacion regional. El autor reporta una tasa de error de caracteres (CER) del 30,14 % sobre un conjunto de evaluacion propio de 25 muestras, con precisiones por region que oscilan entre el 66,6 % de Skikda y el 98,1 % de Tebessa. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Se trata de un proyecto individual, no de un lanzamiento corporativo, con un volumen de descargas bajo (64) y sin likes, lo que conviene tener en cuenta al valorar su madurez y el alcance de su validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por defecto en Whisper) |
| Tipos de cuantizacion | GGML Q5_0 (5 bits); repo incluye safetensors sin cuantizar |
| Idiomas soportados | arabe (darja argelina); etiqueta de idioma `ar` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGML/GGUF (whisper.cpp) |
| Modelo base | openai/whisper-small |
| Tamano del repo | 1,9 GB |
| Tamano del peso cuantizado | 174,61 MB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura original de Whisper Small: un transformer encoder-decoder con atencion completa, entrenado originalmente por OpenAI para transcripcion y traduccion multilingue sobre audio de 16 kHz con ventanas de 30 segundos. El afinamiento se realizo sobre los corpus Termuxphone/dialects-ai-foundry y Termuxphone/sawt-dz-combined, que segun la model card recogen habla de multiples regiones argelinas (Tebessa, El Bayadh, Batna, Sidi Bel Abbes, Djelfa, Skikda). No se especifican en la informacion disponible el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; en un modelo ASR de este tipo lo habitual es entrenamiento supervisado con pares audio-transcripcion, pero el autor no lo detalla.

La innovacion principal no esta en la arquitectura sino en el empaquetado para edge: la cuantizacion Q5_0 reduce el peso a 174,61 MB y el autor documenta ajustes de inferencia en whisper.cpp (decodificacion greedy con `-bs 1 -bo 1`, cuatro hilos con NEON/DOTPROD y `--audio-ctx` dinamico) que, segun sus mediciones, producen una aceleracion de 3,65x frente a la configuracion por defecto. Tambien menciona normalizacion de texto arabe para el calculo de metricas, dado que el darja carece de ortografia estandar.

## Capacidades

- Transcripcion de voz a texto en arabe dialectal argelino (darja), con etiqueta de idioma `ar`.
- Ejecucion offline en dispositivos Android de gama baja mediante whisper.cpp y Termux.
- Inferencia cuantizada en 5 bits con huella de memoria reducida (174,61 MB de pesos).
- Procesamiento de audio en ventanas de hasta 30 segundos por segmento (herencia de Whisper).
- Decodificacion greedy configurable y ajuste dinamico del contexto de audio.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Transcripcion offline en Android de gama baja: el modelo cabe en 174,61 MB y se ejecuta con whisper.cpp en un MediaTek Helio G88, por lo que sirve para dictado o notas de voz sin conexion en telefonos economicos.
- Aplicaciones de campo sin cobertura: tecnicos, periodistas o personal sanitario en zonas rurales argelinas pueden transcribir entrevistas in situ sin depender de la nube.
- Subtitulado de contenido audiovisual en darja: integrable en pipelines locales que generen subtitulos para videos en arabe dialectal argelino, un idioma poco cubierto por ASR comerciales.
- Digitalizacion de archivos orales: transcripcion de poesia popular, refranes y narrativa oral, ambitos en los que el autor reporta precisiones de hasta el 100 % en El Bayadh y 92,5 % en Sidi Bel Abbes.
- Asistentes de voz embebidos: como componente ASR en aplicaciones de movilidad o domotica que requieran privacidad y no puedan enviar audio a servidores externos.
- Investigacion linguistica sobre darja: generacion de transcripciones aproximadas para analisis de variacion regional, con la cautela de que la ortografia no esta estandarizada y el CER medio es del 30,14 %.
- Prototipado rapido de ASR dialectal: al estar bajo Apache 2.0 y en formato GGML, sirve como base para afinamientos posteriores o para comparar con otros dialectos arabes.

## Benchmarks y rendimiento

Evaluacion del autor sobre `splits/v4_clean/eval.jsonl` (N = 25 muestras), en un Infinix Hot 11S con MediaTek Helio G88, whisper-cli, 4 hilos, decodificacion greedy y contexto de audio dinamico:

| Metrica | Valor | Notas |
|---|---|---|
| Precision de caracteres (1 - CER) | 69,86 % | Picos del 85 % al 98 % en enunciados alineados |
| Tasa de error de caracteres (CER) | 30,14 % | Metrica principal para ortografia no estandarizada |
| Latencia media | 6.200 ms | Desde 3,9 s en clips de 2,5 s |
| Factor de tiempo real (RTF) | 1,31x | Aceleracion de 3,65x frente a la configuracion por defecto |

Precision por region: Tebessa 98,1 %; El Bayadh 84,4 % (hasta 100 % en poesia y refranes locales); Batna 75,0 %; Sidi Bel Abbes 70,8 % (hasta 92,5 % en habla narrativa); Djelfa 69,5 %; Skikda 66,6 % (hasta 90,0 % en segmentos limpios).

No se han publicado resultados comparativos con otros modelos ASR en la informacion disponible, ni metricas estandar como WER sobre corpus publicos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con pesos Q5_0 de 174,61 MB, la huella en memoria es del orden de cientos de MB, apta para CPU.
- GPU recomendadas: no se documentan; el modelo esta pensado para CPU (el autor lo evalua en un SoC movil con NEON/DOTPROD).
- Cabe en GPU de consumo: si, en cualquier GPU moderna con unos pocos cientos de MB libres, aunque el caso de uso objetivo es CPU.
- Despliegue: whisper.cpp (formato GGML), con comando de referencia `./whisper-cli -m ggml-whisper-small-sawt-dz-v3-q5_0.bin -f audio_16k.wav -l ar -nt -t 4 -bs 1 -bo 1 --audio-ctx 256`. No se documenta soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: RTF de 1,31x y latencia media de 6,2 s en Helio G88 con 4 hilos; en hardware de escritorio se espera bastante menos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Sawt-DZ v3 (este modelo) | 241,7 M | 30 s de audio por ventana | arabe (darja argelina) | Apache 2.0 | safetensors, GGML Q5_0 |
| openai/whisper-small | 244 M | 30 s de audio por ventana | multilingue (99 idiomas) | Apache 2.0 | safetensors, GGML |
| openai/whisper-base | 74 M | 30 s de audio por ventana | multilingue | Apache 2.0 | safetensors, GGML |

Frente a whisper-small original, Sawt-DZ v3 sacrifica cobertura multilingue a cambio de especializacion en darja argelino y un empaquetado optimizado para edge; no hay datos publicos que permitan comparar su CER con el del modelo base en el mismo conjunto. Frente a whisper-base, ofrece mayor capacidad (241,7 M frente a 74 M parametros) a costa de mas computo. No se dispone de comparaciones con otros ASR especificos de dialectos arabes en la informacion proporcionada.

## Limitaciones y advertencias

- Validacion limitada: el benchmark se basa en 25 muestras de un conjunto propio, insuficiente para conclusiones robustas en produccion.
- CER medio del 30,14 %: inaceptable para muchas aplicaciones sin revision humana; la variacion regional es alta (del 66,6 % al 98,1 % de precision).
- Sesgo regional: el rendimiento depende de la zona y del estilo de habla; el habla espontanea, el ruido de fondo o los acentos no representados pueden degradar gravemente la transcripcion.
- Ortografia no estandarizada: el darja carece de convencion escrita, lo que complica la evaluacion y puede producir transcripciones inconsistentes entre ejecuciones o regiones.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible en segmentos de silencio o ruido; conviene aplicar deteccion de actividad vocal y revision.
- Cobertura linguistica: solo arabe; no se documenta rendimiento en otros idiomas ni en arabe estandar (MSA).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el proyecto tiene 64 descargas y ningun like, senal de baja validacion comunitaria.
- Sin datos sobre composicion del dataset de entrenamiento, lo que impide auditar posibles sesgos de genero, edad o procedencia.
- Formato: el peso principal esta en GGML Q5_0 para whisper.cpp; para otros frameworks habria que reconvertir desde los safetensors del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Termuxphone/whisper-small-sawt-dz-v3
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/Termuxphone/dialects-ai-foundry
- Dataset de entrenamiento: https://huggingface.co/datasets/Termuxphone/sawt-dz-combined
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
