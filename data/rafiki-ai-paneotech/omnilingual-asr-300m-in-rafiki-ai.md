# rafiki-ai-paneotech/omnilingual-asr-300m-in-rafiki-ai

## Resumen

Repositorio de notas de uso de Rafiki AI (PANEOTECH) sobre el modelo de reconocimiento automático del habla `facebook/omniASR-CTC-300M` de Meta, un modelo CTC de 300 millones de parametros orientado a transcripcion multilingue con enfasis en lenguas africanas. **Este repositorio no contiene pesos del modelo**: es una ficha de documentacion que describe como Rafiki AI lo integra, que mediciones ha hecho y donde falla. Los pesos deben descargarse de la pagina oficial de Meta.

El documento resulta relevante porque publica mediciones practicas de un modelo abierto de ASR en condiciones de despliegue real (solo CPU, cuatro hilos, cuantizacion int8 en ONNX via sherpa-onnx) sobre conjuntos publicos como FLEURS y WAXAL, incluyendo tasas de error por palabra (WER) y por caracter (CER) para ingles, frances, kiswahili, hausa, wolof, fula y amharico. Tambien documenta una estrategia de enrutado entre dos motores de ASR (Whisper small y Omnilingual) que puede servir de referencia a equipos que despliegan agentes conversacionales multilingues.

Su valor no es el de un modelo nuevo, sino el de un caso de estudio reproducible con cifras concretas de rendimiento, consumo de memoria (unos 1,5 GB con ambos motores cargados) y latencia (5 a 10 segundos para una nota de voz de 20 segundos en cuatro nucleos bajo carga).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (transcripcion directa sin decodificador autorregresivo), modelo `facebook/omniASR-CTC-300M` de Meta |
| Parametros totales | 300 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; en la practica el audio se trocea en fragmentos de 30 segundos o menos mediante Silero VAD |
| Tipos de cuantizacion | int8 (exportacion ONNX propia para sherpa-onnx) |
| Idiomas soportados | kiswahili (sw), hausa (ha), wolof (wo), fula (ff), amharico (am), ingles (en), frances (fr) |
| Licencia | Apache-2.0 (codigo y pesos, segun Meta; uso comercial permitido) |
| Formato de pesos | ONNX int8 (exportacion para sherpa-onnx); pesos originales de Meta no disponibles en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es un sistema de reconocimiento automatico del habla basado en CTC, la tecnica de Connectionist Temporal Classification, que alinea directamente la secuencia de audio con la secuencia de caracteres o subpalabras sin necesidad de un decodificador autoregresivo ni de un modulo de atencion adicional. Con 300 millones de parametros, es la variante mediana de la familia Omnilingual ASR de Meta (publicada junto con una version de 1B, misma licencia, y codigo en `facebookresearch/omnilingual-asr`).

En este repositorio no se detalla la composicion del dataset de entrenamiento, el numero de horas de audio, ni si hubo etapas de refinamiento posteriores (RLHF u otras). La unica informacion operativa es que el modelo se ejecuta con una exportacion ONNX int8 preparada para sherpa-onnx (proyecto k2-fsa, tambien Apache-2.0) y que no requiere token de idioma, lo que simplifica el enrutado cuando no se conoce la lengua del audio.

## Capacidades

- Transcripcion de voz a texto en siete idiomas: ingles, frances, kiswahili, hausa, wolof, fula (Pulaar y Pular) y amharico.
- Operacion sin token de idioma: el modelo no necesita conoceremos de antemano la lengua del audio.
- Procesamiento por lotes de voz en CPU, con cuantizacion int8 y ejecucion via ONNX Runtime / sherpa-onnx.
- Integracion con deteccion de actividad de voz (Silero VAD, licencia MIT) para partir audios largos en fragmentos de 30 segundos o menos.
- Salida sin puntuacion ni mayusculas: solo texto normalizado.
- Uso desde backends de agentes conversacionales que reciben notas de voz en aplicaciones de mensajeria (WhatsApp, Telegram).
- Combinacion con Whisper small en un patron de enrutado por idioma configurado o por deteccion sobre los primeros 30 segundos con umbral de confianza 0,6.
- No se documentan capacidades de diarizacion de hablantes, deteccion de emociones, identificacion de idioma independiente (salvo el enrutado heuristico descrito), vision ni audio generativo.

