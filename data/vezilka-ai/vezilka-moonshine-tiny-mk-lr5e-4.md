# vezilka-ai/vezilka-moonshine-tiny-mk-lr5e-4

## Resumen

vezilka-moonshine-tiny-mk-lr5e-4 es un modelo de reconocimiento automatico del habla (ASR) para macedonio, desarrollado por VEZILKA, la antena nacional de fabrica de IA de Macedonia del Norte, liderada por la Facultad de Ingenieria Informatica de la Universidad Ss. Cyril and Methodius de Skopje. Se trata de un ajuste fino completo de Moonshine Tiny (UsefulSensors/moonshine-tiny), un modelo encoder-decoder transformer que opera directamente sobre la forma de onda a 16 kHz en lugar de sobre espectrogramas Mel de ventana fija.

El modelo resuelve la transcripcion de audio macedonio en texto con un coste computacional que crece con la duracion del audio, no con ventanas fijas de 30 segundos, lo que lo hace apto para CPU y dispositivos edge. Con solo 27,1 millones de parametros almacenados en float32, es un modelo extremadamente ligero orientado a despliegue de bajo coste.

Es relevante en el contexto del ecosistema de IA open source porque cubre un idioma de bajos recursos (macedonio) con datos de entrenamiento a gran escala (mas de 3 millones de clips por epoca, aproximadamente 5.000 horas) y una licencia permisiva Apache 2.0. La version publicada corresponde al checkpoint del paso 266.000 de un entrenamiento programado para 284.226 pasos (epoca 2,81), con una tasa de aprendizaje maxima de 5e-4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoonshineForConditionalGeneration: encoder-decoder transformer sobre forma de onda cruda a 16 kHz, 6 capas de encoder y 6 de decoder, hidden size 288 |
| Parametros totales | 27.092.736 (27,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de hasta 30 segundos por clip; decoder con 194 posiciones (transcripcion maxima de 192 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | macedonio (mk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine Tiny: un transformer encoder-decoder que consume la forma de onda cruda a 16 kHz en lugar de caracteristicas Mel precalculadas. Esta decision de diseno hace que el coste de computo escale con la longitud real del audio en vez de fijarse por ventana de 30 segundos, lo que reduce la latencia en audios cortos y permite ejecucion eficiente en CPU. La configuracion concreta es de 6 capas de encoder, 6 de decoder y un tamano oculto de 288, con 27,1 millones de parametros.

El entrenamiento consistio en un ajuste fino completo de todos los pesos de UsefulSensors/moonshine-tiny (revision 390624ed33d5) mediante Seq2SeqTrainer de Hugging Face Transformers. Se programaron 3 epocas (284.226 pasos de optimizador) con AdamW fusionado (beta1 = 0,9, beta2 = 0,999), batch de 32 clips en una sola GPU sin acumulacion de gradientes, longitud maxima de clip de 30 segundos y transcripcion maxima de 192 tokens. Los pesos publicados son el checkpoint del paso 266.000 (epoca 2,81). Los datos de entrenamiento suman aproximadamente 3,02 millones de clips macedonios por epoca: 1.018.523 clips (1.936,8 h) de grabaciones FINKI, 1.296.661 clips (1.881,3 h) de sesiones parlamentarias, 691.550 clips (1.163,1 h) de audiolibros, 3.157 clips (10,0 h) de donaciones en doniraj.vezilka.ai, 5.205 clips (6,5 h) de Mozilla Common Voice macedonio, 1.853 clips (5,7 h) de Google FLEURS y 1.274 clips (1,4 h) de vocabulario tecnico. No se emplearon corpus dialectales regionales. La model card no documenta fases de RLHF ni DPO, lo cual es coherente con una tarea ASR supervisada.

## Capacidades

- Reconocimiento automatico del habla en macedonio: transcribe audio a texto a partir de la forma de onda cruda a 16 kHz.
- Procesamiento de clips de hasta 30 segundos de duracion.
- Generacion de transcripciones de hasta 192 tokens por clip.
- Inferencia eficiente en CPU y dispositivos edge gracias a su tamano reducido y a la arquitectura sobre forma de onda.
- Manejo de vocabulario tecnico (se incluyo un conjunto especifico de jerga tecnica en el entrenamiento).
- Cobertura de registros diversos: discurso academico (clases y consultas), parlamentario, audiolibros y habla leida.
- No soporta tool calling, function calling, agentes, vision, audio de entrada mas alla de ASR ni modo de razonamiento extendido.
- Capacidad multilingue limitada exclusivamente al macedonio.

## Casos de uso

- Transcripcion de clases universitarias: el modelo se entrena con grabaciones FINKI y puede transcribir clases y consultas academicas en macedonio, con un WER del 12,06 % en el benchmark completo de conferencias FINKI, lo que lo hace adecuado para generar apuntes automaticos.
- Subtitulado de sesiones parlamentarias: dado su entrenamiento con 1.881 horas de sesiones plenarias de la Asamblea de Macedonia del Norte, puede generar subtitulos y actas de sesiones publicas con bajo coste de infraestructura.
- Accesibilidad para contenido en audiolibros: con 1.163 horas de audiolibros en el entrenamiento, puede transcribir audiolibros macedonios para generar versiones texto accesibles.
- Procesamiento en dispositivos edge: sus 27,1 millones de parametros y su coste proporcional a la duracion del audio permiten ejecutarlo en CPU o hardware de bajo consumo para aplicaciones de dictado o asistentes de voz locales.
- Transcripcion de reuniones y entrevistas: clips de hasta 30 segundos segmentados por silencios permiten procesar reuniones completas por trozos, con un CER del 4,62 % en el benchmark equilibrado por hablante.
- Investigacion en ASR de bajos recursos: sirve como linea base ligera y reproducible para experimentos de ajuste fino en macedonio, con pesos en float32 y licencia Apache 2.0 que facilita la comparacion y la derivacion.
- Preprocesamiento de corpus de voz: puede usarse para generar transcripciones automaticas de grandes volumenes de audio macedonio antes de una revision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Vezilka FINKI Lecture ASR Benchmark (full) | WER | 12,06 |
| Vezilka FINKI Lecture ASR Benchmark (full) | CER | 5,33 |
| Vezilka FINKI Lecture ASR Benchmark (speaker-balanced) | WER | 10,82 |
| Vezilka FINKI Lecture ASR Benchmark (speaker-balanced) | CER | 4,62 |

No se han publicado en la informacion disponible resultados en benchmarks estandar como Common Voice, FLEURS o MLS, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (27,1 M de parametros, aproximadamente 108 MB de pesos); en la practica el cuello de botella es el buffer de audio, no los pesos.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; una RTX 4090 o A100 no aportan ventaja significativa frente a una GPU de gama baja o incluso CPU.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3050 o integradas, y en CPU sin problemas.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente ONNX Runtime o llama.cpp si se generan conversiones, aunque la model card no documenta variantes GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la arquitectura sobre forma de onda cruda reduce el coste en audios cortos respecto a modelos con ventana fija de 30 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (benchmark propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vezilka-moonshine-tiny-mk-lr5e-4 | 27,1 M | audio 30 s | 12,06 (FINKI full) | Apache 2.0 | Hugging Face |
| vezilka-moonshine-tiny-mk-lr2e-4 | 27,1 M | audio 30 s | no disponible | Apache 2.0 | Hugging Face |
| UsefulSensors/moonshine-tiny (base) | 27,1 M | audio 30 s | no disponible para macedonio | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa de rendimiento en macedonio.

## Limitaciones y advertencias

- Solo soporta macedonio; no es multilingue y no debe esperarse un rendimiento aceptable en otros idiomas.
- No se entrenó con corpus dialectales regionales, por lo que el rendimiento en variantes dialectales del macedonio puede degradarse.
- Parte de las transcripciones de entrenamiento (plataforma Vezilka-ASRI) fueron generadas automaticamente y no revisadas por humanos, lo que puede introducir errores sistematicos en el modelo.
- Riesgo de alucinacion en audio con ruido, solapamiento de hablantes o vocabulario fuera del dominio de entrenamiento.
- Limitacion de longitud: clips de mas de 30 segundos deben segmentarse antes de la inferencia.
- Los datos de entrenamiento contienen datos personales en forma de voz; aunque no se usaron nombres ni identificadores, el modelo podria reproducir sesgos presentes en los corpus (por ejemplo, sobrerrepresentacion de discurso academico y parlamentario).
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe evaluar el cumplimiento de las licencias de los datos subyacentes (CC0, CC BY 4.0) y las restricciones sobre los corpus no publicados (audiolibros y jerga tecnica).
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No se documentan cuantizaciones oficiales; el despliegue en formatos como GGUF requeriria conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vezilka-ai/vezilka-moonshine-tiny-mk-lr5e-4
- Modelo hermano (lr2e-4): https://huggingface.co/vezilka-ai/vezilka-moonshine-tiny-mk-lr2e-4
- Modelo base Moonshine Tiny: https://huggingface.co/UsefulSensors/moonshine-tiny
- Dataset de voz macedonia: https://huggingface.co/datasets/vezilka-ai/macedonian-speech
- Plataforma de donaciones de voz: https://doniraj.vezilka.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