## Casos de uso

- Atencion al cliente por notas de voz en WhatsApp y Telegram: Rafiki AI transcribe la nota recibida y el agente responde en texto. El modelo es adecuado porque no exige token de idioma y su consumo de memoria (1,5 GB con ambos motores) cabe en un contenedor de CPU junto al LLM del agente.
- Enrutado multilingue entre motores de ASR: cuando el idioma del usuario esta configurado, el sistema deriva ingles y frances a Whisper small y el resto de lenguas a Omnilingual. Con confianza de 0,6 sobre los primeros 30 segundos, el router elige Whisper si detecta ingles o frances y Omnilingual en el resto; en las pruebas cubiertas (120 clips de ingles, frances, kiswahili y hausa) acerto el mejor motor en todos.
- Transcripcion de consultas en kiswahili y hausa con calidad decente: con 26,1 % y 35,8 % de WER respectivamente, es aproximadamente tres veces mejor que Whisper small (74,2 % y 88,3 %) en estas lenguas, lo que lo hace preferible en despliegues con predominio de estas comunidades.
- Agentes que confirman datos clave en lugar de transcribir literal: en wolof, fula y amharico los CER de 11 % a 19 % implican que la mayoria de palabras son reconocibles aunque la ortografia varie; el modelo sirve para un flujo como "resume y pregunta: he apuntado direccion X, confirmas" y no para actas literales.
- Despliegue en entornos sin GPU: con RTF de 0,27 a 0,33 en un servidor de CPU de 24 nucleos bajo carga y 5 a 10 segundos para 20 segundos de audio en cuatro nucleos, es viable en servidores modestos o en infraestructura de bajo coste.
- Prototipado de servicios de transcripcion para lenguas africanas de bajos recursos: si se parte de un presupuesto nulo, la combinacion de licencia Apache-2.0, exportacion int8 y ejecucion en CPU permite montar una linea de transcripcion en un repositorio sin dependencias propietarias.
- Evaluacion comparada de motores de ASR: el repositorio documenta resultados reproducibles sobre FLEURS y WAXAL que sirven a otros equipos como referencia antes de adoptar el modelo de 1B de la misma familia.

## Benchmarks y rendimiento

Mediciones publicadas por Rafiki AI tras pasar a minusculas y eliminar puntuacion; una lectura por frase, con las primeras 30 frases distintas de cada conjunto (20 para wolof, fula y amharico). RTF es tiempo de procesamiento dividido por duracion del audio, medido en un servidor de CPU de 24 nucleos bajo carga.

| Idioma | Conjunto de prueba | Clips | WER | CER | RTF |
|---|---|---|---|---|---|
| Ingles | FLEURS en_us | 30 | 24,8 % | 12,9 % | 0,32 |
| Frances | FLEURS fr_fr | 30 | 23,8 % | 7,8 % | 0,27 |
| Kiswahili | FLEURS sw_ke | 30 | 26,1 % | 8,2 % | 0,29 |
| Hausa | FLEURS ha_ng | 30 | 35,8 % | 10,1 % | 0,32 |
| Wolof | FLEURS wo_sn | 20 | 52,3 % | 17,0 % | 0,31 |
| Fula | WAXAL ful | 20 | 63,1 % | 16,5 % | 0,29 |
| Fula | FLEURS ff_sn | 20 | 71,5 % | 18,9 % | 0,33 |
| Amharico | WAXAL amh | 20 | 54,0 % | 17,9 % | 0,29 |
| Amharico | FLEURS am_et | 20 | 56,1 % | 11,0 % | 0,27 |

Comparacion directa recogida en el documento:

| Idioma | Whisper small (WER) | Omnilingual ASR 300M CTC (WER) |
|---|---|---|
| Kiswahili | 74,2 % | 26,1 % |
| Hausa | 88,3 % | 35,8 % |

No se han publicado resultados de otros benchmarks (como MMLU, HumanEval o GSM8K) en la informacion disponible; para ASR los datos pertinentes son WER y CER.

## Requisitos de hardware

- VRAM estimada: el modelo se ejecuta en CPU; no se especifica requisito de VRAM para uso en GPU. En el escenario documentado, con ambos motores cargados (Omnilingual y Whisper small), el consumo total de memoria es de aproximadamente 1,5 GB.
- GPU recomendadas: no disponibles; el despliegue documentado es exclusivamente en CPU.
- Cabida en GPU consumer: no aplica segun la documentacion; en CPU el consumo de memoria es compatible con equipos modestos.
- Opciones de despliegue: sherpa-onnx (k2-fsa) con modelo exportado a ONNX int8; integracion con Silero VAD para preprocesado. No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI (no aplican, al ser un modelo de audio).
- Latencia y throughput: RTF de 0,27 a 0,33 en un servidor de 24 nucleos bajo carga; una nota de voz de 20 segundos tarda entre 5 y 10 segundos en cuatro nucleos con carga. Con la version de 1B se espera mas precision a un coste de CPU unas tres veces mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Rendimiento (kiswahili/hausa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omnilingual ASR CTC 300M (Meta) | 300 M | fragmentos de 30 s o menos con VAD | WER 26,1 % / 35,8 % (FLEURS) | Apache-2.0 | pesos en pagina oficial de Meta |
| Omnilingual ASR CTC 1B (Meta) | 1 000 M | fragmentos de 30 s o menos con VAD | no medido por el autor | Apache-2.0 | pesos en pagina oficial de Meta |
| Whisper small (OpenAI) | no disponible en la informacion | 30 s por ventana | WER 74,2 % / 88,3 % (FLEURS); mejor en ingles y frances | no disponible en la informacion | disponible |
| Whisper small en Rafiki AI | no disponible en la informacion | 30 s por ventana | usado para ingles y frances | no disponible en la informacion | disponible en Hugging Face (`rafiki-ai-paneotech/whisper-small-in-rafiki-ai`) |

No se proporcionan cifras de otros motores comparables (por ejemplo, MMS o SeamlessM4T) en la informacion disponible.

## Limitaciones y advertencias

- Mediciones indicativas y no comparables a un benchmark formal: entre 20 y 30 frases leidas por idioma. No hay mediciones sobre audio real de clientes; el propio autor declara que no publica ninguna.
- Las notas de voz reales son mas ruidosas, mas cortas y suelen mezclar idiomas (por ejemplo, Sheng o kiswahili con ingles), condiciones fuera de las pruebas realizadas.
- Wolof, fula y amharico tienen errores altos: WER de 52 % a 72 % y CER de 11 % a 19 %. Servira para un agente que confirma datos al usuario, no para transcripcion literal.
- La salida no incluye puntuacion ni mayusculas.
- Las lenguas africanas cubiertas tienen normas ortograficas laxas, por lo que la variacion de grafia puede afectar a comparaciones automaticas.
- Restricciones de licencia: el modelo base y la exportacion ONNX se publican con Apache-2.0, con uso comercial permitido. Conviene revisar la licencia de los conjuntos de evaluacion: FLEURS es CC-BY-4.0 y WAXAL CC-BY-SA-4.0; esta ultima puede afectar a trabajos derivados si se reutiliza dicho material.
- El repositorio es documentacion, no artefacto desplegable: no contiene pesos. Cualquier uso debe descargar los pesos desde la pagina de Meta.
- No hay garantia de identificacion automatica de idioma; el enrutado descrito es heuristico y los conjuntos de wolof, fula y amharico no se probaron en modo deteccion.
- La latencia bajo carga alta puede ser peor de lo indicado, segun advierte el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rafiki-ai-paneotech/omnilingual-asr-300m-in-rafiki-ai
- Modelo base de Meta: https://huggingface.co/facebook/omniASR-CTC-300M
- Codigo de Omnilingual ASR: https://github.com/facebookresearch/omnilingual-asr
- Whisper small de Rafiki AI: https://huggingface.co/rafiki-ai-paneotech/whisper-small-in-rafiki-ai
- Conjunto de evaluacion FLEURS: https://huggingface.co/datasets/google/fleurs
- Indice de modelos abiertos para lenguas africanas de Rafiki AI: https://huggingface.co/datasets/rafiki-ai-paneotech/african-language-open-models
- Como Rafiki AI gestiona multiples idiomas: https://rafikiai.io/platform/multilingual.html
- Creacion de agentes en WhatsApp o Telegram: https://studio.rafikiai.io
